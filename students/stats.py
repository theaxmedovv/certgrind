"""StudentTopicStat: yig'ma statistika yozuvi va kuchli/zaif tomonlarni hisoblash.

Foiz FAQAT to'g'ri/noto'g'ri javoblardan hisoblanadi (ball va tezlik hisobga kirmaydi).
"""
from django.db import transaction

from .models import StudentTopicStat

RECENT_LIMIT = 10
MIN_ANSWERS = 5  # shundan kam javob bo'lsa "Ma'lumot yetarli emas"
STRONG_FROM = 80
MEDIUM_FROM = 60

STRONG, MEDIUM, WEAK, NO_DATA = "strong", "medium", "weak", "nodata"
STATUS_LABELS = {
    STRONG: "🟢 Kuchli",
    MEDIUM: "🟡 O'rtacha",
    WEAK: "🔴 Zaif",
    NO_DATA: "Ma'lumot yetarli emas",
}


def status_for(answered, correct):
    """80%+ kuchli, 60–79% o'rtacha, 60% dan past zaif; kamida 5 javob kerak."""
    if answered < MIN_ANSWERS:
        return NO_DATA
    pct = correct * 100 / answered
    if pct >= STRONG_FROM:
        return STRONG
    if pct >= MEDIUM_FROM:
        return MEDIUM
    return WEAK


def trend_for(recent):
    """Oxirgi natijalar tendensiyasi: 'up' | 'down' | 'flat' | None (yetarli emas).
    Oxirgi 5 ta javob foizi undan oldingilarnikiga solishtiriladi."""
    if len(recent) < 6:
        return None
    newer, older = recent[-5:], recent[:-5]
    diff = sum(newer) * 100 / len(newer) - sum(older) * 100 / len(older)
    if diff >= 10:
        return "up"
    if diff <= -10:
        return "down"
    return "flat"


def record_answers(student, source, results):
    """results: [(topic_id | None, pcep_section | '', is_correct), ...] — qatorlar bo'yicha yig'ib yangilaydi."""
    if student is None or not results:
        return
    groups = {}
    for topic_id, section, ok in results:
        groups.setdefault((topic_id, section or ""), []).append(1 if ok else 0)
    with transaction.atomic():
        for (topic_id, section), flags in groups.items():
            row, _ = StudentTopicStat.objects.select_for_update().get_or_create(
                student=student, source=source, topic_id=topic_id, pcep_section=section
            )
            row.answered += len(flags)
            row.correct += sum(flags)
            row.recent = (list(row.recent or []) + flags)[-RECENT_LIMIT:]
            row.save(update_fields=["answered", "correct", "recent", "updated_at"])


def record_answer(student, source, topic_id, is_correct, section=""):
    record_answers(student, source, [(topic_id, section, is_correct)])
