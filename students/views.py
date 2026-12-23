"""O'quvchi hisobi sahifalari: bosh sahifa, ro'yxatdan o'tish, kirish, profil, statistika."""
import json

from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_GET, require_POST

from quiz.models import Participant
from rooms.models import Room

from . import analytics, practice, services
from .auth import current_student, login_student, logout_student, student_required
from .models import Student
from .ratelimit import too_many


def _json(request):
    try:
        data = json.loads(request.body or "{}")
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def _safe_next(request, default="/"):
    nxt = request.POST.get("next") or request.GET.get("next") or ""
    ok = url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}, require_https=request.is_secure())
    return nxt if nxt and ok else default


# ---------------------------------------------------------------- bosh sahifa
def home(request):
    code = request.GET.get("code", "").strip()
    if code:
        return redirect("join", code=code)
    student = current_student(request)
    if student is None:
        return render(request, "student/landing.html")
    from quiz.services import class_rooms

    my_rooms = class_rooms(student)
    # «Hamma uchun» xonalar (sinfga bog'lanmagan): xona raqami + parol bilan
    open_room = Room.objects.filter(school_class__isnull=True).exclude(status=Room.Status.FINISHED).exists()
    live = (
        Participant.objects.filter(student=student)
        .exclude(status__in=[Participant.Status.KICKED])
        .exclude(room__status=Room.Status.FINISHED)
        .select_related("room")
        .first()
    )
    from lessons.content import WEB_COURSES
    from lessons.views import summary_for as lessons_summary
    from pcep import services as pcep_services
    from pcep.models import PcepAttempt
    from rooms.views import greeting

    rows = analytics.history(student)
    pcep_mine = PcepAttempt.objects.filter(student=student)
    hello, emoji = greeting()
    return render(request, "student/home.html", {
        "student": student,
        "open_room": open_room,
        "class_rooms": my_rooms,
        "live": live,
        "practice_enabled": practice.practice_enabled(student.school_class),
        "greeting": hello, "greeting_emoji": emoji,
        "summary": analytics.summary(rows),
        "recent": rows[:4],
        "pcep": {"ready": pcep_services.readiness(pcep_mine),
                 "done": pcep_mine.filter(finished_at__isnull=False).count(),
                 "pass_percent": pcep_services.PASS_PERCENT},
        "lessons": lessons_summary(student),
        # HTML va CSS kurslari: (kurs, holat) — bosh sahifada ikki karta
        "web_courses": [(c, lessons_summary(student, c.key)) for c in WEB_COURSES],
    })


# ---------------------------------------------------------------- kirish / chiqish
def login_view(request):
    if current_student(request):
        return redirect(_safe_next(request))
    error = ""
    if request.method == "POST":
        if too_many(request, "slogin", 15):
            error = "Juda ko'p urinish. Bir daqiqa kuting."
        else:
            student = services.authenticate(request.POST.get("username"), request.POST.get("code"))
            if student is None:
                error = "Login yoki parol noto'g'ri. Tekshirib, qayta yoz 🙂"
            elif not student.is_active:
                error = "So'roving hali tasdiqlanmagan. O'qituvchi tasdiqlashini kut 🕒"
            else:
                login_student(request, student)
                return redirect(_safe_next(request))
    return render(request, "student/login.html", {
        "error": error, "next": request.GET.get("next", ""), "username": request.POST.get("username", "")[:30],
    })


@require_POST
def logout_view(request):
    logout_student(request)
    return redirect("home")


# ---------------------------------------------------------------- ro'yxatdan o'tish (3 qadam)
def register_page(request):
    if current_student(request):
        return redirect("home")
    return render(request, "student/register.html")


@require_POST
def register_class(request):
    """1-qadam: sinf kodini tekshirish."""
    if too_many(request, "sclass", 20):
        return JsonResponse({"ok": False, "message": "Juda ko'p urinish. Bir daqiqa kuting."}, status=429)
    c = services.find_class(_json(request).get("code"))
    if not c:
        return JsonResponse({"ok": False, "message": "Sinf kodi topilmadi. O'qituvchingdan so'ra 🙂"})
    return JsonResponse({"ok": True, "class_name": c.name, "requires_approval": c.requires_approval})


@require_POST
def register_name(request):
    """2-qadam: bir sinfda bir xil ism-familiya bo'lsa ogohlantirish (davom etish mumkin)."""
    if too_many(request, "sname", 40):
        return JsonResponse({"ok": False, "message": "Juda ko'p urinish."}, status=429)
    d = _json(request)
    c = services.find_class(d.get("class_code"))
    if not c:
        return JsonResponse({"ok": False, "message": "Sinf kodi topilmadi"})
    first, last = services.clean_name(d.get("first_name")), services.clean_name(d.get("last_name"))
    if not first or not last:
        return JsonResponse({"ok": False, "message": "Ism va familiyani yoz 🙂"})
    return JsonResponse({"ok": True, "duplicate": services.duplicate_name_exists(c, first, last),
                         "username": services.suggest_username(first)})


@require_POST
def register_submit(request):
    """3-qadam: login va parol bilan ro'yxatdan o'tish."""
    if too_many(request, "sreg", 15):
        return JsonResponse({"ok": False, "message": "Juda ko'p urinish. Bir daqiqa kuting."}, status=429)
    d = _json(request)
    try:
        student = services.register(
            d.get("class_code"), d.get("first_name"), d.get("last_name"), d.get("username"), d.get("code"), d.get("code2")
        )
    except services.AccountError as e:
        return JsonResponse({"ok": False, "field": e.field, "message": e.message})
    pending = not student.is_active
    if not pending:
        login_student(request, student)
    return JsonResponse({"ok": True, "pending": pending})


# ---------------------------------------------------------------- profil
@student_required
def profile(request):
    student = request.student
    kind = request.GET.get("tur", "all")
    kind = kind if kind in ("room", "practice", "pcep") else "all"
    all_rows = analytics.history(student)
    rows = all_rows if kind == "all" else [r for r in all_rows if r["kind"] == kind]
    return render(request, "student/profile.html", {
        "student": student,
        "summary": analytics.summary(all_rows),
        "growth": analytics.growth(all_rows),
        "rows": rows,
        "kind": kind,
        "badges": analytics.badges(all_rows),
        "bd": analytics.student_breakdown(student, "all"),
        "source": "all",
        "source_labels": analytics.SOURCE_LABELS,
        "detail_base": "/hisob/urinish/",
        "can_practice": practice.practice_enabled(student.school_class),
    })


@student_required
def stats_page(request):
    student = request.student
    source = analytics.normalize_source(request.GET.get("manba"))
    return render(request, "student/stats.html", {
        "student": student,
        "bd": analytics.student_breakdown(student, source),
        "source": source,
        "source_labels": analytics.SOURCE_LABELS,
        "can_practice": practice.practice_enabled(student.school_class),
    })


@student_required
@require_POST
def change_code(request):
    if too_many(request, "schange", 10):
        return JsonResponse({"ok": False, "message": "Juda ko'p urinish. Bir daqiqa kuting."}, status=429)
    d = _json(request)
    try:
        services.change_code(request.student, d.get("current"), d.get("code"), d.get("code2"))
    except services.AccountError as e:
        return JsonResponse({"ok": False, "field": e.field, "message": e.message})
    return JsonResponse({"ok": True})


@student_required
@require_POST
def change_username(request):
    if too_many(request, "suser", 10):
        return JsonResponse({"ok": False, "message": "Juda ko'p urinish. Bir daqiqa kuting."}, status=429)
    try:
        services.set_username(request.student, _json(request).get("username"))
    except services.AccountError as e:
        return JsonResponse({"ok": False, "field": e.field, "message": e.message})
    return JsonResponse({"ok": True, "username": request.student.username})


@student_required
@require_GET
def attempt_detail(request, kind, pk):
    """Qator bosilganda natijalar va xatolar. Faqat O'ZINING urinishlari."""
    data = analytics.attempt_detail(kind, pk, request.student, as_teacher=False)
    if data is None:
        raise Http404
    return JsonResponse(data)
