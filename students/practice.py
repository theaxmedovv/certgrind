"""Mashq testi: o'quvchi o'qituvchisiz, yolg'iz yechadi. Reyting, super-kuch va ko'chirishga qarshi himoya yo'q."""
import random

from django.db import transaction
from django.db.models import Count
from django.utils import timezone

from questions.models import Question, Topic

from . import analytics
from . import stats as S
from .models import ClassPracticeSetting, PracticeAnswer, PracticeAttempt

MIN_QUESTIONS, MAX_QUESTIONS = 10, 100
MAX_TIMER_MINUTES = 240
TIMER_GRACE_SECONDS = 5


class PracticeError(Exception):
    def __init__(self, message, code="error"):
        super().__init__(message)
        self.message = message
        self.code = code


# ---------------------------------------------------------------- sinf sozlamalari
def get_setting(school_class):
    """Sinf sozlamasi (qator hali yo'q bo'lsa yaratiladi: mashq yoqilgan, hamma mavzu ochiq)."""
    setting, _ = ClassPracticeSetting.objects.get_or_create(school_class=school_class)
    return setting


def open_topics(school_class):
    """Sinf uchun ochiq mavzular (savoli bor): [Topic] + .n (savollar soni)."""
    setting = get_setting(school_class)
    if not setting.practice_enabled:
        return Topic.objects.none()
    qs = Topic.objects.annotate(n=Count("questions")).filter(n__gt=0)
    if setting.topics_restricted:
        qs = qs.filter(pk__in=setting.open_topics.values_list("pk", flat=True))
    return qs.select_related("subject").order_by("subject__name", "order", "name")


def practice_enabled(school_class):
    return get_setting(school_class).practice_enabled


# ---------------------------------------------------------------- savollarni tanlash
def distribute(available, count):
    """{mavzu: mavjud savollar} -> {mavzu: nechta olinadi}: mavzular orasida teng, yetmaganini boshqalarga o'tkazadi."""
    count = min(count, sum(available.values()))
    alloc = {t: 0 for t in available}
    while count > 0:
        active = [t for t in available if alloc[t] < available[t]]
        random.shuffle(active)
        share = max(1, count // len(active))
        for t in active:
            take = min(share, available[t] - alloc[t], count)
            alloc[t] += take
            count -= take
            if count == 0:
                break
    return alloc


def _snapshot(question):
    return {
        "text": question.text,
        "code": question.code,
        "input_values": question.input_values,
        "image": question.image.url if question.image else None,
        "topic": question.topic.name,
        "options": [{"id": o.id, "text": o.text, "is_correct": o.is_correct} for o in question.options.all()],
    }


def _validated_count(raw):
    try:
        n = int(raw)
    except (TypeError, ValueError):
        raise PracticeError("Savollar sonini tanlang")
    if not MIN_QUESTIONS <= n <= MAX_QUESTIONS:
        raise PracticeError(f"Savollar soni {MIN_QUESTIONS} dan {MAX_QUESTIONS} gacha bo'lishi kerak")
    return n


def pick_questions(topics, count):
    """Faqat tanlangan mavzulardan, mavzular orasida teng taqsimlab."""
    by_topic = {
        t.id: list(Question.objects.filter(topic=t).prefetch_related("options").select_related("topic"))
        for t in topics
    }
    alloc = distribute({tid: len(qs) for tid, qs in by_topic.items()}, count)
    picked = []
    for tid, n in alloc.items():
        picked += random.sample(by_topic[tid], n)
    random.shuffle(picked)
    return picked


def _create_attempt(student, questions, *, mode, subject, topics, count, learning_mode, timer_minutes):
    if not questions:
        raise PracticeError("Tanlangan mavzularda savollar topilmadi")
    with transaction.atomic():
        attempt = PracticeAttempt.objects.create(
            student=student, subject=subject, mode=mode, question_count=count,
            learning_mode=bool(learning_mode), time_limit_seconds=timer_minutes * 60, total=len(questions),
        )
        attempt.topics.set(topics)
        rows = []
        for i, q in enumerate(questions):
            ids = [o.id for o in q.options.all()]
            random.shuffle(ids)
            rows.append(PracticeAnswer(
                attempt=attempt, question=q, topic_id=q.topic_id, order=i,
                snapshot=_snapshot(q), option_order=ids,
            ))
        PracticeAnswer.objects.bulk_create(rows)
    return attempt


def _timer_minutes(raw):
    try:
        m = int(raw or 0)
    except (TypeError, ValueError):
        return 0
    return max(0, min(m, MAX_TIMER_MINUTES))


def start_attempt(student, topic_ids, count, learning_mode=True, timer_minutes=0):
    """Tanlangan mavzular bo'yicha mashq. Yopiq mavzu yoki o'chirilgan mashq — rad etiladi."""
    school_class = student.school_class
    if not practice_enabled(school_class):
        raise PracticeError("O'qituvchi sinfing uchun mashq testini hozircha o'chirib qo'ygan", "disabled")
    count = _validated_count(count)
    try:
        wanted = {int(t) for t in (topic_ids or [])}
    except (TypeError, ValueError):
        raise PracticeError("Mavzular noto'g'ri")
    if not wanted:
        raise PracticeError("Kamida bitta mavzuni belgilang")
    allowed = {t.id: t for t in open_topics(school_class)}
    if not wanted <= set(allowed):
        raise PracticeError("Tanlangan mavzulardan biri yopiq yoki mavjud emas", "closed")
    topics = [allowed[t] for t in sorted(wanted)]
    questions = pick_questions(topics, count)
    subjects = {t.subject_id for t in topics}
    subject = topics[0].subject if len(subjects) == 1 else None
    return _create_attempt(
        student, questions, mode=PracticeAttempt.Mode.SELECTED, subject=subject, topics=topics,
        count=count, learning_mode=learning_mode, timer_minutes=_timer_minutes(timer_minutes),
    )


def start_weak_attempt(student, count=20, learning_mode=True, timer_minutes=0):
    """🎯 Zaif mavzularim bo'yicha mashq: tizim eng zaif 3 mavzuni o'zi belgilaydi."""
    school_class = student.school_class
    if not practice_enabled(school_class):
        raise PracticeError("O'qituvchi sinfing uchun mashq testini hozircha o'chirib qo'ygan", "disabled")
    count = _validated_count(count)
    allowed = {t.id: t for t in open_topics(school_class)}
    ids = [tid for tid in analytics.weak_topic_ids(student, limit=len(allowed) or 3) if tid in allowed][:3]
    if not ids:
        raise PracticeError(
            "Hali zaif mavzuing aniqlanmadi. Avval bir nechta test yech, keyin qayta urinib ko'r 🙂", "no_weak"
        )
    topics = [allowed[t] for t in ids]
    questions = pick_questions(topics, count)
    return _create_attempt(
        student, questions, mode=PracticeAttempt.Mode.WEAK, subject=None, topics=topics,
        count=count, learning_mode=learning_mode, timer_minutes=_timer_minutes(timer_minutes),
    )


def start_mistakes_attempt(student, attempt):
    """"Xatolarim bo'yicha qayta yechish": oldingi urinishdagi xato (yoki javobsiz) savollar."""
    if not practice_enabled(student.school_class):
        raise PracticeError("O'qituvchi sinfing uchun mashq testini hozircha o'chirib qo'ygan", "disabled")
    qids = [a.question_id for a in attempt.answers.filter(is_correct=False) if a.question_id]
    questions = list(
        Question.objects.filter(id__in=qids).prefetch_related("options").select_related("topic")
    )
    random.shuffle(questions)
    topics = list({q.topic_id: q.topic for q in questions}.values())
    return _create_attempt(
        student, questions, mode=PracticeAttempt.Mode.MISTAKES, subject=attempt.subject, topics=topics,
        count=len(questions), learning_mode=attempt.learning_mode, timer_minutes=0,
    )


# ---------------------------------------------------------------- yechish
def deadline_passed(attempt, now=None):
    if not attempt.time_limit_seconds:
        return False
    elapsed = ((now or timezone.now()) - attempt.started_at).total_seconds()
    return elapsed > attempt.time_limit_seconds + TIMER_GRACE_SECONDS


def client_questions(attempt):
    """Brauzerga yuboriladigan savollar. Agar o'rganish rejimi o'chiq bo'lsa yoki savol hali javobsiz
    bo'lsa, to'g'ri javoblar YUBORILMAYDI."""
    items = []
    for ans in attempt.answers.all():
        snap = ans.snapshot
        by_id = {o["id"]: o for o in snap["options"]}
        answered = ans.answered_at is not None
        item = {
            "id": ans.id,
            "number": ans.order + 1,
            "text": snap["text"],
            "code": snap.get("code", ""),
            "input_values": snap.get("input_values", ""),
            "image": snap.get("image"),
            "topic": snap.get("topic", ""),
            "options": [{"id": i, "text": by_id[i]["text"]} for i in ans.option_order if i in by_id],
            "answered": answered,
            "selected": ans.selected_option_ids if answered else [],
        }
        if answered and attempt.learning_mode:
            item["is_correct"] = ans.is_correct
            item["correct_ids"] = [o["id"] for o in snap["options"] if o["is_correct"]]
        items.append(item)
    return items


def remaining_seconds(attempt, now=None):
    if not attempt.time_limit_seconds:
        return None
    elapsed = ((now or timezone.now()) - attempt.started_at).total_seconds()
    return max(0, int(attempt.time_limit_seconds - elapsed))


def submit_answer(attempt, answer_id, option_id):
    """Javobni serverda tekshiradi va yozadi. Bir savolga bir marta javob beriladi."""
    if attempt.finished_at:
        raise PracticeError("Bu urinish tugagan", "finished")
    if deadline_passed(attempt):
        finish_attempt(attempt)
        raise PracticeError("Vaqt tugadi", "timeout")
    with transaction.atomic():
        # urinish qatori qulflanadi: yakunlash bilan bir vaqtda javob o'tib ketmasin
        if PracticeAttempt.objects.select_for_update().get(pk=attempt.pk).finished_at:
            raise PracticeError("Bu urinish tugagan", "finished")
        ans = (
            PracticeAnswer.objects.select_for_update().filter(pk=answer_id, attempt=attempt).first()
        )
        if ans is None:
            raise PracticeError("Savol topilmadi")
        correct_ids = [o["id"] for o in ans.snapshot["options"] if o["is_correct"]]
        try:
            option_id = int(option_id)
        except (TypeError, ValueError):
            raise PracticeError("Noto'g'ri variant")
        if option_id not in ans.option_order:
            raise PracticeError("Noto'g'ri variant")
        if ans.answered_at is not None:  # qayta javob berib bo'lmaydi
            raise PracticeError("Bu savolga allaqachon javob bergansan", "answered")
        ans.selected_option_ids = [option_id]
        ans.is_correct = sorted(ans.selected_option_ids) == sorted(correct_ids)
        ans.answered_at = timezone.now()
        ans.save(update_fields=["selected_option_ids", "is_correct", "answered_at"])
        S.record_answer(attempt.student, S.StudentTopicStat.Source.PRACTICE, ans.topic_id, ans.is_correct)
    out = {"ok": True, "recorded": True}
    if attempt.learning_mode:
        out.update(is_correct=ans.is_correct, correct_ids=correct_ids)
    return out


def finish_attempt(attempt):
    """Urinishni yakunlaydi (qayta chaqirilsa natija o'zgarmaydi). Javobsiz savollar xato hisoblanadi
    va statistikaga yozilmaydi (faqat berilgan javoblar)."""
    if attempt.finished_at:
        return attempt
    with transaction.atomic():
        locked = PracticeAttempt.objects.select_for_update().get(pk=attempt.pk)
        if not locked.finished_at:
            total = locked.answers.count()
            correct = locked.answers.filter(is_correct=True).count()
            locked.total = total
            locked.correct = correct
            locked.percent = round(correct * 100 / total, 1) if total else 0.0
            locked.finished_at = timezone.now()
            locked.save(update_fields=["total", "correct", "percent", "finished_at"])
    for f in ("total", "correct", "percent", "finished_at"):  # chaqiruvchidagi obyekt ham yangilansin
        setattr(attempt, f, getattr(locked, f))
    return attempt


def result_payload(attempt):
    """Natija sahifasi: foiz, to'g'ri/xato, mavzular bo'yicha, xatolar ro'yxati."""
    by_topic = {}
    mistakes = []
    for it in analytics.practice_items(attempt):
        t = by_topic.setdefault(it["topic"], {"topic": it["topic"], "total": 0, "correct": 0})
        t["total"] += 1
        t["correct"] += 1 if it["is_correct"] else 0
        if not it["is_correct"]:
            mistakes.append(it)
    topics = sorted(
        ({**t, "percent": round(t["correct"] * 100 / t["total"])} for t in by_topic.values()),
        key=lambda t: t["percent"],
    )
    return {
        "attempt": attempt,
        "percent": round(attempt.percent),
        "correct": attempt.correct,
        "wrong": attempt.total - attempt.correct,
        "topics": topics,
        "mistakes": mistakes,
    }
