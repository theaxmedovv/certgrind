"""Baholash jadvali (o'qituvchi paneli): sinflar ro'yxati, sinfning kunlik jadvali va katakchalarni saqlash."""
import json

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_POST

from questions.models import SchoolClass
from students.models import Student

from .models import DayGrade, Mark

RECENT_DAYS = 10
NOTE_LENGTH = DayGrade._meta.get_field("note").max_length


def _day(raw, today):
    """So'rovdagi sana (YYYY-MM-DD). Bo'sh, noto'g'ri yoki kelajakdagi bo'lsa None."""
    try:
        day = parse_date(raw or "")
    except (TypeError, ValueError):
        return None
    return day if day and day <= today else None


@login_required
def index(request):
    """Barcha sinflar: birini bosib, shu sinfning jadvali ochiladi."""
    today = timezone.localdate()
    graded = Q()
    for field in DayGrade.CRITERIA:
        graded |= Q(**{f"students__day_grades__{field}__isnull": False})
    active = Q(students__status=Student.Status.ACTIVE)
    classes = SchoolClass.objects.annotate(
        n_students=Count("students", filter=active, distinct=True),
        n_graded=Count("students", filter=active & Q(students__day_grades__date=today) & graded, distinct=True),
    ).order_by("name")
    return render(request, "journal/index.html", {"classes": classes, "today": today})


@login_required
def sheet(request, pk):
    """Sinfning bir kunlik baholash jadvali. Sana berilmasa — bugun."""
    school_class = get_object_or_404(SchoolClass, pk=pk)
    today = timezone.localdate()
    day = _day(request.GET.get("sana"), today) or today
    students = list(
        school_class.students.filter(status=Student.Status.ACTIVE).order_by("last_name", "first_name", "pk")
    )
    grades = {g.student_id: g for g in DayGrade.objects.filter(student__in=students, date=day)}
    labels = {f: DayGrade._meta.get_field(f).verbose_name for f in DayGrade.CRITERIA}
    rows = []
    for student in students:
        grade = grades.get(student.pk) or DayGrade(student=student, date=day)
        rows.append({
            "student": student,
            "cells": [
                {"field": f, "label": labels[f], "mark": None if getattr(grade, f) is None else Mark(getattr(grade, f))}
                for f in DayGrade.CRITERIA
            ],
            "overall": grade.overall,
            "note": grade.note,
        })
    recent = (
        DayGrade.objects.filter(student__school_class=school_class)
        .values_list("date", flat=True).distinct().order_by("-date")[:RECENT_DAYS]
    )
    return render(request, "journal/sheet.html", {
        "c": school_class,
        "day": day,
        "today": today,
        "rows": rows,
        "labels": labels.values(),
        "marks": list(Mark),
        "recent": recent,
        "n_pending": school_class.students.filter(status=Student.Status.PENDING).count(),
    })


def _error(message, status=400):
    return JsonResponse({"ok": False, "message": message}, status=status)


@login_required
@require_POST
def save(request, pk):
    """Bitta katakchani saqlaydi va qatorning yangi umumiy natijasini qaytaradi."""
    school_class = get_object_or_404(SchoolClass, pk=pk)
    try:
        data = json.loads(request.body)
        student_id = int(data["student"])
        field, value, raw_day = data["field"], data["value"], data["date"]
    except (KeyError, TypeError, ValueError):
        return _error("Noto'g'ri so'rov")
    day = _day(raw_day, timezone.localdate())
    if day is None:
        return _error("Sana noto'g'ri")
    if not isinstance(value, str):
        return _error("Qiymat noto'g'ri")
    if field == "note":
        value = value.strip()[:NOTE_LENGTH]
    elif field in DayGrade.CRITERIA:
        if value not in ("", *(str(m.value) for m in Mark)):
            return _error("Baho noto'g'ri")
        value = int(value) if value else None
    else:
        return _error("Noma'lum ustun")
    student = school_class.students.filter(pk=student_id, status=Student.Status.ACTIVE).first()
    if student is None:
        return _error("O'quvchi bu sinfda yo'q", status=404)

    grade, _ = DayGrade.objects.update_or_create(student=student, date=day, defaults={field: value})
    grade.refresh_from_db()
    overall = grade.overall
    # hamma katakcha bo'shatilgan qator saqlanmaydi (shart bazada tekshiriladi)
    DayGrade.objects.filter(pk=grade.pk, note="", **{f"{f}__isnull": True for f in DayGrade.CRITERIA}).delete()
    return JsonResponse({
        "ok": True,
        "overall": None if overall is None else {"label": overall.label, "css": overall.css},
    })
