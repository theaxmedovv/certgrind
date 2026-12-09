"""5-bosqich: shablon (Ko'rsatma + NAMUNA qatorlari), yordam sahifasi, docs/pcep/SAVOL_QOSHISH.md."""
import io
import re
from pathlib import Path

import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.urls import resolve
from django.utils import timezone
from openpyxl import load_workbook

from pcep import excel_import, excel_io, guide, services
from pcep import question_service as qs
from pcep.models import PcepAttempt, PcepAttemptAnswer, PcepQuestion
from pcep.template_samples import SAMPLES

pytestmark = pytest.mark.django_db
DOCS = Path(__file__).resolve().parents[1] / "docs" / "pcep"


def template_bytes():
    return excel_io.workbook_bytes(excel_io.template_workbook())


def sheet_text(ws):
    return "\n".join(str(c) for row in ws.iter_rows(values_only=True) for c in row if c is not None)


@pytest.fixture
def teacher(client):
    u = get_user_model().objects.create_user("ustoz", password="x")
    client.force_login(u)
    return u


# ================= tuzilma =================
def test_template_has_four_sheets_instruction_first_and_samples():
    wb = load_workbook(io.BytesIO(template_bytes()))
    assert wb.sheetnames == ["Ko'rsatma", "Savollar", "Qiymatlar", "Bo'limlar"] and wb.active.title == "Ko'rsatma"
    ws = wb["Savollar"]
    assert ws.max_row == len(SAMPLES) + 1 and {ws.cell(r, 1).value for r in range(2, ws.max_row + 1)} == {"NAMUNA"}
    assert {ws.cell(r, 6).value for r in range(2, ws.max_row + 1)} == set(qs.TYPES)          # 6 tur ham bor
    assert ws.data_validations.dataValidation and ws.freeze_panes == "A2"
    assert wb["Bo'limlar"].max_row == len(services.SECTION_NAMES) + 1


def test_only_one_sheet_is_selected_when_opening():
    wb = load_workbook(io.BytesIO(template_bytes()))
    assert [ws.sheet_view.tabSelected for ws in wb.worksheets] == [True, False, False, False]


def test_every_column_is_documented_and_headers_have_help_comments():
    assert set(guide.COLUMN_INFO) == {k for k, _ in qs.COLUMNS}
    ws = load_workbook(io.BytesIO(template_bytes()))["Savollar"]
    for j, (k, h) in enumerate(qs.COLUMNS, start=1):
        assert ws.cell(1, j).value == h and ws.cell(1, j).comment and guide.COLUMN_INFO[k][1] in ws.cell(1, j).comment.text
    required = {ws.cell(1, j).value for j in range(1, len(qs.COLUMNS) + 1) if ws.cell(1, j).fill.fgColor.rgb.endswith("D64545")}
    assert required == {"Bo'lim", "Tur", "Savol matni"} == {qs.HEADERS[k] for k in excel_io.REQUIRED_KEYS}   # majburiylar kod bilan mos


def test_instruction_sheet_covers_exam_types_columns_rules_and_errors():
    text = sheet_text(load_workbook(io.BytesIO(template_bytes()))["Ko'rsatma"])
    assert f"{services.EXAM_TOTAL} ta savol" in text and f"{services.EXAM_SECONDS // 60} daqiqa" in text and f"{services.PASS_PERCENT}%" in text
    for n, _title, w, k in guide.EXAM["split"]:
        assert f"{w}%" in text and f"{k} ta" in text
    assert [k for _n, _t, _w, k in guide.EXAM["split"]] == [5, 9, 8, 8]                         # imtihon nisbati kod bilan mos
    for t in qs.TYPES:
        assert f"{t} — " in text
    for h in qs.HEADERS.values():
        assert h in text, h
    for part in ("'=", "Alt+Enter", "{{1}}", "6=1", "Mavjudlarini ham yangila", "1.1"):
        assert part in text, part
    for msg, _ in guide.COMMON_ERRORS:
        assert msg in text


# ================= namunalar haqiqatan ishlaydi =================
def test_samples_are_skipped_by_default_and_read_with_include_samples():
    data = template_bytes()
    s = excel_io.read_questions(data)
    assert s.rows == [] and s.skipped_samples == len(SAMPLES) and not s.warnings
    s = excel_io.read_questions(data, include_samples=True)
    assert len(s.rows) == len(SAMPLES) and not s.warnings


def test_every_sample_validates_without_errors_or_warnings_and_loads():
    sheet = excel_io.read_questions(template_bytes(), include_samples=True)
    results = excel_import.validate(sheet.rows, "create")
    for r in results:
        assert r.status == "ready" and not r.errors and not r.warnings, (r.number, [str(e) for e in r.errors + r.warnings])
    report = excel_import.apply(results, "create", only_valid=False)
    assert report.created == len(SAMPLES) and not report.failed
    assert set(PcepQuestion.objects.values_list("question_type", flat=True)) == set(qs.TYPES)
    assert PcepQuestion.objects.get(question_type="code_gap").verified is True          # «Kutiladigan natija» sandbox'da tasdiqlandi
    assert all(q.explanation_uz.get("javob") for q in PcepQuestion.objects.all())


def test_import_command_skips_samples_in_the_template_itself(tmp_path):
    f = tmp_path / "t.xlsx"
    f.write_bytes(template_bytes())
    call_command("import_pcep_excel", str(f))
    assert PcepQuestion.objects.count() == 0
    call_command("import_pcep_excel", str(f), "--include-samples")
    assert PcepQuestion.objects.count() == len(SAMPLES)


def correct_response(q):
    ix = q.interaction
    if q.question_type == "order":
        return {"order": ix["answer"]}
    return {"slots": {k: v for k, v in ix["answer"].items() if k not in ix.get("prefilled", {})}}


def test_samples_are_graded_correctly_and_shown_in_review(client, teacher):
    """Haqiqiy baholash: to'g'ri javob to'g'ri, noto'g'ri javob xato; sharhda o'zbekcha tushuntirish ko'rinadi."""
    sheet = excel_io.read_questions(template_bytes(), include_samples=True)
    excel_import.apply(excel_import.validate(sheet.rows, "create"), "create", only_valid=False)
    qs_ = list(PcepQuestion.objects.order_by("id"))
    att = PcepAttempt.objects.create(user=teacher, mode="practice", total=len(qs_))
    for i, q in enumerate(qs_):
        if q.question_type in qs.INTERACTIVE:
            kw = {"response": correct_response(q), "option_order": services.shuffle_ids(q)}
        else:
            kw = {"selected_option_ids": [o.id for o in q.options.filter(is_correct=True)], "option_order": list(q.options.values_list("id", flat=True))}
        PcepAttemptAnswer.objects.create(attempt=att, question=q, order=i, **kw)
    services.finish_attempt(att)
    att.refresh_from_db()
    assert att.correct == len(qs_) == len(SAMPLES) and att.percent == 100
    r = client.get(f"/pcep/attempt/{att.pk}/review/")
    assert r.status_code == 200
    import html as htmllib
    page = htmllib.unescape(r.content.decode())
    for sample in SAMPLES:
        assert sample["uz_nega"][:30] in page, sample["type"]            # o'zbekcha tushuntirish sharhda ko'rinadi
    # noto'g'ri javob (bitta o'rin almashgan) xato hisoblanadi
    wrong = PcepAttemptAnswer.objects.get(attempt=att, question__question_type="order")
    wrong.response = {"order": list(reversed(wrong.question.interaction["answer"]))}
    assert services.grade_answer(wrong) is False
    single = PcepAttemptAnswer.objects.get(attempt=att, question__text="A binary code consists of:")
    single.selected_option_ids = [o.id for o in single.question.options.filter(is_correct=False)][:1]
    assert services.grade_answer(single) is False


def test_samples_roundtrip_through_export_and_update_changes_nothing(tmp_path):
    sheet = excel_io.read_questions(template_bytes(), include_samples=True)
    excel_import.apply(excel_import.validate(sheet.rows, "create"), "create", only_valid=False)
    out = tmp_path / "e.xlsx"
    call_command("export_pcep_excel", str(out))
    again = excel_import.validate(excel_io.read_questions(out.read_bytes()).rows, "update")
    assert {r.status for r in again} == {"unchanged"} and len(again) == len(SAMPLES)


# ================= fayl, buyruq, sinxronlik =================
def test_export_command_template_flag_writes_the_template(tmp_path):
    out = tmp_path / "shablon.xlsx"
    call_command("export_pcep_excel", str(out), "--template")
    wb = load_workbook(out)
    assert wb.sheetnames[0] == "Ko'rsatma" and PcepQuestion.objects.count() == 0


def test_committed_template_file_is_up_to_date():
    """docs/pcep/pcep_savollar_shablon.xlsx kod bilan sinxron: eskirsa `python docs/pcep/build_template.py` ni ishga tushiring."""
    fresh = load_workbook(io.BytesIO(template_bytes()))
    old = load_workbook(DOCS / "pcep_savollar_shablon.xlsx")
    assert old.sheetnames == fresh.sheetnames
    for name in fresh.sheetnames:
        assert sheet_text(old[name]) == sheet_text(fresh[name]), name


def test_web_template_download_is_the_full_template(client, teacher):
    r = client.get("/panel/pcep/savollar/shablon/")
    wb = load_workbook(io.BytesIO(r.content))
    assert wb.sheetnames[0] == "Ko'rsatma" and wb["Savollar"].max_row == len(SAMPLES) + 1
    assert excel_io.read_questions(r.content).rows == []                                         # namunalar import qilinmaydi


# ================= yordam sahifasi va havolalar =================
def test_help_page_renders_the_same_guide(client, teacher):
    r = client.get("/panel/pcep/savollar/yordam/")
    assert r.status_code == 200
    html = r.content.decode().replace("&#x27;", "'").replace("&quot;", '"')
    assert f"<b>{services.EXAM_TOTAL}</b> ta savol" in html and f"{services.PASS_PERCENT}%" in html
    for t in qs.TYPES:
        assert f"<b>{t}</b>" in html
    for h in qs.HEADERS.values():
        assert h in html, h
    for step in guide.STEPS:
        assert step in html
    assert "/panel/pcep/savollar/shablon/" in html and "/panel/pcep/savollar/import/" in html


def test_help_link_is_on_every_management_page_and_requires_login(client, teacher):
    q = PcepQuestion.objects.create(bank="module", text="x", question_type="single", fingerprint="f1")
    for url in ("/panel/pcep/savollar/", "/panel/pcep/savollar/yangi/", "/panel/pcep/savollar/yangi/single/", "/panel/pcep/savollar/import/"):
        assert "/panel/pcep/savollar/yordam/" in client.get(url).content.decode(), url
    assert "/panel/pcep/savollar/shablon/" in client.get("/panel/pcep/savollar/yangi/single/").content.decode()
    assert q.pk
    client.logout()
    r = client.get("/panel/pcep/savollar/yordam/")
    assert r.status_code == 302 and "/accounts/login/" in r["Location"]


def test_student_cannot_open_help(client):
    from questions.models import SchoolClass
    from students.models import Student
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    assert client.get("/panel/pcep/savollar/yordam/").status_code == 302


# ================= SAVOL_QOSHISH.md: yo'l va buyruqlar mavjud =================
MD = (DOCS / "SAVOL_QOSHISH.md").read_text(encoding="utf-8")


def test_markdown_urls_exist():
    paths = set(re.findall(r"`(/panel/pcep/savollar/[a-z/]*)`", MD))
    assert {"/panel/pcep/savollar/", "/panel/pcep/savollar/yangi/", "/panel/pcep/savollar/import/", "/panel/pcep/savollar/shablon/"} <= paths
    for p in paths:
        assert resolve(p), p


def test_markdown_commands_exist_and_options_are_accepted(tmp_path):
    from django.core.management import get_commands
    cmds = set(re.findall(r"manage\.py (\w+)", MD))
    assert cmds == {"import_pcep_excel", "export_pcep_excel"} and cmds <= set(get_commands())
    f = tmp_path / "t.xlsx"
    f.write_bytes(template_bytes())
    for line in re.findall(r"python manage\.py import_pcep_excel fayl\.xlsx([^#\n]*)", MD):
        args = line.split()
        call_command("import_pcep_excel", str(f), *args, "--dry-run") if "--dry-run" not in args else call_command("import_pcep_excel", str(f), *args)
    assert PcepQuestion.objects.count() == 0


def test_markdown_mentions_all_six_types_and_the_real_limits():
    for t in qs.TYPES:
        assert f"`{t}`" in MD
    assert str(excel_io.MAX_ROWS) in MD and str(excel_import.MAX_CODE_RUNS) in MD and f"{excel_io.MAX_FILE_BYTES // 1024 // 1024} MB" in MD
    assert f"{len(SAMPLES)} ta NAMUNA" in MD
