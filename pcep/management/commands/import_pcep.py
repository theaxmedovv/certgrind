"""PCEP savollarini JSON fayllardan yuklash.

Manba (dark-teal-coder/gitbook-PCEP-30-02-practice-test-compendium, MIT, (c) 2022 OpenEDG)
faqat skrinshotlardan iborat, shuning uchun savollar rasmlardan ko'chirib yozilgan va
`pcep/data/*.json` fayllarida turadi. Bu buyruq shu fayllarni bazaga yuklaydi.

    python manage.py import_pcep pcep/data
    python manage.py import_pcep --path pcep/data --interactive-path boshqa/interactive.json
    python manage.py import_pcep pcep/data --dry-run        # bazaga HECH NARSA yozmaydi

JSON elementi (single/multiple): bank, module, num, section, text, code, type, options[{text, correct}],
explanation_en, explanation_uz {javob, nega, xato, eslab}, verified, needs_review, note, converted_from,
source_file, image.
"""
import json
import shutil
from collections import Counter
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from pcep.fingerprint import fingerprint, normalize  # noqa: F401  (boshqa modullar/testlar shu yerdan import qiladi)
from pcep.models import PcepModule, PcepOption, PcepQuestion
from pcep.question_service import MODULE_DEFS

MODULES = MODULE_DEFS
SUPPORTED_TYPES = {"single", "multiple"}
EXPLANATION_KEYS = ("javob", "nega", "xato", "eslab")


def ensure_modules():
    return {n: PcepModule.objects.update_or_create(number=n, defaults={"title": t, "exam_weight": w})[0] for n, t, w in MODULES}


def parse_explanation_uz(item):
    """explanation_uz: {javob, nega, xato, eslab} (matnlar). Yo'q bo'lsa {}. Noto'g'ri bo'lsa ValueError."""
    e = item.get("explanation_uz")
    if e in (None, ""):
        return {}
    if not isinstance(e, dict):
        raise ValueError("explanation_uz obyekt bo'lishi kerak: {javob, nega, xato, eslab}")
    unknown = sorted(set(e) - set(EXPLANATION_KEYS))
    if unknown:
        raise ValueError(f"explanation_uz da noma'lum kalit: {', '.join(unknown)} (ruxsat: {', '.join(EXPLANATION_KEYS)})")
    if any(not isinstance(v, str) for v in e.values()):
        raise ValueError("explanation_uz qiymatlari matn bo'lishi kerak")
    return {k: v.strip() for k, v in e.items() if v.strip()}


def parse_item(item):
    """Bitta JSON yozuvini tekshiradi; xato bo'lsa ValueError ko'taradi. Savol turini qaytaradi."""
    if item.get("unsupported"):
        raise ValueError(f"qo'llab-quvvatlanmaydi: {item.get('unsupported')}")
    if not normalize(item.get("text")):
        raise ValueError("savol matni bo'sh")
    opts = item.get("options") or []
    if len(opts) < 2:
        raise ValueError("variantlar 2 tadan kam")
    n_correct = sum(1 for o in opts if o.get("correct"))
    if n_correct == 0:
        raise ValueError("to'g'ri javob belgilanmagan")
    qtype = item.get("type") or ("multiple" if n_correct > 1 else "single")
    if qtype not in SUPPORTED_TYPES:
        raise ValueError(f"qo'llab-quvvatlanmaydi: tur {qtype}")
    if qtype == "single" and n_correct != 1:
        raise ValueError("single savolda to'g'ri javob soni 1 emas")
    if qtype == "multiple" and n_correct < 2:
        raise ValueError("multiple savolda to'g'ri javoblar 2 tadan kam")
    parse_explanation_uz(item)
    if "verified" in item and not isinstance(item["verified"], bool):
        raise ValueError("verified true yoki false bo'lishi kerak")
    return qtype


class Command(BaseCommand):
    help = "PCEP savollarini JSON fayllardan yuklaydi (bir xil savol = takror, o'tkazib yuboriladi)."

    def add_arguments(self, parser):
        parser.add_argument("path", nargs="?", help="JSON fayllar papkasi (yoki bitta .json fayl)")
        parser.add_argument("--path", dest="path_opt", help="path o'rniga (xuddi shu ma'noda)")
        parser.add_argument("--interactive-path", help="oxirida qo'llanadigan interactive.json yo'li (standart: pcep/data/interactive.json)")
        parser.add_argument("--dry-run", action="store_true", help="hech narsa yozmaydi (PcepModule ham)")

    def handle(self, *args, **opts):
        raw = opts.get("path_opt") or opts.get("path")
        if not raw:
            raise CommandError("JSON fayl yoki papka yo'lini bering: import_pcep <yo'l>  yoki  --path <yo'l>")
        base = Path(raw)
        if not base.exists():
            raise CommandError(f"{base} topilmadi")
        files = [base] if base.is_file() else sorted(f for f in base.glob("*.json") if f.name != "interactive.json")
        if not files:
            raise CommandError(f"{base} da .json fayl topilmadi")
        dry = opts["dry_run"]
        mods = {} if dry else ensure_modules()  # dry-run: PcepModule yaratilmaydi ham, o'zgartirilmaydi ham
        created, dup, errors, review = Counter(), Counter(), [], []
        seen = set(PcepQuestion.objects.values_list("fingerprint", flat=True))
        seen_refs = {}  # shu ishga tushirishda ko'rilgan (bank, modul, №) -> fingerprint (dry-run da ham ishlaydi)

        with transaction.atomic():
            for f in files:
                data = json.loads(f.read_text(encoding="utf-8"))
                for item in data:
                    bank_ = item.get("bank", "module")
                    ref = f"{bank_}:{item.get('module') or '-'}#{item.get('num')}"
                    key = (bank_, item.get("module") or 0)
                    try:
                        qtype = parse_item(item)
                        fp = fingerprint(bank_, item["text"], item.get("code", ""))
                        num = str(item.get("num", ""))
                        ref_key = (bank_, item.get("module") if bank_ == "module" else None, num)
                        same_ref = PcepQuestion.objects.filter(bank=bank_, source_ref=num)
                        if bank_ == "module":
                            same_ref = same_ref.filter(module__number=item.get("module"))
                        existing = same_ref.first()
                        if fp in seen:  # bank+matn+kod bir xil: haqiqiy takror
                            dup[key] += 1
                            continue
                        if existing is not None:
                            # interaktivga aylantirilgan savol shu raqamda turibdi (matni ataylab boshqa) — takror
                            if existing.question_type in PcepQuestion.INTERACTIVE:
                                dup[key] += 1
                                continue
                            raise ValueError(
                                f"(bank, modul, №) band: bazada #{existing.id} savol shu raqamda, lekin matni boshqa. "
                                f"Raqamni o'zgartiring yoki mavjud savolni tahrirlang — savol QO'SHILMADI")
                        if seen_refs.get(ref_key, fp) != fp:
                            raise ValueError("(bank, modul, №) shu faylda ikki marta, lekin matnlari boshqa — ikkinchisi QO'SHILMADI")
                        seen_refs[ref_key] = fp
                        seen.add(fp)
                        if dry:
                            created[key] += 1
                            continue
                        q = PcepQuestion(
                            bank=bank_,
                            module=mods.get(item.get("module") or (int(item["section"].split(".")[0]) if item.get("section") else None)),
                            section=item.get("section", ""),
                            text=item["text"].strip(),
                            code=(item.get("code") or "").strip("\n"),
                            question_type=qtype,
                            source_file=item.get("source_file", ""),
                            source_ref=num,
                            converted_from=item.get("converted_from", ""),
                            explanation_en=item.get("explanation_en", ""),
                            explanation_uz=parse_explanation_uz(item),
                            fingerprint=fp,
                            verified=bool(item.get("verified", False)),
                            needs_review=bool(item.get("needs_review")),
                            review_note=item.get("note", "")[:300],
                        )
                        img = item.get("image")
                        if img and (f.parent / img).exists():
                            dest = Path(settings.MEDIA_ROOT) / "pcep" / Path(img).name
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copyfile(f.parent / img, dest)
                            q.image.name = f"pcep/{Path(img).name}"
                        q.save()
                        PcepOption.objects.bulk_create(
                            [PcepOption(question=q, text=o["text"], is_correct=bool(o.get("correct")), order=i)
                             for i, o in enumerate(item["options"])]
                        )
                        created[key] += 1
                        if q.needs_review or q.converted_from:
                            review.append((ref, q.review_note or f"asl tur: {q.converted_from}"))
                    except (ValueError, KeyError) as e:
                        errors.append((ref, str(e)))

        self.stdout.write(self.style.SUCCESS("\nIMPORT HISOBOTI" + (" (dry-run: hech narsa yozilmadi)" if dry else "")))
        for bank in ("module", "practice", "final"):
            keys = sorted(k for k in set(created) | set(dup) if k[0] == bank)
            for k in keys:
                label = f"{k[1]}-modul" if bank == "module" else f"{bank} (modul {k[1] or '-'})"
                self.stdout.write(f"  {label:28} yuklandi: {created[k]:3}  takror: {dup[k]}")
        self.stdout.write(f"  JAMI yuklandi: {sum(created.values())}, takror: {sum(dup.values())}, xato: {len(errors)}")
        if errors:
            self.stdout.write(self.style.ERROR("Xatolar:"))
            for ref, why in errors:
                self.stdout.write(f"  {ref}: {why}")
        if review:
            self.stdout.write(self.style.WARNING(f"Tekshirilmagan / aylantirilgan savollar: {len(review)}"))
            for ref, why in review:
                self.stdout.write(f"  {ref}: {why}")

        if not dry:
            from django.core.management import call_command
            # standart interactive.json: faqat shu import bilan kelgan savollarni aylantiradi, yangisini yaratmaydi (eski xatti-harakat).
            # --interactive-path aniq berilsa, yetishmaydigan interaktiv savollar yaratiladi.
            call_command("convert_interactive", path=opts.get("interactive_path"), no_create=not opts.get("interactive_path"))
