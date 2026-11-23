"""Mashq testi sahifalari (o'quvchi o'zi yechadi)."""
import json

from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from . import analytics, practice
from .auth import student_required
from .models import PracticeAttempt


def _json(request):
    try:
        data = json.loads(request.body or "{}")
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def _attempt(request, pk):
    return get_object_or_404(PracticeAttempt, pk=pk, student=request.student)  # faqat o'zining urinishi


def _fail(e, status=400):
    return JsonResponse({"ok": False, "message": e.message, "code": e.code}, status=status)


@student_required
def index(request):
    student = request.student
    enabled = practice.practice_enabled(student.school_class)
    pct = analytics.topic_percent_map(student)
    subjects = {}
    for t in practice.open_topics(student.school_class):
        s = subjects.setdefault(t.subject_id, {"name": t.subject.name if t.subject else "Boshqa", "topics": []})
        s["topics"].append({"id": t.id, "name": t.name, "n": t.n, "percent": pct.get(t.id)})
    return render(request, "student/practice.html", {
        "student": student,
        "enabled": enabled,
        "subjects": list(subjects.values()),
        "min_q": practice.MIN_QUESTIONS,
        "max_q": practice.MAX_QUESTIONS,
        "has_weak": bool(analytics.weak_topic_ids(student)) if enabled else False,
    })


@student_required
@require_POST
def start(request):
    d = _json(request)
    try:
        attempt = practice.start_attempt(
            request.student, d.get("topics"), d.get("count"),
            learning_mode=bool(d.get("learning_mode", True)), timer_minutes=d.get("timer"),
        )
    except practice.PracticeError as e:
        return _fail(e)
    return JsonResponse({"ok": True, "url": f"/mashq/{attempt.id}/"})


@student_required
@require_POST
def start_weak(request):
    d = _json(request)
    try:
        attempt = practice.start_weak_attempt(
            request.student, d.get("count") or 20,
            learning_mode=bool(d.get("learning_mode", True)), timer_minutes=d.get("timer"),
        )
    except practice.PracticeError as e:
        return _fail(e)
    return JsonResponse({"ok": True, "url": f"/mashq/{attempt.id}/"})


@student_required
def play(request, pk):
    attempt = _attempt(request, pk)
    if attempt.finished_at:
        return redirect("practice_result", pk=attempt.id)
    if practice.deadline_passed(attempt):
        practice.finish_attempt(attempt)
        return redirect("practice_result", pk=attempt.id)
    data = {
        "id": attempt.id,
        "learning_mode": attempt.learning_mode,
        "remaining": practice.remaining_seconds(attempt),
        "questions": practice.client_questions(attempt),
    }
    return render(request, "student/practice_play.html", {"attempt": attempt, "data": data})


@student_required
@require_POST
def answer(request, pk):
    attempt = _attempt(request, pk)
    d = _json(request)
    try:
        out = practice.submit_answer(attempt, d.get("answer"), d.get("option"))
    except practice.PracticeError as e:
        return _fail(e, 409 if e.code in ("answered", "finished", "timeout") else 400)
    return JsonResponse(out)


@student_required
@require_POST
def finish(request, pk):
    attempt = practice.finish_attempt(_attempt(request, pk))
    return JsonResponse({"ok": True, "url": f"/mashq/{attempt.id}/natija/"})


@student_required
def result(request, pk):
    attempt = _attempt(request, pk)
    if not attempt.finished_at:
        return redirect("practice_play", pk=attempt.id)
    ctx = practice.result_payload(attempt)
    ctx["student"] = request.student
    return render(request, "student/practice_result.html", ctx)


@student_required
@require_POST
def retry(request, pk):
    attempt = _attempt(request, pk)
    if not attempt.finished_at:
        raise Http404
    try:
        new = practice.start_mistakes_attempt(request.student, attempt)
    except practice.PracticeError as e:
        return _fail(e)
    return JsonResponse({"ok": True, "url": f"/mashq/{new.id}/"})
