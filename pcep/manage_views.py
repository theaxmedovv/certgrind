"""O'qituvchi panelidagi PCEP bo'limi (/panel/pcep/...): umumiy ko'rinish va savollarni boshqarish.

Ruxsat: loyihadagi mavjud tizim — Django `User` (o'qituvchi/staff) sessiyasi, `@login_required`.
O'quvchilar alohida sessiya (students.auth) bilan kiradi va bu sahifalarga kira olmaydi.
"""
import json
import random
import re
import secrets
import tempfile
import time
from datetime import date
from pathlib import Path
from types import SimpleNamespace

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Case, Count, IntegerField, Q, When
from django.db.models.functions import Length
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.text import Truncator
from django.views.decorators.http import require_POST

from . import excel_import, excel_io, guide, modules, services
from . import question_service as qs
from .export import export_fields, filter_questions
from .models import PcepAttempt, PcepAttemptAnswer, PcepModule, PcepQuestion
from .preview import describe_data, describe_question
from .question_service import BANKS, TYPES
from .views import build_client_item

XLSX_TYPE = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
TOKEN_RE = re.compile(r"^[A-Za-z0-9_-]{16,64}$")
KEEP_SECONDS = 24 * 3600


def import_dir():
    """Yuklangan fayllar vaqtincha shu yerda (MEDIA'dan tashqarida: veb orqali berilmaydi)."""
    d = Path(getattr(settings, "PCEP_IMPORT_TMP", "") or Path(tempfile.gettempdir()) / "bilimdon_pcep_import")
    d.mkdir(parents=True, exist_ok=True)
    return d


def _cleanup(d):
    now = time.time()
    for f in d.glob("*.xlsx"):
        try:
            if now - f.stat().st_mtime > KEEP_SECONDS:
                f.unlink()
        except OSError:
            pass


def _token_file(user, token):
    if not TOKEN_RE.match(token or ""):
        raise Http404
    f = import_dir() / f"{user.pk}_{token}.xlsx"   # boshqa o'qituvchining fayliga kirib bo'lmaydi
    if not f.exists():
        raise Http404
    return f


def _xlsx_response(data, filename):
    r = HttpResponse(data, content_type=XLSX_TYPE)
    r["Content-Disposition"] = f'attachment; filename="{filename}"'
    return r


def _rows_for_template(results):
    rows = []
    for r in results:
        d = r.data
        rows.append({
            "number": r.number, "status": r.status, "type": d.get("type") or str(r.fields.get("type") or "").strip() or "?",
            "text": Truncator(str(d.get("text") or r.fields.get("text") or "")).chars(90),
            "errors": [str(e) for e in r.errors], "warnings": [str(w) for w in r.warnings],
            "action": d.get("action"), "num": d.get("num") if not r.errors else None, "num_auto": d.get("num_auto"),
            "preview": describe_data(d) if not r.errors and d.get("type") else None,
        })
    return rows


def target_options():
    """«Savollar qayerga qo'shilsin?» ro'yxati: har bir modul (savollari soni bilan), Practice va Final testlari."""
    opts = [{"value": str(r["m"].number), "label": f"{r['m'].number}-modul", "title": r["m"].title, "n": r["n"],
             "extra": r["m"].is_extra} for r in modules.module_rows()]
    banks = dict(PcepQuestion.objects.exclude(bank="module").values_list("bank").annotate(n=Count("id")))
    opts += [{"value": k, "label": label, "title": "To'liq namunaviy test", "n": banks.get(k, 0), "extra": False}
             for k, label in excel_import.BANK_TARGETS.items()]
    return opts


def _target(raw):
    """(target, xato) — parse_target, lekin xatoni ko'rsatish uchun qaytaradi."""
    try:
        return excel_import.parse_target(raw), None
    except ValueError as e:
        return None, str(e)


@login_required
def import_page(request):
    ctx = {"mode": "create", "max_rows": excel_io.MAX_ROWS, "max_mb": excel_io.MAX_FILE_BYTES // 1024 // 1024,
           "targets": target_options(), "target": request.GET.get("qayerga", "")}
    if request.method == "POST":
        action = request.POST.get("action")
        mode = "update" if request.POST.get("mode") == "update" else "create"
        raw = request.POST.get("qayerga", "")
        target, problem = _target(raw)
        ctx.update(mode=mode, target=raw if not problem else "")
        if problem:
            ctx["file_error"] = problem
        elif action in ("check", "confirm"):
            ctx["target_label"] = excel_import.target_label(target)
            (_check if action == "check" else _confirm)(request, ctx, mode, target)
    return render(request, "pcep/manage/import.html", ctx)


def _check(request, ctx, mode, target=None):
    up = request.FILES.get("file")
    if not up:
        ctx["file_error"] = "Fayl tanlanmadi"
        return
    if not up.name.lower().endswith(".xlsx"):
        ctx["file_error"] = "Faqat .xlsx fayl qabul qilinadi (Excel'da «Saqlash turi: Excel Workbook»)"
        return
    if up.size > excel_io.MAX_FILE_BYTES:
        ctx["file_error"] = f"Fayl hajmi {excel_io.MAX_FILE_BYTES // 1024 // 1024} MB dan oshmasligi kerak"
        return
    data = up.read()
    try:
        sheet = excel_io.read_questions(data)
    except excel_io.ExcelFileError as e:
        ctx["file_error"] = str(e)
        return
    d = import_dir()
    _cleanup(d)
    token = secrets.token_urlsafe(18)
    (d / f"{request.user.pk}_{token}.xlsx").write_bytes(data)
    results = excel_import.validate(sheet.rows, mode, target=target)
    ctx.update(token=token, filename=up.name, rows=_rows_for_template(results), summary=excel_import.summarize(results),
               file_warnings=sheet.warnings, skipped_samples=sheet.skipped_samples)


def _confirm(request, ctx, mode, target=None):
    token = request.POST.get("token", "")
    f = _token_file(request.user, token)
    try:
        sheet = excel_io.read_questions(f.read_bytes())
    except excel_io.ExcelFileError as e:
        ctx["file_error"] = str(e)
        return
    results = excel_import.validate(sheet.rows, mode, target=target)   # yozishdan oldin qayta tekshiriladi (baza o'zgargan bo'lishi mumkin)
    report = excel_import.apply(results, mode, only_valid=request.POST.get("only_valid") == "1")
    ctx.update(token=token, report=report, failed_rows=[{"number": r.number, "message": r.message,
                                                        "type": r.data.get("type") or "?"} for r in report.failed])


@login_required
def import_errors_download(request, token):
    f = _token_file(request.user, token)
    mode = "update" if request.GET.get("mode") == "update" else "create"
    target, problem = _target(request.GET.get("qayerga", ""))
    if problem:
        raise Http404
    sheet = excel_io.read_questions(f.read_bytes())
    failed = [r for r in excel_import.validate(sheet.rows, mode, target=target) if r.errors]
    return _xlsx_response(excel_io.workbook_bytes(excel_io.errors_workbook(failed)), "pcep_xatoli_qatorlar.xlsx")


@login_required
def template_download(request):
    wb = excel_io.template_workbook(modules=modules.module_numbers())
    return _xlsx_response(excel_io.workbook_bytes(wb), "pcep_savollar_shablon.xlsx")


@login_required
def export_download(request):
    bank = request.GET.get("bank") if request.GET.get("bank") in BANKS else None
    n = modules.to_number(request.GET.get("module"))
    module = n if n and modules.module_exists(n) else None
    qtype = request.GET.get("type") if request.GET.get("type") in TYPES else None
    wb = excel_io.questions_workbook(export_fields(filter_questions(bank, module, qtype)), modules=modules.module_numbers())
    return _xlsx_response(excel_io.workbook_bytes(wb), f"pcep_savollar_{date.today():%Y%m%d}.xlsx")


# ======================================================================= ro'yxat
PAGE_SIZE = 25
SORTS = {"num": "Tartib raqami bo'yicha", "new": "Yangilari avval", "type": "Tur bo'yicha", "used": "Ko'p ishlatilgani avval"}


def _bool_filter(request, name):
    v = request.GET.get(name)
    return True if v == "1" else (False if v == "0" else None)


@login_required
def question_list(request):
    g = request.GET
    qset = PcepQuestion.objects.select_related("module").prefetch_related("options").annotate(
        n_used=Count("pcepattemptanswer", filter=Q(pcepattemptanswer__attempt__student__isnull=False)))
    text = g.get("q", "").strip()
    if text:
        cond = Q(text__icontains=text) | Q(code__icontains=text) | Q(source_file__icontains=text)
        if text.lstrip("#").isdigit():
            cond |= Q(source_ref=text.lstrip("#")) | Q(pk=int(text.lstrip("#")))
        qset = qset.filter(cond)
    if g.get("bank") in BANKS:
        qset = qset.filter(bank=g["bank"])
    if modules.to_number(g.get("module")):
        qset = qset.filter(module__number=modules.to_number(g["module"]))
    if g.get("type") in TYPES:
        qset = qset.filter(question_type=g["type"])
    if g.get("section") in services.SECTION_NAMES:
        qset = qset.filter(section=g["section"])
    for name, field in (("review", "needs_review"), ("verified", "verified")):
        v = _bool_filter(request, name)
        if v is not None:
            qset = qset.filter(**{field: v})
    sort = g.get("sort") if g.get("sort") in SORTS else "num"
    rank = Case(When(bank="module", then=0), When(bank="practice", then=1), default=2, output_field=IntegerField())
    qset = qset.annotate(bank_rank=rank)
    qset = {"num": qset.order_by("bank_rank", "module__number", Length("source_ref"), "source_ref", "id"),
            "new": qset.order_by("-id"), "type": qset.order_by("question_type", "bank_rank", "module__number", "id"),
            "used": qset.order_by("-n_used", "id")}[sort]
    page = Paginator(qset, PAGE_SIZE).get_page(g.get("page"))
    rows = [{"q": q, "preview": describe_question(q), "has_uz": bool(q.explanation_uz)} for q in page.object_list]
    keep = g.copy()
    keep.pop("page", None)
    ctx = {"page": page, "rows": rows, "total": page.paginator.count, "sorts": SORTS, "sort": sort, "banks": PcepQuestion.BANKS,
           "types": PcepQuestion.TYPES, "sections": list(services.SECTION_NAMES.items()), "modules": modules.all_modules(),
           "f": g, "keep_qs": keep.urlencode(),
           "export_qs": "&".join(f"{k}={g[k]}" for k in ("bank", "module", "type") if g.get(k))}
    return render(request, "pcep/manage/list.html", ctx)


# ======================================================================= forma
TYPE_CARDS = {
    "single": {"icon": "🔘", "title": "Bitta javobli test", "what": "Variantlardan bittasi to'g'ri.",
               "sees": "Savol matni (va kod), variantlar ro'yxati. Bittasini tanlaydi."},
    "multiple": {"icon": "☑️", "title": "Bir nechta javobli test", "what": "2 yoki undan ko'p to'g'ri javob («Select two answers»).",
                 "sees": "Variantlar va «N ta javobni tanlang» yozuvi. Qaysilari to'g'riligi ko'rsatilmaydi."},
    "match": {"icon": "🔗", "title": "Moslashtirish", "what": "Har bir katakchaga bitta blok (masalan literal → ma'lumot turi).",
              "sees": "Chapda bloklar, o'ngda katakchalar. Blokni katakchaga sudraydi."},
    "order": {"icon": "↕️", "title": "Tartiblash", "what": "Elementlarni to'g'ri tartibga qo'yish (masalan amallar ustuvorligi).",
              "sees": "Elementlar aralashtirilgan holda; sudrab yoki ↑↓ tugmalari bilan tartiblaydi."},
    "categorize": {"icon": "🗂️", "title": "Guruhlash", "what": "Elementlarni toifalarga ajratish (masalan to'g'ri / noto'g'ri nom).",
                   "sees": "Elementlar banki va toifa qutilari. Ba'zi elementlar oldindan joylangan bo'lishi mumkin."},
    "code_gap": {"icon": "🧩", "title": "Kodga joylash", "what": "Kod bo'laklarini bo'sh joylarga qo'yib, kodni to'ldirish.",
                 "sees": "Kod ichida bo'sh kataklar va kod bo'laklari banki (ba'zilari ortiqcha bo'lishi mumkin)."},
}
HELP = {
    "match": {"blocks": "Sudraladigan bloklar, har biri yangi qatorda (Enter). Ortiqcha (chalg'ituvchi) bloklar ham bo'lishi mumkin.",
              "targets": "Katakchalar (masalan literallar), har biri yangi qatorda.",
              "answer": "Har bir katakcha uchun (yuqoridan pastga) bitta qator: blokning RAQAMI (1 dan) yoki aynan matni."},
    "order": {"blocks": "Elementlar TO'G'RI tartibda, yuqoridan pastga, har biri yangi qatorda. O'quvchiga aralashtirib ko'rsatiladi."},
    "categorize": {"blocks": "Guruhlanadigan elementlar, har biri yangi qatorda.",
                   "targets": "Toifalar nomi, har biri yangi qatorda (kamida 2 ta).",
                   "answer": "Har bir element uchun (yuqoridan pastga) bitta qator: toifaning RAQAMI (1 dan) yoki aynan nomi.",
                   "prefilled": "Oldindan joylangan elementlar: har qatorda element_raqami=toifa_raqami (masalan 6=1)."},
    "code_gap": {"blocks": "Kod bo'laklari, har biri yangi qatorda (ishlatilmaydiganlari ham shu yerda).",
                 "template": "Kod. Bo'sh joylarni {{1}}, {{2}}, ... deb belgilang (1 dan ketma-ket). Ko'p qatorli va chekinishli bo'lishi mumkin.",
                 "answer": "Har bir katak ({{1}}, {{2}}, ...) uchun bitta qator: blokning RAQAMI yoki aynan matni.",
                 "solution": "Ixtiyoriy. Bo'sh qolsa shablon va javoblardan avtomatik yig'iladi.",
                 "expected": "Ixtiyoriy. Kod ishga tushganda ekranga chiqadigan natija. To'g'ri chiqsa, savol «tekshirilgan» bo'ladi."},
}


def _group(issues):
    out = {}
    for i in issues:
        out.setdefault(i.field, []).append(i.message)
    return out


def _form_fields_from_post(post, qtype):
    f = {k: post.get(k, "") for k, _ in qs.COLUMNS if k in post and k not in ("mark", "type")}
    f["type"] = qtype
    for k in ("needs_review", "verified"):
        f[k] = "ha" if post.get(k) else ""
    return f


def _initial_fields(request, qtype):
    """Yangi savol uchun boshlang'ich qiymatlar. ?copy=<id>: to'liq nusxa; ?keep=<id>: faqat bank/modul/bo'lim;
    ?qayerga=<modul raqami | practice | final>: «Yangi savol» sahifasida tanlangan joy."""
    base = {"bank": "module", "module": 1, "section": "", "num": "", "text": "", "code": ""}
    target, _problem = _target(request.GET.get("qayerga", ""))
    if target in excel_import.BANK_TARGETS:
        base.update(bank=target, module="")
    elif target is not None:
        base.update(bank="module", module=target)
    for param in ("copy", "keep"):
        pk = request.GET.get(param, "")
        src = pk.isdigit() and PcepQuestion.objects.select_related("module").filter(pk=int(pk), question_type=qtype).first()
        if not src:
            continue
        if param == "keep":
            return {**base, "bank": src.bank, "module": src.module.number if src.module_id else "", "section": src.section}
        f = qs.decompile_question(src)
        f.pop("_warning", None)
        f.update(num="", verified="", mark="")
        return f
    return base


def _check_for_form(fields, existing):
    """compile_question + forma qoidasi: takror — xato (havola bilan). Kod bu yerda ishga tushadi (faqat «Saqlash»da)."""
    data, errs, warns = qs.compile_question(fields, mode="update" if existing else "create",
                                            editing=existing.pk if existing else None, run_code=True)
    errs, dup = list(errs), None
    if not errs and data.get("action") == "duplicate":
        dup = data["existing_id"]
        errs.append(qs.Issue("", f"Bunday savol allaqachon bor: #{dup}. Takror qo'shib bo'lmaydi."))
        warns = [w for w in warns if not w.message.startswith("Takror")]
    return data, errs, warns, dup


def _student_uses(q):
    """Savol o'quvchilarning nechta javobida ishlatilgan. O'qituvchi (va mehmon)ning sinov urinishlari sanalmaydi."""
    return PcepAttemptAnswer.objects.filter(question=q, attempt__student__isnull=False).count()


def _question_form(request, qtype, existing=None):
    used = _student_uses(existing) if existing else 0
    errors, warnings, dup = {}, {}, None
    if request.method == "POST":
        fields = _form_fields_from_post(request.POST, qtype)
        if existing and not str(fields.get("num", "")).strip():
            fields["num"] = existing.source_ref
        data, errs, warns, dup = _check_for_form(fields, existing)
        errors, warnings = _group(errs), _group(warns)
        if not errs:
            try:
                action, q = qs.create_or_update(data, "update" if existing else "create", editing=existing.pk if existing else None)
            except qs.QuestionError as e:
                errors = {"": [str(e)]}
            else:
                note = {"create": "Savol qo'shildi", "update": "Savol yangilandi", "unchanged": "O'zgarish yo'q: savol avvalgidek"}.get(action, "Saqlandi")
                messages.success(request, f"{note}: #{q.pk} ({q.bank}, № {q.source_ref})")
                for w in warns:
                    messages.warning(request, f"⚠ {w}")
                if request.POST.get("then") == "again" and not existing:
                    return redirect(f"{reverse('pcep:manage_new', args=[qtype])}?keep={q.pk}")
                return redirect("pcep:manage")
    elif existing:
        fields = qs.decompile_question(existing)
        if fields.pop("_warning", None):
            messages.warning(request, "Bu savolda 6 tadan ko'p variant bor: forma faqat A–F ni ko'rsatadi, saqlasangiz ortiqchalari o'chadi")
    else:
        fields = _initial_fields(request, qtype)
    mods = modules.all_modules()
    initial = {"fields": {k: ("" if v is None else v) for k, v in fields.items() if k != "_warning"}, "errors": errors, "warnings": warnings,
               "type": qtype, "editing": existing.pk if existing else None,
               "dup": {"id": dup, "url": reverse("pcep:manage_edit", args=[dup])} if dup else None,
               "preview_url": reverse("pcep:manage_preview"), "check_url": reverse("pcep:manage_preview_check"),
               "extra_modules": [str(m.number) for m in mods if m.is_extra]}
    ctx = {"t": qtype, "card": TYPE_CARDS[qtype], "existing": existing, "used": used, "initial": initial, "modules": mods,
           "help": HELP.get(qtype, {}), "sections": list(services.SECTION_NAMES.items()), "is_choice": qtype in ("single", "multiple"),
           "letters": qs.LETTERS}
    return render(request, "pcep/manage/form.html", ctx)


@login_required
def question_new_choose(request):
    """Yangi savol: avval QAYERGA (qaysi modul yoki test), keyin TUR so'raladi."""
    cards = [dict(TYPE_CARDS[t], type=t) for t in TYPES]
    target, _problem = _target(request.GET.get("qayerga", ""))
    return render(request, "pcep/manage/choose_type.html", {
        "cards": cards, "targets": target_options(), "target": "" if target is None else str(target)})


# ======================================================================= modullar
NEXT_PAGES = {"import": "pcep:manage_import", "yangi": "pcep:manage_new_choose"}   # modul qo'shilgach qaytiladigan sahifa


def _back(nxt, number=None):
    name = NEXT_PAGES.get(nxt)
    if not name:
        return reverse("pcep:manage_modules")
    return reverse(name) + (f"?qayerga={number}" if number else "")


@login_required
def modules_page(request):
    """Modullar ro'yxati va yangi (qo'shimcha) modul qo'shish. ?next=import|yangi — qo'shilgach o'sha sahifaga qaytadi."""
    if request.method == "POST":
        nxt = request.POST.get("next", "")
        try:
            m = modules.create_extra(request.POST.get("title"))
        except modules.ModuleError as e:
            messages.error(request, str(e))
            return redirect(_back(nxt))
        messages.success(request, f"Yangi modul qo'shildi: {m.number}-modul · {m.title}")
        return redirect(_back(nxt, m.number))
    return render(request, "pcep/manage/modules.html", {"rows": modules.module_rows(), "title_max": modules.TITLE_MAX})


@login_required
@require_POST
def module_rename(request, pk):
    m = get_object_or_404(PcepModule, pk=pk)
    try:
        modules.rename_extra(m, request.POST.get("title"))
    except modules.ModuleError as e:
        messages.error(request, str(e))
    else:
        messages.success(request, f"Nomi o'zgartirildi: {m.number}-modul · {m.title}")
    return redirect("pcep:manage_modules")


@login_required
@require_POST
def module_delete(request, pk):
    m = get_object_or_404(PcepModule, pk=pk)
    label = f"{m.number}-modul · {m.title}"
    try:
        modules.delete_extra(m)
    except modules.ModuleError as e:
        messages.error(request, str(e))
    else:
        messages.success(request, f"Modul o'chirildi: {label}")
    return redirect("pcep:manage_modules")


@login_required
def question_new(request, qtype):
    if qtype not in TYPES:
        raise Http404
    return _question_form(request, qtype)


@login_required
def question_edit(request, pk):
    q = get_object_or_404(PcepQuestion.objects.select_related("module"), pk=pk)
    return _question_form(request, q.question_type, q)


@login_required
def question_copy(request, pk):
    q = get_object_or_404(PcepQuestion, pk=pk)
    return redirect(f"{reverse('pcep:manage_new', args=[q.question_type])}?copy={q.pk}")


@login_required
def question_delete(request, pk):
    q = get_object_or_404(PcepQuestion.objects.select_related("module"), pk=pk)
    used = _student_uses(q)
    if request.method == "POST":
        if used:  # PcepAttemptAnswer CASCADE: o'chirsak o'quvchilar urinishlari/natijalari buziladi, shuning uchun bloklanadi
            messages.error(request, f"Savol #{q.pk} {used} ta urinishda ishlatilgan, shuning uchun o'chirilmaydi "
                                    "(o'quvchilar natijalari buzilmasligi uchun). Uni tahrirlashingiz mumkin.")
            return redirect("pcep:manage_delete", pk=q.pk)
        label = f"#{q.pk} ({q.bank}, № {q.source_ref})"
        with transaction.atomic():
            # o'qituvchi/mehmon sinov urinishlari hisobga olinmaydi: savol bilan birga o'chadi (yarim urinish qolmasin)
            PcepAttempt.objects.filter(student__isnull=True, answers__question=q).delete()
            q.delete()
        messages.success(request, f"Savol o'chirildi: {label}")
        return redirect("pcep:manage")
    return render(request, "pcep/manage/delete.html", {"q": q, "used": used, "preview": describe_question(q)})


# ======================================================================= jonli preview va tekshiruv (faqat o'qituvchi)
def _json_body(request):
    try:
        body = json.loads(request.body or b"{}")
        if not isinstance(body, dict) or not isinstance(body.get("fields", {}), dict):
            raise ValueError
        return body
    except ValueError:
        return None


def _prepare(body):
    """fields -> (data, errors, warnings, saqlanmagan savol, variantlar, takror). Kod ISHGA TUSHIRILMAYDI (run_code=False)."""
    fields = {k: v for k, v in body.get("fields", {}).items() if k in qs.HEADERS and k != "mark" and isinstance(v, (str, int, float, bool, type(None)))}
    for k in ("needs_review", "verified"):
        fields[k] = "ha" if fields.get(k) else ""
    editing = body.get("editing")
    editing = int(editing) if str(editing or "").isdigit() and PcepQuestion.objects.filter(pk=int(editing)).exists() else None
    if editing and not str(fields.get("num") or "").strip():
        fields["num"] = PcepQuestion.objects.get(pk=editing).source_ref
    data, errs, warns = qs.compile_question(fields, mode="update" if editing else "create", editing=editing, run_code=False)
    errs, dup = list(errs), None
    if not errs and data.get("action") == "duplicate":
        dup = data["existing_id"]
        errs.append(qs.Issue("", f"Bunday savol allaqachon bor: #{dup}. Takror qo'shib bo'lmaydi."))
        warns = [w for w in warns if not w.message.startswith("Takror")]
    q, options = None, {}
    if data.get("type") and (data.get("options") or data.get("interaction")):
        q = qs.data_to_question(data)
        options = {i + 1: SimpleNamespace(text=o["text"], is_correct=o["correct"]) for i, o in enumerate(data.get("options", []))}
    return data, errs, warns, q, options, dup


@login_required
@require_POST
def preview(request):
    body = _json_body(request)
    if body is None:
        return JsonResponse({"ok": False}, status=400)
    data, errs, warns, q, options, dup = _prepare(body)
    item = None
    if q is not None:
        order = services.shuffle_ids(q) if q.question_type in PcepQuestion.INTERACTIVE else random.sample(list(options), len(options))
        item = build_client_item(q, options, order)      # o'quvchi sahifasidagi bilan bir xil: to'g'ri javoblarsiz
        item["id"], item["module"] = 0, data.get("module")
    return JsonResponse({"ok": True, "valid": not errs, "errors": _group(errs), "warnings": _group(warns), "item": item,
                         "num": data.get("num"), "num_auto": bool(data.get("num_auto")), "action": data.get("action"),
                         "dup": {"id": dup, "url": reverse("pcep:manage_edit", args=[dup])} if dup else None})


@login_required
@require_POST
def preview_check(request):
    """«Sinab ko'rish»: o'qituvchi yechgan javob HAQIQIY baholash funksiyalari bilan tekshiriladi.
    To'g'ri javob faqat shu (o'qituvchi) endpoint'da qaytadi, o'quvchi sahifalariga hech qachon."""
    body = _json_body(request)
    if body is None:
        return JsonResponse({"ok": False}, status=400)
    data, errs, warns, q, options, dup = _prepare(body)
    if errs or q is None:
        return JsonResponse({"ok": False, "errors": _group(errs)})
    partial = None
    if q.question_type in PcepQuestion.INTERACTIVE:
        resp = services.sanitize_response(q, body.get("response") or {})
        answered = resp is not None and services.is_answered(q, resp)
        correct = answered and services.interactive_correct(q, resp)
        if answered and not correct:
            rep = services.slot_report(q, resp)
            partial = {"ok": rep["ok"], "total": rep["total"]}
    else:
        try:
            chosen = [int(x) for x in body.get("selected") or [] if int(x) in options]
        except (TypeError, ValueError):
            return JsonResponse({"ok": False}, status=400)
        answered = bool(chosen)
        correct = services.choice_is_correct({i for i, o in options.items() if o.is_correct}, chosen)
    key_html = render_to_string("pcep/manage/_preview.html", {"p": describe_data(data)}, request)
    return JsonResponse({"ok": True, "answered": bool(answered), "correct": bool(correct), "partial": partial, "key_html": key_html})


def _readiness(pcts):
    """Oxirgi (ko'pi bilan 3 ta) aralash/imtihon testining o'rtachasi — services.readiness bilan bir xil qoida."""
    return round(sum(pcts) / len(pcts)) if pcts else None


@login_required
def overview(request):
    """PCEP bo'limining bosh sahifasi: savollar banki holati va o'quvchilarning natijalari (sinf bo'yicha)."""
    from questions.models import SchoolClass
    from students.models import Student

    classes = list(SchoolClass.objects.order_by("name"))
    sel = request.GET.get("sinf", "")
    attempts = PcepAttempt.objects.filter(student__isnull=False, finished_at__isnull=False)
    if sel.isdigit():
        attempts = attempts.filter(student__school_class_id=int(sel))

    # --- o'quvchilar kesimi (yangi -> eski tartibda bir marta o'qiladi)
    per = {}
    for sid, mode, pct, at in attempts.order_by("-finished_at").values_list("student_id", "mode", "percent", "finished_at"):
        s = per.setdefault(sid, {"n": 0, "last": round(pct), "last_at": at, "best": 0, "mixed": [], "passed": 0})
        s["n"] += 1
        s["best"] = max(s["best"], round(pct))
        s["passed"] += services.passed(pct)
        if mode in ("mixed", "exam") and len(s["mixed"]) < 3:
            s["mixed"].append(pct)
    people = Student.objects.filter(pk__in=per).select_related("school_class").in_bulk()
    table = [{"s": people[sid], **s, "ready": _readiness(s["mixed"])} for sid, s in per.items() if sid in people]

    pcts = [r["last"] for r in table]
    n_att = sum(r["n"] for r in table)
    tiles = {
        "questions": PcepQuestion.objects.count(),
        "review": PcepQuestion.objects.filter(needs_review=True).count(),
        "students": len(table),
        "attempts": n_att,
        "avg": round(sum(pcts) / len(pcts)) if pcts else 0,
        "pass_rate": round(100 * sum(r["passed"] for r in table) / n_att) if n_att else 0,
        "ready": sum(1 for r in table if r["ready"] is not None and r["ready"] > services.PASS_PERCENT),
    }

    # --- modullar: savollar soni va o'quvchilarning to'g'ri javob foizi
    agg = {row["question__module__number"]: row for row in PcepAttemptAnswer.objects.filter(attempt__in=attempts)
           .values("question__module__number").annotate(n=Count("id"), ok=Count("id", filter=Q(is_correct=True)))}
    qn = dict(PcepQuestion.objects.filter(bank="module").values_list("module__number").annotate(n=Count("id")))
    modules = []
    for m in PcepModule.objects.order_by("number"):
        a = agg.get(m.number) or {"n": 0, "ok": 0}
        modules.append({"m": m, "questions": qn.get(m.number, 0), "answered": a["n"],
                        "pct": round(100 * a["ok"] / a["n"]) if a["n"] else None})

    banks = dict(PcepQuestion.objects.values_list("bank").annotate(n=Count("id")))
    kinds = dict(PcepQuestion.objects.values_list("question_type").annotate(n=Count("id")))
    return render(request, "pcep/manage/overview.html", {
        "classes": classes, "sel_class": sel, "tiles": tiles, "modules": modules,
        "table": table[:50], "table_more": max(0, len(table) - 50),
        "sections": services.section_stats(attempts, limit=5),
        "recent": attempts.select_related("student", "student__school_class", "module").order_by("-finished_at")[:8],
        "banks": [(label, banks.get(key, 0)) for key, label in PcepQuestion.BANKS],
        "kinds": [(label, kinds.get(key, 0)) for key, label in PcepQuestion.TYPES if kinds.get(key)],
        "pass_percent": services.PASS_PERCENT,
    })


# Eski /pcep/manage/... manzillari (xatcho'plar, eski yo'riqnomalar) -> yangi /panel/pcep/savollar/...
_LEGACY = (
    (re.compile(r"(?P<pk>\d+)/edit/"), "manage_edit"),
    (re.compile(r"(?P<pk>\d+)/copy/"), "manage_copy"),
    (re.compile(r"(?P<pk>\d+)/delete/"), "manage_delete"),
    (re.compile(r"new/(?P<qtype>[a-z_]+)/"), "manage_new"),
    (re.compile(r"new/"), "manage_new_choose"),
    (re.compile(r"help/"), "manage_help"),
    (re.compile(r"import/"), "manage_import"),
    (re.compile(r"template/"), "manage_template"),
    (re.compile(r"export/"), "manage_export"),
)


def legacy_redirect(request, rest):
    url = reverse("pcep:manage")
    for rx, name in _LEGACY:
        m = rx.fullmatch(rest)
        if m:
            url = reverse(f"pcep:{name}", kwargs=m.groupdict())
            break
    qs_ = request.META.get("QUERY_STRING", "")
    return redirect(f"{url}?{qs_}" if qs_ else url)


@login_required
def help_page(request):
    return render(request, "pcep/manage/help.html", {
        "g": guide, "columns": [(qs.HEADERS[k], when, note) for k, (when, note) in guide.COLUMN_INFO.items()],
        "limits": guide.limits(excel_io.MAX_ROWS, excel_io.MAX_FILE_BYTES // 1024 // 1024),
    })
