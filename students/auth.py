"""O'quvchi sessiyasi (o'qituvchining Django User sessiyasidan alohida kalit bilan)."""
from functools import wraps
from urllib.parse import quote

from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import timezone

from .models import Student

SESSION_KEY = "student_id"
ACTIVITY_THROTTLE = 300  # soniya


def current_student(request):
    """Joriy kirgan va faol o'quvchi (yoki None). So'rov davomida keshlanadi."""
    if hasattr(request, "_student"):
        return request._student
    student = None
    sid = request.session.get(SESSION_KEY)
    if sid:
        student = Student.objects.select_related("school_class").filter(
            pk=sid, status=Student.Status.ACTIVE
        ).first()
        if student is None:
            request.session.pop(SESSION_KEY, None)
        else:
            now = timezone.now()
            if not student.last_active_at or (now - student.last_active_at).total_seconds() > ACTIVITY_THROTTLE:
                Student.objects.filter(pk=student.pk).update(last_active_at=now)
    request._student = student
    return student


def login_student(request, student):
    request.session.cycle_key()
    request.session[SESSION_KEY] = student.id
    request._student = student
    Student.objects.filter(pk=student.pk).update(last_active_at=timezone.now())


def logout_student(request):
    request.session.pop(SESSION_KEY, None)
    request._student = None


def student_required(view):
    """Sahifalar uchun: kirmagan bo'lsa kirish sahifasiga. JSON so'rovlarga 401."""

    @wraps(view)
    def wrapper(request, *args, **kwargs):
        student = current_student(request)
        if student is None:
            if request.headers.get("x-requested-with") == "fetch" or request.content_type == "application/json":
                return JsonResponse({"ok": False, "message": "Avval hisobingga kir"}, status=401)
            return redirect(f"/hisob/kirish/?next={request.path}")
        request.student = student
        return view(request, *args, **kwargs)

    return wrapper


def shell(request, **ctx):
    """Sahifa qaysi ramkada ochilishini aniqlaydi: o'quvchi kabineti yoki (sinab ko'rayotgan) o'qituvchi paneli.
    Shablonlar `{% extends base_template %}` bilan foydalanadi (PCEP, Darslar)."""
    student = current_student(request)
    teacher = student is None and request.user.is_authenticated
    return {"base_template": "teacher/base.html" if teacher else "student/base.html",
            "student": student, "as_teacher": teacher, **ctx}


def member_required(fallback):
    """Sahifa faqat kirgan o'quvchi yoki o'qituvchi uchun; boshqalar o'quvchi kirish sahifasiga yuboriladi.
    fallback — POST so'rovda kirgandan keyin qaytiladigan sahifa nomi (masalan, "pcep:home")."""

    def decorator(view):
        @wraps(view)
        def wrapper(request, *args, **kwargs):
            if current_student(request) or request.user.is_authenticated:
                return view(request, *args, **kwargs)
            nxt = request.get_full_path() if request.method == "GET" else reverse(fallback)
            return redirect(f"{reverse('student_login')}?next={quote(nxt)}")

        return wrapper

    return decorator
