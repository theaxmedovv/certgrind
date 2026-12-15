"""O'quvchi tahlili: kuchli/zaif tomonlar, urinishlar tarixi, o'sish grafigi, nishonlar.
O'quvchi (o'z ma'lumoti) va o'qituvchi (har qanday o'quvchi / sinf) uchun bir xil ishlaydi."""
from collections import defaultdict

from django.db.models import Count, Q

from pcep import services as pcep_services
from pcep.models import PcepAttempt
from quiz.models import Participant, Violation
from quiz.services import review_payload

from . import stats as S
from .models import PracticeAttempt, StudentTopicStat

SOURCE_FILTERS = {"all": None, "room": "room", "practice": "practice", "pcep": "pcep"}
SOURCE_LABELS = {"all": "Hammasi", "room": "Guruh o'yinlari", "practice": "Mashq", "pcep": "PCEP"}
KIND_LABELS = {"room": "🎮 Guruh o'yini", "practice": "📝 Mashq", "pcep": "🐍 PCEP"}
STRUGGLE_MIN = 3  # sinf tahlilida o'quvchi shu mavzuda kamida shuncha javob bergan bo'lishi kerak


def normalize_source(raw):
    return raw if raw in SOURCE_FILTERS else "all"


# ---------------------------------------------------------------- kuchli va zaif tomonlar
def _row(key, kind, label, answered, correct, recent=None, extra=None):
    pct = round(correct * 100 / answered) if answered else 0
    status = S.status_for(answered, correct)
    row = {
        "key": key, "kind": kind, "label": label, "answered": answered, "correct": correct,
        "percent": pct, "status": status, "status_label": S.STATUS_LABELS[status],
        "trend": S.trend_for(recent) if recent is not None else None,
    }
    row.update(extra or {})
    return row


def _pcep_label(section):
    if section.isdigit():      # bo'limsiz savol (qo'shimcha modul): kalit — modul raqami
        return f"{section}-modul"
    name = pcep_services.SECTION_NAMES.get(section, "")
    return f"{section} · {name}" if name else section


def aggregate_stats(stat_qs, source="all", with_trend=True):
    """StudentTopicStat qatorlarini mavzu / PCEP bo'limi bo'yicha jamlaydi."""
    source = normalize_source(source)
    if SOURCE_FILTERS[source]:
        stat_qs = stat_qs.filter(source=SOURCE_FILTERS[source])
    topic_acc = {}
    pcep_acc = {}
    for st in stat_qs.select_related("topic").order_by("updated_at"):
        if st.topic_id:
            acc = topic_acc.setdefault(st.topic_id, {"label": st.topic.name, "a": 0, "c": 0, "recent": []})
        else:
            acc = pcep_acc.setdefault(st.pcep_section or "?", {"a": 0, "c": 0, "recent": []})
        acc["a"] += st.answered
        acc["c"] += st.correct
        acc["recent"] = (acc["recent"] + list(st.recent or []))[-S.RECENT_LIMIT:]
    rows = [
        _row(("t", tid), "topic", a["label"], a["a"], a["c"], a["recent"] if with_trend else None)
        for tid, a in topic_acc.items()
    ]
    sections = [
        _row(("p", sec), "pcep", "PCEP " + _pcep_label(sec), a["a"], a["c"], a["recent"] if with_trend else None,
             {"section": sec})
        for sec, a in sorted(pcep_acc.items())
    ]
    # PCEP modullari (bo'limlarning yig'indisi)
    modules = {}
    for sec, a in pcep_acc.items():
        num = sec.split(".")[0]
        m = modules.setdefault(num, {"a": 0, "c": 0})
        m["a"] += a["a"]
        m["c"] += a["c"]
    module_rows = []
    for num, m in sorted(modules.items()):
        r = _row(("m", num), "pcep_module", f"PCEP {num}-modul", m["a"], m["c"])
        r["children"] = [s for s in sections if s["section"].split(".")[0] == num]
        module_rows.append(r)
    rows.sort(key=lambda r: r["label"].lower())
    return rows, module_rows, sections


def breakdown(stat_qs, source="all", with_trend=True):
    rows, module_rows, sections = aggregate_stats(stat_qs, source, with_trend)
    ranked = [r for r in rows + sections if r["status"] != S.NO_DATA]
    strongest = sorted(
        (r for r in ranked if r["status"] != S.WEAK), key=lambda r: (-r["percent"], -r["answered"])
    )[:3]
    taken = {r["key"] for r in strongest}
    weakest = sorted(
        (r for r in ranked if r["status"] != S.STRONG and r["key"] not in taken),
        key=lambda r: (r["percent"], -r["answered"]),
    )[:3]
    advice = [
        f"«{r['label']}» — {r['percent']}% ({r['answered']} ta javob). Takrorlash tavsiya etiladi."
        for r in weakest if r["status"] == S.WEAK
    ]
    return {
        "source": normalize_source(source),
        "rows": rows,
        "pcep_modules": module_rows,
        "strongest": strongest,
        "weakest": weakest,
        "advice": advice,
        "has_weak_topics": any(r["status"] == S.WEAK for r in rows),
        "has_data": bool(rows or module_rows),
    }


def student_breakdown(student, source="all"):
    return breakdown(StudentTopicStat.objects.filter(student=student), source)


def weak_topic_ids(student, limit=3):
    """Mashq uchun o'quvchining eng zaif mavzulari: ma'lumoti yetarli (5+ javob) va 80% dan past."""
    rows, _, _ = aggregate_stats(StudentTopicStat.objects.filter(student=student), "all")
    cand = [r for r in rows if r["status"] in (S.WEAK, S.MEDIUM)]
    cand.sort(key=lambda r: (r["percent"], -r["answered"]))
    return [r["key"][1] for r in cand[:limit]]


def topic_percent_map(student):
    """{topic_id: foiz} — mashq sahifasida mavzu yonida ko'rsatish uchun (guruh o'yini + mashq)."""
    acc = defaultdict(lambda: [0, 0])
    for st in StudentTopicStat.objects.filter(student=student, topic__isnull=False).exclude(source="pcep"):
        acc[st.topic_id][0] += st.answered
        acc[st.topic_id][1] += st.correct
    return {tid: round(c * 100 / a) for tid, (a, c) in acc.items() if a}


# ---------------------------------------------------------------- urinishlar tarixi
def _names(topics, limit=3):
    names = [t.name for t in topics]
    if len(names) > limit:
        return ", ".join(names[:limit]) + f" +{len(names) - limit}"
    return ", ".join(names) or "—"


def history(student, kind="all"):
    """Hamma turdagi tugatilgan urinishlar, yangisi birinchi."""
    from quiz import ranking

    rows = []
    if kind in ("all", "room"):
        parts = (
            Participant.objects.filter(student=student, status=Participant.Status.FINISHED)
            .select_related("room")
            .annotate(
                n=Count("answers", distinct=True),
                ok=Count("answers", filter=Q(answers__is_correct=True), distinct=True),
            )
            .filter(n__gt=0)
        )
        for p in parts:
            pct = round(p.ok * 100 / p.n, 1)
            rows.append({
                "kind": "room", "id": p.id, "date": p.finished_at or p.joined_at, "name": p.room.name,
                "score": p.score, "percent": pct, "result": str(p.room.grade_for_percent(pct)),
                "rank": ranking.rank_of(p), "correct": p.ok, "total": p.n,
                "results_open": p.room.results_visible and p.room.status == "finished",
            })
    if kind in ("all", "practice"):
        for a in PracticeAttempt.objects.filter(student=student, finished_at__isnull=False).prefetch_related("topics"):
            rows.append({
                "kind": "practice", "id": a.id, "date": a.finished_at, "name": _names(a.topics.all()),
                "score": None, "percent": round(a.percent, 1), "result": "—", "rank": None,
                "correct": a.correct, "total": a.total, "results_open": True,
            })
    if kind in ("all", "pcep"):
        for a in PcepAttempt.objects.filter(student=student, finished_at__isnull=False).select_related("module"):
            name = a.get_mode_display() + (f" · {a.module.number}-modul" if a.module else "")
            rows.append({
                "kind": "pcep", "id": a.id, "date": a.finished_at, "name": name,
                "score": None, "percent": round(a.percent, 1),
                "result": "O'tdi" if pcep_services.passed(a.percent) else "O'tmadi", "rank": None,
                "correct": a.correct, "total": a.total, "results_open": True,
            })
    for r in rows:
        r["kind_label"] = KIND_LABELS[r["kind"]]
    rows.sort(key=lambda r: r["date"], reverse=True)
    return rows


def summary(rows):
    """Statistika kartalari: yechilgan testlar soni, o'rtacha foiz, eng yaxshi natija."""
    if not rows:
        return {"count": 0, "average": 0, "best": 0}
    pcts = [r["percent"] for r in rows]
    return {"count": len(rows), "average": round(sum(pcts) / len(pcts)), "best": round(max(pcts))}


def growth(rows, limit=20):
    """O'sish grafigi: oxirgi urinishlar foizi (eskidan yangiga)."""
    last = list(reversed(rows[:limit]))
    return {
        "labels": [r["date"].astimezone().strftime("%d.%m") for r in last],
        "values": [r["percent"] for r in last],
        "kinds": [r["kind"] for r in last],
    }


def counts(student):
    return {
        "room": Participant.objects.filter(
            student=student, status=Participant.Status.FINISHED, answers__isnull=False
        ).distinct().count(),
        "practice": PracticeAttempt.objects.filter(student=student, finished_at__isnull=False).count(),
        "pcep": PcepAttempt.objects.filter(student=student, finished_at__isnull=False).count(),
    }


def violation_count(student):
    return Violation.objects.filter(participant__student=student).count()


def badges(rows):
    """Nishonlar: urinishlar tarixidan hisoblanadi (alohida saqlanmaydi)."""
    n = len(rows)
    by = lambda k: [r for r in rows if r["kind"] == k]
    best = max((r["percent"] for r in rows), default=0)
    defs = [
        ("🚀", "Birinchi qadam", "Birinchi testni tugatding", n >= 1),
        ("🔟", "10 ta test", "10 ta test yechding", n >= 10),
        ("🎯", "A'lochi", "Bitta testda 90% va undan yuqori", best >= 90),
        ("💯", "Mukammal", "Bitta testda 100%", best >= 100),
        ("📝", "Mashq ustasi", "5 ta mashq testi", len(by("practice")) >= 5),
        ("🎮", "O'yinchi", "3 ta guruh o'yini", len(by("room")) >= 3),
        ("🐍", "PCEP: o'tdi", "PCEP testidan 70% dan o'tding", any(r["result"] == "O'tdi" for r in by("pcep"))),
    ]
    return [{"icon": i, "title": t, "hint": h, "earned": ok} for i, t, h, ok in defs]


# ---------------------------------------------------------------- bitta urinish tafsiloti
def attempt_detail(kind, pk, student, as_teacher=False):
    """Natijalar va xatolar. Guruh o'yinida o'quvchiga faqat o'qituvchi ruxsat bergandan keyin."""
    if kind == "room":
        p = Participant.objects.select_related("room").filter(pk=pk, student=student).first()
        if not p:
            return None
        room = p.room
        if not as_teacher and not (room.results_visible and room.status == "finished"):
            return {"locked": True, "title": room.name, "items": []}
        return {"locked": False, "title": room.name, "items": review_payload(p), "kind": "room"}
    if kind == "practice":
        a = PracticeAttempt.objects.filter(pk=pk, student=student, finished_at__isnull=False).first()
        if not a:
            return None
        return {"locked": False, "title": "Mashq testi", "items": practice_items(a), "kind": "practice"}
    if kind == "pcep":
        a = PcepAttempt.objects.filter(pk=pk, student=student, finished_at__isnull=False).first()
        if not a:
            return None
        items = []
        for ans in a.answers.select_related("question").prefetch_related("question__options"):
            q = ans.question
            it = {"number": ans.order + 1, "topic": q.section, "is_correct": ans.is_correct, "text": q.text,
                  "code": q.code, "image": None, "options": []}
            if q.question_type not in q.INTERACTIVE:
                chosen = set(ans.selected_option_ids or [])
                by_id = {o.id: o for o in q.options.all()}
                it["options"] = [
                    {"text": by_id[i].text, "correct": by_id[i].is_correct, "selected": i in chosen}
                    for i in ans.option_order if i in by_id
                ]
            items.append(it)
        return {"locked": False, "title": a.get_mode_display(), "items": items, "kind": "pcep",
                "review_url": f"/pcep/attempt/{a.id}/review/"}
    return None


def practice_items(attempt):
    items = []
    for ans in attempt.answers.all():
        snap = ans.snapshot or {}
        by_id = {o["id"]: o for o in snap.get("options", [])}
        chosen = set(ans.selected_option_ids or [])
        items.append({
            "number": ans.order + 1,
            "topic": snap.get("topic", ""),
            "is_correct": ans.is_correct,
            "answered": ans.answered_at is not None,
            "text": snap.get("text", ""),
            "code": snap.get("code", ""),
            "image": snap.get("image"),
            "options": [
                {"text": by_id[i]["text"], "correct": by_id[i]["is_correct"], "selected": i in chosen}
                for i in ans.option_order if i in by_id
            ],
        })
    return items


# ---------------------------------------------------------------- sinf darajasida
def class_overview(school_class, source="all"):
    """Sinfning kuchli va zaif mavzulari + har bir mavzu bo'yicha qiynalayotgan o'quvchilar."""
    stat_qs = StudentTopicStat.objects.filter(student__school_class=school_class)
    data = breakdown(stat_qs, source, with_trend=False)
    source = data["source"]
    qs = stat_qs.select_related("student")
    if SOURCE_FILTERS[source]:
        qs = qs.filter(source=SOURCE_FILTERS[source])
    per = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # kalit -> o'quvchi -> [javob, to'g'ri]
    students = {}
    for st in qs:
        key = ("t", st.topic_id) if st.topic_id else ("p", st.pcep_section or "?")
        acc = per[key][st.student_id]
        acc[0] += st.answered
        acc[1] += st.correct
        students[st.student_id] = st.student
    for r in data["rows"] + [x for m in data["pcep_modules"] for x in m["children"]]:
        r["struggling"] = sorted(
            (
                {"student": students[sid], "percent": round(c * 100 / a), "answered": a}
                for sid, (a, c) in per[r["key"]].items()
                if a >= STRUGGLE_MIN and c * 100 / a < S.MEDIUM_FROM
            ),
            key=lambda x: x["percent"],
        )
    return data
