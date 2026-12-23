"""PCEP darsliklari sahifalari.

* O'quvchi: /pcep/darsliklar/ (ro'yxat) va /pcep/darsliklar/<slug>/ — faqat o'qituvchi ochgan darsliklar.
* O'qituvchi: /panel/pcep/darsliklar/ — qaysi darsliklar ochiq turishini tanlaydi (bittalab, modul bo'yicha yoki hammasi).
  O'qituvchi o'quvchi sahifalarini ham ko'ra oladi: unga barcha darsliklar ko'rinadi, yopiqlari belgilangan.
"""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from students import auth

from . import lessons as content
from .models import PcepLessonOpen, PcepQuestion

member_required = auth.member_required("pcep:lessons")
LANG_KEY = "pcep_til"          # sessiyada: tanlangan til («uz» yoki «en»)


def lesson_lang(request):
    """?til=en|uz bilan tanlanadi va sessiyada eslab qolinadi; standart — o'zbekcha."""
    til = request.GET.get("til")
    if til in content.LANGS:
        request.session[LANG_KEY] = til
        return til
    til = request.session.get(LANG_KEY)
    return til if til in content.LANGS else "uz"


def open_slugs():
    return set(PcepLessonOpen.objects.values_list("lesson", flat=True))


def visible_lessons(as_teacher, opened=None):
    """O'qituvchiga hamma darsliklar, o'quvchiga faqat ochilganlari (tartib saqlanadi)."""
    lessons = content.all_lessons()
    if as_teacher:
        return lessons
    opened = open_slugs() if opened is None else opened
    return tuple(x for x in lessons if x.slug in opened)


def lang_links(request, lang):
    return [{"code": code, "name": content.LANG_NAMES[code], "active": code == lang, "url": f"{request.path}?til={code}"}
            for code in content.LANGS]


def page_labels(lesson, lang):
    """Darslik sahifasidagi yozuvlar matn tilida (sayt menyusi o'zbekcha qoladi)."""
    m = lesson.module
    if lang == "en":
        return {
            "back": "PCEP lessons", "group": f"Module {m}" if m else "Introduction",
            "eyebrow": f"{lesson.section} · {content.SECTION_EN[lesson.section]}" if m else "PCEP-30-02 · about the exam",
            "minutes": "min", "questions": f"{lesson.en.quiz_count} questions", "runnable": "Runnable code",
            "toc": "In this lesson", "prev": "Previous lesson", "next": "Next lesson",
            "try_title": "Now test yourself",
            "try_text": f"10 questions from the Module {m} test. Answers are checked and explained at the end.",
            "try_btn": f"Module {m} test",
        }
    return {
        "back": "PCEP darsliklari", "group": f"{m}-modul" if m else "Kirish",
        "eyebrow": f"{lesson.section} · {lesson.section_name}" if m else "PCEP-30-02 · imtihon haqida",
        "minutes": "daqiqa", "questions": f"{lesson.uz.quiz_count} ta savol", "runnable": "Kodni ishga tushirish mumkin",
        "toc": "Bu darslikda", "prev": "Oldingi darslik", "next": "Keyingi darslik",
        "try_title": "Endi o'zingizni sinab ko'ring",
        "try_text": f"{m}-modul testidan 10 ta savol: javoblar oxirida tekshiriladi va tushuntiriladi.",
        "try_btn": f"{m}-modul testi",
    }


@member_required
def lesson_list(request):
    ctx = auth.shell(request)
    lang = lesson_lang(request)
    opened = open_slugs()
    shown = visible_lessons(ctx["as_teacher"], opened)
    rows = {x.slug: {"l": x, "t": x.text(lang), "open": x.slug in opened} for x in shown}
    groups = [{**g, "rows": [rows[x.slug] for x in g["lessons"]]} for g in content.groups(shown)]
    every = content.all_lessons()
    return render(request, "pcep/lessons/index.html", {
        **ctx, "lang": lang, "langs": lang_links(request, lang), "groups": groups,
        "total": len(every), "open_n": sum(1 for x in every if x.slug in opened),
        "minutes": sum(x.minutes for x in shown),
    })


@member_required
def lesson_detail(request, slug):
    lesson = content.get(slug)
    if lesson is None:
        raise Http404("Bunday darslik yo'q")
    ctx = auth.shell(request)
    opened = open_slugs()
    if not ctx["as_teacher"] and lesson.slug not in opened:
        messages.info(request, "Bu darslik hali ochilmagan: ustozingiz ochganda shu ro'yxatda paydo bo'ladi.")
        return redirect("pcep:lessons")
    lang = lesson_lang(request)
    seq = visible_lessons(ctx["as_teacher"], opened)
    i = seq.index(lesson)
    return render(request, "pcep/lessons/detail.html", {
        **ctx, "lesson": lesson, "v": lesson.text(lang), "lang": lang, "langs": lang_links(request, lang),
        "is_open": lesson.slug in opened, "ui": page_labels(lesson, lang),
        "test_n": PcepQuestion.objects.filter(bank="module", module__number=lesson.module).count() if lesson.module else 0,
        "prev": seq[i - 1] if i > 0 else None, "next": seq[i + 1] if i + 1 < len(seq) else None,
        "prev_t": seq[i - 1].text(lang) if i > 0 else None, "next_t": seq[i + 1].text(lang) if i + 1 < len(seq) else None,
        "group_rows": [{"l": x, "t": x.text(lang)} for x in seq if x.group == lesson.group],
    })


# ============================================================================ o'qituvchi
@login_required
def manage(request):
    lessons = content.all_lessons()
    rows = {r.lesson: r for r in PcepLessonOpen.objects.select_related("opened_by")}
    groups = []
    for g in content.groups(lessons):
        items = [{"l": x, "row": rows.get(x.slug)} for x in g["lessons"]]
        groups.append({**g, "items": items, "open_n": sum(1 for r in items if r["row"])})
    return render(request, "pcep/manage/lessons.html", {
        "groups": groups, "total": len(lessons), "open_n": sum(1 for x in lessons if x.slug in rows),
    })


@login_required
@require_POST
def manage_set(request):
    """Darsliklarni ochadi yoki yopadi. holat=och|yop; qaysilari: hammasi=1, guruh=<kirish|1..4> yoki darslik=<slug> (bir nechta)."""
    action = request.POST.get("holat")
    lessons = content.all_lessons()
    if request.POST.get("hammasi") == "1":
        targets = list(lessons)
    elif request.POST.get("guruh"):
        targets = [x for x in lessons if x.group == request.POST["guruh"]]
    else:
        wanted = set(request.POST.getlist("darslik"))
        targets = [x for x in lessons if x.slug in wanted]
    back = redirect("pcep:manage_lessons")
    if request.POST.get("next") == "darslik" and len(targets) == 1:
        back = redirect("pcep:lesson", slug=targets[0].slug)
    if action not in ("och", "yop") or not targets:
        messages.error(request, "Qaysi darslikni ochish yoki yopishni tanlang.")
        return back
    slugs = [x.slug for x in targets]
    if action == "och":
        have = set(PcepLessonOpen.objects.filter(lesson__in=slugs).values_list("lesson", flat=True))
        PcepLessonOpen.objects.bulk_create([PcepLessonOpen(lesson=s, opened_by=request.user) for s in slugs if s not in have],
                                           ignore_conflicts=True)
    else:
        PcepLessonOpen.objects.filter(lesson__in=slugs).delete()
    word = "ochildi" if action == "och" else "yopildi"
    if len(targets) == 1:
        messages.success(request, f"«{targets[0].title}» darsligi {word}.")
    else:
        messages.success(request, f"{len(targets)} ta darslik {word}.")
    return back
