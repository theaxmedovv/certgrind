"""PCEP savollarini Excel'dan yuklash (barcha 6 tur).

    python manage.py import_pcep_excel savollar.xlsx                 # faqat yangilarini qo'shadi
    python manage.py import_pcep_excel savollar.xlsx --update       # mavjud (bank, modul, №) larni ham yangilaydi
    python manage.py import_pcep_excel savollar.xlsx --dry-run      # faqat tekshiradi, bazaga HECH NARSA yozmaydi
    python manage.py import_pcep_excel savollar.xlsx --only-valid    # xatolilarini o'tkazib, to'g'rilarini yuklaydi
    python manage.py import_pcep_excel savollar.xlsx --target 5      # hammasini 5-modul testiga (practice / final ham bo'ladi)

Standart: bitta xato bo'lsa HECH NARSA yuklanmaydi (hammasi bitta tranzaksiyada) va buyruq xato bilan tugaydi.
Belgi=NAMUNA qatorlari o'tkazib yuboriladi (--include-samples bilan o'qiladi).
"""
from django.core.management.base import BaseCommand, CommandError

from pcep.excel_import import STATUS_LABELS, apply, parse_target, summarize, target_label, validate
from pcep.excel_io import ExcelFileError, read_questions

TAGS = {"ready": "OK", "warning": "OGOH", "error": "XATO", "duplicate": "TAKROR", "unchanged": "O'ZGARMAGAN"}


class Command(BaseCommand):
    help = "PCEP savollarini Excel (.xlsx) fayldan yuklaydi"

    def add_arguments(self, parser):
        parser.add_argument("file", help=".xlsx fayl yo'li (varaq nomi: Savollar)")
        parser.add_argument("--update", action="store_true", help="mavjud savollarni (bank, modul, №) bo'yicha yangilaydi")
        parser.add_argument("--dry-run", action="store_true", help="faqat tekshiradi, bazaga yozmaydi (PcepModule ham)")
        parser.add_argument("--only-valid", action="store_true", help="xatoli qatorlarni o'tkazib, to'g'rilarini yuklaydi")
        parser.add_argument("--include-samples", action="store_true", help="Belgi=NAMUNA qatorlarini ham o'qiydi (sinash uchun)")
        parser.add_argument("--no-run-code", action="store_true", help="code_gap kodini ajratilgan jarayonda ishga tushirmaydi")
        parser.add_argument("--target", default="", help="savollar qayerga: modul raqami yoki practice / final "
                                                         "(fayldagi Bank va Modul e'tiborga olinmaydi). Bo'sh — fayldagidek")

    def handle(self, *args, **opts):
        mode = "update" if opts["update"] else "create"
        try:
            target = parse_target(opts["target"])
        except ValueError as e:
            raise CommandError(str(e)) from None
        try:
            sheet = read_questions(opts["file"], include_samples=opts["include_samples"])
        except ExcelFileError as e:
            raise CommandError(str(e)) from None
        except OSError as e:
            raise CommandError(f"Fayl ochilmadi: {e}") from None
        w = self.stdout.write
        for msg in sheet.warnings:
            w(self.style.WARNING(f"Fayl: {msg}"))
        if target is not None:
            w(f"Qayerga: {target_label(target)}")
        results = validate(sheet.rows, mode, run_code=not opts["no_run_code"], target=target)
        w(f"\n{'qator':>5}  {'tur':<10} {'holat':<12} xabar")
        for r in results:
            if r.status in ("ready", "unchanged") and not r.warnings:
                continue
            line = f"{r.number:>5}  {(r.data.get('type') or '?'):<10} {TAGS[r.status]:<12} {r.message}"
            style = {"error": self.style.ERROR, "warning": self.style.WARNING}.get(r.status, lambda x: x)
            w(style(line))
        s = summarize(results)
        w(f"\nO'qildi: {s['total']} qator" + (f" (+ {sheet.skipped_samples} ta NAMUNA o'tkazib yuborildi)" if sheet.skipped_samples else ""))
        w("  " + ", ".join(f"{STATUS_LABELS[k]}: {s[k]}" for k in ("ready", "warning", "error", "duplicate", "unchanged")))

        if opts["dry_run"]:
            w(self.style.SUCCESS("dry-run: bazaga hech narsa yozilmadi."))
            if s["error"]:
                raise CommandError(f"{s['error']} ta qatorda xato bor")
            return
        report = apply(results, mode, only_valid=opts["only_valid"])
        if report.blocked:
            raise CommandError(report.error)
        w(self.style.SUCCESS(
            f"\nNATIJA: yangi {report.created}, yangilangan {report.updated}, o'zgarishsiz {report.unchanged}, "
            f"takror {report.duplicate}, xato {len(report.failed)}"))
        for r in report.failed:
            w(self.style.ERROR(f"  {r.number}-qator: {r.message}"))
