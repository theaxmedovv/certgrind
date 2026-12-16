"""O'qituvchi paneli: o'quvchilar, sinf tahlili, sinf sozlamalari (kod, tasdiqlash, mashq testi)."""
from collections import Counter

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from questions.models import SchoolClass, Subject, Topic, generate_class_code

from . import analytics, practice, services
from .models import Student


def _name_key(s):
    return (s.school_class_id, s.first_name.strip().lower(), s.last_name.strip().lower())


@login_required
def student_list(request):
    qs = Student.objects.select_related("school_class").annotate(
        practice_n=Count("practice_attempts", filter=Q(practice_attempts__finished_at__isnull=False), distinct=True),
        pcep_n=Count("pcep_attempts", filter=Q(pcep_attempts__finished_at__isnull=False), distinct=True),
        room_n=Count("participations", filter=Q(participations__status="finished"), distinct=True),
    )
    cls = request.GET.get("sinf", "")
    q = request.GET.get("q", "").strip()
    if cls.isdigit():
        qs = qs.filter(school_class_id=int(cls))
    if q:
        qs = qs.filter(Q(first_name__icontains=q) | Q(last_name__icontains=q) | Q(username__icontains=q))
    students = list(qs)
    # "takror ism": bir sinfda bir xil ism-familiya (butun sinf bo'yicha sanaladi, filtrdan qat'i nazar)
    dup_keys = {
        k for k, n in Counter(
            _name_key(s) for s in Student.objects.only("first_name", "last_name", "school_class_id")
        ).items() if n > 1
    }
    for s in students:
        s.is_duplicate = _name_key(s) in dup_keys
    return render(request, "teacher/students.html", {
        "students": [s for s in students if s.is_active],
        "pending": [s for s in students if not s.is_active],
        "classes": SchoolClass.objects.all(),
        "sel_class": cls,
        "q": q,
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("school_class"), pk=pk)
    kind = request.GET.get("tur", "all")
    kind = kind if kind in ("room", "practice", "pcep") else "all"
    source = analytics.normalize_source(request.GET.get("manba"))
    all_rows = analytics.history(student)
    rows = all_rows if kind == "all" else [r for r in all_rows if r["kind"] == kind]
    dup = Student.objects.filter(
        school_class=student.school_class, first_name__iexact=student.first_name, last_name__iexact=student.last_name
    ).exclude(pk=student.pk).exists()
    return render(request, "teacher/student_detail.html", {
        "student": student,
        "is_duplicate": dup,
        "summary": analytics.summary(all_rows),
        "growth": analytics.growth(all_rows),
        "rows": rows,
        "kind": kind,
        "counts": analytics.counts(student),
        "violations": analytics.violation_count(student),
        "badges": analytics.badges(all_rows),
        "bd": analytics.student_breakdown(student, source),
        "source": source,
        "source_labels": analytics.SOURCE_LABELS,
        "classes": SchoolClass.objects.all(),
        "detail_base": f"/panel/oquvchilar/{student.pk}/urinish/",
    })


@login_required
@require_POST
def student_update(request, pk):
    """Ism va sinfni faqat o'qituvchi o'zgartira oladi."""
    student = get_object_or_404(Student, pk=pk)
    first, last = services.clean_name(request.POST.get("first_name")), services.clean_name(request.POST.get("last_name"))
    cls = SchoolClass.objects.filter(pk=request.POST.get("school_class") or 0).first()
    if not (first and last and cls) or len(first) > 60 or len(last) > 60:
        messages.error(request, "Ism, familiya va sinfni to'g'ri kiriting")
    else:
        student.first_name, student.last_name, student.school_class = first, last, cls
        student.save(update_fields=["first_name", "last_name", "school_class"])
        messages.success(request, "O'quvchi ma'lumoti saqlandi")
    return redirect("student_detail", pk=pk)


@login_required
@require_POST
def student_set_username(request, pk):
    """O'quvchining loginini o'qituvchi o'zgartiradi."""
    student = get_object_or_404(Student, pk=pk)
    try:
        services.set_username(student, request.POST.get("username"))
    except services.AccountError as e:
        messages.error(request, f"Login o'zgarmadi: {e.message}")
    else:
        messages.success(request, f"{student.full_name} uchun yangi login: {student.username}. Uni o'quvchiga ayting")
    return redirect("student_detail", pk=pk)


@login_required
@require_POST
def student_set_code(request, pk):
    """O'quvchining parolini o'qituvchi yangisiga almashtiradi: eskisini bilish shart emas."""
    student = get_object_or_404(Student, pk=pk)
    try:
        services.set_code(student, request.POST.get("code"), request.POST.get("code2"))
    except services.AccountError as e:
        messages.error(request, f"Parol o'zgarmadi: {e.message}")
    else:
        messages.success(request, f"{student.full_name} uchun yangi parol saqlandi. Uni o'quvchiga ayting: "
                                  "eski parol endi ishlamaydi")
    return redirect("student_detail", pk=pk)


@login_required
@require_POST
def student_decide(request, pk):
    """Tasdiqlash yoqilgan sinfdagi so'rovni qabul qilish yoki rad etish."""
    student = get_object_or_404(Student, pk=pk)
    if request.POST.get("action") == "approve":
        student.status = Student.Status.ACTIVE
        student.save(update_fields=["status"])
        messages.success(request, f"{student.full_name} tasdiqlandi")
    elif not student.is_active:
        student.delete()
        messages.success(request, "So'rov rad etildi")
    return redirect("student_list")


@login_required
@require_POST
def student_delete(request, pk):
    get_object_or_404(Student, pk=pk).delete()
    messages.success(request, "O'quvchi hisobi o'chirildi")
    return redirect("student_list")


@login_required
def student_attempt_detail(request, pk, kind, apk):
    """O'quvchining urinishi natijalari va xatolari: o'qituvchi doim ko'radi."""
    student = get_object_or_404(Student, pk=pk)
    data = analytics.attempt_detail(kind, apk, student, as_teacher=True)
    if data is None:
        raise Http404
    return JsonResponse(data)


@login_required
def class_analysis(request):
    """Sinfning kuchli va zaif mavzulari, har bir mavzu bo'yicha qiynalayotgan o'quvchilar."""
    classes = list(SchoolClass.objects.all())
    sel = request.GET.get("sinf", "")
    school_class = next((c for c in classes if str(c.pk) == sel), classes[0] if classes else None)
    source = analytics.normalize_source(request.GET.get("manba"))
    data = analytics.class_overview(school_class, source) if school_class else None
    return render(request, "teacher/class_analysis.html", {
        "classes": classes, "school_class": school_class, "bd": data, "source": source,
        "source_labels": analytics.SOURCE_LABELS,
        "extra_qs": f"&sinf={school_class.pk}" if school_class else "",
        "n_students": school_class.students.filter(status="active").count() if school_class else 0,
    })


# ---------------------------------------------------------------- sinf sozlamalari
@login_required
@require_POST
def class_settings(request, pk):
    """Sinf kodi va ro'yxatdan o'tishni tasdiqlash."""
    c = get_object_or_404(SchoolClass, pk=pk)
    action = request.POST.get("action")
    if action == "regenerate":
        c.code = generate_class_code()
        c.save(update_fields=["code"])
        messages.success(request, f"{c.name} uchun yangi sinf kodi yaratildi")
    elif action == "approval":
        c.requires_approval = request.POST.get("value") == "1"
        c.save(update_fields=["requires_approval"])
        messages.success(
            request, f"{c.name}: tasdiqlash {'yoqildi' if c.requires_approval else 'o`chirildi'}"
        )
    return redirect("classes")


@login_required
def class_practice(request, pk):
    """Sinf uchun mashq testini yoqish/o'chirish va mavzularni alohida ochib-yopish."""
    c = get_object_or_404(SchoolClass, pk=pk)
    setting = practice.get_setting(c)
    if request.method == "POST":
        setting.practice_enabled = request.POST.get("practice_enabled") == "1"
        setting.topics_restricted = request.POST.get("topics_restricted") == "1"
        setting.save(update_fields=["practice_enabled", "topics_restricted"])
        ids = [int(i) for i in request.POST.getlist("topics") if i.isdigit()]
        setting.open_topics.set(Topic.objects.filter(pk__in=ids))
        messages.success(request, "Mashq sozlamalari saqlandi")
        return redirect("class_practice", pk=pk)
    open_ids = set(setting.open_topics.values_list("pk", flat=True))
    subjects = []
    for s in Subject.objects.select_related("teacher").order_by("name"):
        topics = list(Topic.objects.filter(subject=s).annotate(n=Count("questions")).filter(n__gt=0).order_by("order", "name"))
        if topics:
            subjects.append({"subject": s, "topics": [{"t": t, "open": t.pk in open_ids} for t in topics]})
    return render(request, "teacher/class_practice.html", {"c": c, "setting": setting, "subjects": subjects})
