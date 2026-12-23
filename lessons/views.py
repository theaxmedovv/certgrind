"""Darslar: o'quvchi kabinetida va o'qituvchi panelida.

* Python kursi: /darslar/, /darslar/<slug>/ va /panel/darslar/;
* HTML kursi: /html/, /html/<slug>/ va /panel/html/; CSS kursi: /css/, /css/<slug>/ va /panel/css/.

Sahifalar bitta: kurs URL'dagi ``course`` argumenti bilan tanlanadi (``content.COURSES``).
"""
from collections import Counter, defaultdict
from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from students.auth import current_student, member_required, shell

from . import content
from .models import LessonProgress



def member(view):
    """Faqat kirgan o'quvchi yoki o'qituvchi; POST'dan keyin kirish sahifasi shu kurs ro'yxatiga qaytaradi."""

    @wraps(view)
    def wrapper(request, *args, course="python", **kwargs):
        guarded = member_required(content.COURSES[course].index_url)(view)
        return guarded(request, *args, course=course, **kwargs)

    return wrapper


def _lesson_or_404(course, slug):
    lesson = course.get(slug)
    if lesson is None:
        raise Http404("Bunday dars yo'q")
    return lesson


def progress_map(student, course=content.PYTHON):
    if student is None:
        return {}
    return {p.lesson: p for p in LessonProgress.objects.filter(student=student, course=course.key)}


def next_lesson(lessons, progress, course=content.PYTHON):
    """Davom ettirish uchun dars: oxirgi ochilgan, lekin tugatilmagan dars; bo'lmasa birinchi tugatilmagani."""
    unfinished = [p for p in progress.values() if p.completed_at is None and course.get(p.lesson)]
    if unfinished:
        return course.get(max(unfinished, key=lambda p: p.seen_at).lesson)
    return next((x for x in lessons if x.slug not in progress or progress[x.slug].completed_at is None), None)


def summary_for(student, course="python"):
    """O'quvchi bosh sahifasi uchun qisqa holat (kurs: «python», «html» yoki «css»)."""
    course = content.COURSES[course]
    lessons = course.all_lessons()
    progress = progress_map(student, course)
    done = sum(1 for x in lessons if x.slug in progress and progress[x.slug].completed_at)
    return {"total": len(lessons), "done": done, "pct": round(100 * done / len(lessons)) if lessons else 0,
            "next": next_lesson(lessons, progress, course), "started": bool(progress)}


@member
def index(request, course):
    course = content.COURSES[course]
    student = current_student(request)
    lessons = course.all_lessons()
    progress = progress_map(student, course)
    done = {slug for slug, p in progress.items() if p.completed_at}
    parts = []
    for key, title, emoji, items in course.grouped(lessons):
        parts.append({"key": key, "title": title, "emoji": emoji, "done": sum(1 for x in items if x.slug in done),
                      "lessons": [{"l": x, "p": progress.get(x.slug)} for x in items]})
    n_done = sum(1 for x in lessons if x.slug in done)
    return render(request, "lessons/index.html", shell(
        request, course=course, courses=content.COURSES.values(), parts=parts, total=len(lessons), done=n_done,
        pct=round(100 * n_done / len(lessons)) if lessons else 0,
        next=next_lesson(lessons, progress, course) if student else (lessons[0] if lessons else None),
        started=bool(progress), minutes=sum(x.minutes for x in lessons),
        tasks=sum(len(x.tasks) for x in lessons),
    ))


@member
def detail(request, slug, course):
    course = content.COURSES[course]
    lesson = _lesson_or_404(course, slug)
    student = current_student(request)
    progress = None
    if student:
        progress, created = LessonProgress.objects.get_or_create(student=student, course=course.key, lesson=lesson.slug)
        if not created:
            progress.save(update_fields=["seen_at"])   # «davom ettirish» uchun oxirgi ko'rilgan vaqt
    prev, nxt = course.neighbors(lesson)
    pmap = progress_map(student, course)
    part_lessons = [{"l": x, "done": bool(pmap.get(x.slug) and pmap[x.slug].completed_at)}
                    for x in course.all_lessons() if x.part == lesson.part]
    return render(request, "lessons/detail.html", shell(
        request, course=course, lesson=lesson, progress=progress, prev=prev, next=nxt, part_lessons=part_lessons,
        done_count=sum(1 for p in pmap.values() if p.completed_at), total=len(course.all_lessons()),
    ))


@member
@require_POST
def complete(request, slug, course):
    course = content.COURSES[course]
    lesson = _lesson_or_404(course, slug)
    student = current_student(request)
    if student is None:                       # o'qituvchi darsni ko'rib chiqmoqda — jarayon yozilmaydi
        return redirect(course.detail_url, slug=lesson.slug)
    try:
        correct = int(request.POST.get("quiz_correct", 0))
    except ValueError:
        correct = 0
    correct = max(0, min(correct, lesson.quiz_count))
    progress, _ = LessonProgress.objects.get_or_create(student=student, course=course.key, lesson=lesson.slug)
    first_time = progress.completed_at is None
    if first_time:
        progress.completed_at = timezone.now()
    progress.quiz_total = lesson.quiz_count
    progress.quiz_correct = max(progress.quiz_correct, correct)
    progress.save()
    _, nxt = course.neighbors(lesson)
    if first_time:
        messages.success(request, f"Barakalla! «{lesson.title}» darsi tugatildi. 🎉")
    if nxt:
        return redirect(course.detail_url, slug=nxt.slug)
    return redirect(course.index_url)


# ============================================================================ o'qituvchi
@login_required
def panel(request, course="python"):
    """O'quvchilarning darslar bo'yicha jarayoni (sinf bo'yicha)."""
    from questions.models import SchoolClass
    from students.models import Student

    course = content.COURSES[course]
    lessons = course.all_lessons()
    valid = {x.slug for x in lessons}
    classes = list(SchoolClass.objects.order_by("name"))
    sel = request.GET.get("sinf", "")
    students = Student.objects.filter(status=Student.Status.ACTIVE).select_related("school_class")
    if sel.isdigit():
        students = students.filter(school_class_id=int(sel))

    rows = defaultdict(lambda: {"done": 0, "correct": 0, "total": 0, "last": None, "seen": None})
    per_lesson = Counter()
    for p in LessonProgress.objects.filter(student__in=students, course=course.key, lesson__in=valid).order_by("seen_at"):
        r = rows[p.student_id]
        r["seen"], r["last"] = p.seen_at, p.lesson          # tartib: oxirgisi — eng so'nggi ko'rilgani
        if p.completed_at:
            r["done"] += 1
            r["correct"] += p.quiz_correct
            r["total"] += p.quiz_total
            per_lesson[p.lesson] += 1

    if sel.isdigit():
        people = list(students.order_by("last_name", "first_name"))           # sinf tanlansa — hammasi
    else:
        people = list(students.filter(pk__in=list(rows)).order_by("last_name", "first_name"))
    table = []
    for s in people:
        r = rows.get(s.pk) or {"done": 0, "correct": 0, "total": 0, "last": None, "seen": None}
        table.append({"s": s, "done": r["done"], "pct": round(100 * r["done"] / len(lessons)) if lessons else 0,
                      "quiz": round(100 * r["correct"] / r["total"]) if r["total"] else None,
                      "last": course.get(r["last"]) if r["last"] else None, "seen": r["seen"]})
    table.sort(key=lambda r: (-r["done"], r["s"].last_name, r["s"].first_name))

    active = [r for r in table if r["done"] or r["last"]]
    quiz = [r["quiz"] for r in table if r["quiz"] is not None]
    base = len(people) if sel.isdigit() else len(active)
    return render(request, "lessons/panel.html", {
        "course": course, "courses": content.COURSES.values(), "classes": classes, "sel_class": sel, "table": table[:200], "table_more": max(0, len(table) - 200),
        "tiles": {"lessons": len(lessons), "minutes": sum(x.minutes for x in lessons), "active": len(active),
                  "completed": sum(per_lesson.values()), "quiz": round(sum(quiz) / len(quiz)) if quiz else None},
        "lesson_rows": [{"l": x, "n": per_lesson[x.slug], "pct": round(100 * per_lesson[x.slug] / base) if base else 0}
                        for x in lessons],
        "base": base,
    })
