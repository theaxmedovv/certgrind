"""Excel qatorlarini tekshirish (validate) va bitta tranzaksiyada bazaga yozish (apply).

Buyruq (`import_pcep_excel`) ham, veb-sahifa (/panel/pcep/savollar/import/) ham shu funksiyalarni ishlatadi.
Barcha qoidalar `question_service` da: bu yerda faqat qatorlarni aylanib chiqish va hisob-kitob.
"""
from dataclasses import dataclass, field

from django.db import transaction

from .modules import module_exists, module_title, to_number
from .question_service import BatchContext, Issue, QuestionError, compile_question, create_or_update

MAX_CODE_RUNS = 50  # bitta importda ajratilgan jarayonda ishga tushiriladigan kod soni (DoS himoyasi)
BANK_TARGETS = {"practice": "Practice Test", "final": "Final Practice Test"}


def parse_target(value):
    """«Savollar qayerga qo'shilsin?» tanlovi: '' yoki 'fayl' -> None (har qatordagi Bank va Modul ustuni bo'yicha);
    modul raqami -> int (hammasi shu modul testiga); 'practice' / 'final' -> shu bankka. Bunday joy bo'lmasa ValueError."""
    v = str(value or "").strip().lower()
    if v in ("", "fayl"):
        return None
    if v in BANK_TARGETS:
        return v
    n = to_number(v)
    if n and module_exists(n):
        return n
    raise ValueError(f"«{value}» degan modul yoki test yo'q: ro'yxatdan tanlang")


def target_label(target):
    if target is None:
        return "Fayldagidek: har qatordagi Bank va Modul ustuni bo'yicha"
    if target in BANK_TARGETS:
        return BANK_TARGETS[target]
    title = module_title(target)
    return f"{target}-modul" + (f" · {title}" if title else "")


def target_fields(fields, target):
    """Tanlangan joyni qatorga qo'llaydi. Modul tanlansa fayldagi Bank va Modul e'tiborga olinmaydi; Bo'lim qoladi."""
    if target is None:
        return fields
    if target in BANK_TARGETS:
        return {**fields, "bank": target}
    return {**fields, "bank": "module", "module": target}

STATUS_LABELS = {"ready": "tayyor", "warning": "ogohlantirish", "error": "xato",
                 "duplicate": "takror", "unchanged": "o'zgarishsiz"}


@dataclass
class RowResult:
    number: int
    fields: dict
    data: dict
    errors: list
    warnings: list

    @property
    def action(self):
        return self.data.get("action")

    @property
    def status(self):
        if self.errors:
            return "error"
        if self.action == "duplicate":
            return "duplicate"
        if self.action == "unchanged":
            return "unchanged"
        return "warning" if self.warnings else "ready"

    @property
    def importable(self):
        return not self.errors and self.action in ("create", "update")

    @property
    def message(self):
        return " | ".join([str(e) for e in self.errors] + [str(w) for w in self.warnings])


@dataclass
class Report:
    created: int = 0
    updated: int = 0
    unchanged: int = 0
    duplicate: int = 0
    failed: list = field(default_factory=list)   # RowResult (xatoli qatorlar)
    blocked: bool = False                         # xato tufayli hech narsa yozilmadi
    error: str = ""

    @property
    def total_written(self):
        return self.created + self.updated


def validate(rows, mode="create", run_code=True, target=None):
    """ExcelRow ro'yxati -> RowResult ro'yxati. Bazadan faqat O'QIYDI (kod tekshiruvi sandbox'da).
    target: parse_target() natijasi — savollar qayerga qo'shilishi (None — fayldagidek)."""
    batch = BatchContext()
    results, runs = [], 0
    for row in rows:
        fields = target_fields(row.fields, target)
        wants_run = str(fields.get("type") or "").strip().lower() == "code_gap" and bool(str(fields.get("expected") or "").strip())
        allowed = run_code and runs < MAX_CODE_RUNS
        data, errors, warnings = compile_question(fields, mode=mode, batch=batch, run_code=allowed)
        if wants_run and allowed:
            runs += 1
        elif wants_run and run_code:
            warnings.append(Issue("expected", f"Kod tekshirilmadi: bir importda eng ko'pi bilan {MAX_CODE_RUNS} ta kod ishga tushiriladi"))
        results.append(RowResult(row.number, fields, data, errors, warnings))
    return results


def apply(results, mode="create", only_valid=True):
    """Natijalarni bazaga yozadi. HAMMASI bitta tranzaksiyada.

    only_valid=True : xatoli qatorlar o'tkazib yuboriladi, to'g'rilari yoziladi.
    only_valid=False: bitta xato bo'lsa HECH NARSA yozilmaydi.
    """
    report = Report()
    bad = [r for r in results if r.errors]
    if bad and not only_valid:
        report.blocked, report.failed = True, bad
        report.error = f"{len(bad)} ta qatorda xato bor, shuning uchun hech narsa yuklanmadi"
        return report
    try:
        with transaction.atomic():
            for r in results:
                if r.errors:
                    report.failed.append(r)
                    continue
                try:
                    with transaction.atomic():            # qator darajasidagi savepoint
                        action, _q = create_or_update(r.data, mode)
                except QuestionError as e:
                    if not only_valid:
                        raise
                    r.errors.append(Issue("", str(e)))
                    report.failed.append(r)
                    continue
                if action == "create":
                    report.created += 1
                elif action == "update":
                    report.updated += 1
                elif action == "unchanged":
                    report.unchanged += 1
                else:
                    report.duplicate += 1
    except QuestionError as e:
        report = Report(blocked=True, failed=bad, error=f"Yozish paytida xato: {e}. Hech narsa yuklanmadi")
    return report


def summarize(results):
    out = {k: 0 for k in STATUS_LABELS}
    for r in results:
        out[r.status] += 1
    out["total"] = len(results)
    out["importable"] = sum(1 for r in results if r.importable)
    return out
