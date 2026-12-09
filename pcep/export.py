"""Bazadagi savollarni tanlash va jadval maydonlariga aylantirish (buyruq ham, veb-sahifa ham shuni ishlatadi)."""
from .models import PcepQuestion
from .question_service import decompile_question

BANK_ORDER = {"module": 0, "practice": 1, "final": 2}


def _num(q):
    return int(q.source_ref) if str(q.source_ref).isdigit() else 10 ** 9


def filter_questions(bank=None, module=None, qtype=None):
    qs = PcepQuestion.objects.select_related("module").prefetch_related("options")
    if bank:
        qs = qs.filter(bank=bank)
    if module:
        qs = qs.filter(module__number=module)
    if qtype:
        qs = qs.filter(question_type=qtype)
    return sorted(qs, key=lambda q: (BANK_ORDER.get(q.bank, 9), q.module.number if q.module_id else 0, _num(q), q.id))


def export_fields(questions):
    return [decompile_question(q) for q in questions]
