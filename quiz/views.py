import json

from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from rooms.models import Room
from students.auth import current_student

from . import services
from .services import GameError


def join_page(request, code):
    """QR-kod manzili: kirgan o'quvchiga parol so'raladi, kirmaganga avval hisobga kirish."""
    student = current_student(request)
    if student is None:
        return redirect(f"/hisob/kirish/?next=/kirish/{code}/")
    room = Room.objects.filter(code=code).select_related("school_class").first()
    # sinf xonasi: o'z sinfi o'quvchisidan faqat parol so'raladi, boshqa sinfga kirish yopiq
    class_room = room is not None and room.school_class_id is not None
    wrong_class = class_room and room.school_class_id != student.school_class_id
    return render(request, "student/join.html", {
        "code": code, "room": room, "student": student, "class_room": class_room, "wrong_class": wrong_class,
    })


def _client_ip(request):
    return request.META.get("REMOTE_ADDR", "?")


@require_POST
def join_api(request):
    # parolni taxmin qilishdan himoya: IP bo'yicha daqiqasiga 20 urinish
    key = f"joinrate:{_client_ip(request)}"
    try:
        cache.add(key, 0, 60)
        if cache.incr(key) > 20:
            return JsonResponse({"ok": False, "message": "Juda ko'p urinish. Bir daqiqa kuting."}, status=429)
    except Exception:
        pass
    student = current_student(request)
    if student is None:
        return JsonResponse({"ok": False, "message": "Avval hisobingga kir", "code": "login"}, status=401)
    try:
        data = json.loads(request.body or "{}")
        room_id = data.get("room")
        room_id = int(room_id) if room_id not in (None, "") else None
        p = services.join_room(data.get("code"), data.get("password"), student, room_id=room_id)
    except GameError as e:
        return JsonResponse({"ok": False, "message": e.message, "code": e.code}, status=400)
    except (ValueError, TypeError):
        return JsonResponse({"ok": False, "message": "Noto'g'ri so'rov"}, status=400)
    resp = JsonResponse({"ok": True, "token": p.session_token})
    # token cookie'da ham saqlanadi: WebSocket faqat shu brauzerdan ochila oladi
    resp.set_cookie("pt", p.session_token, max_age=86400, httponly=True, samesite="Lax")
    return resp


def play(request):
    return render(request, "student/play.html")
