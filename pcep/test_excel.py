"""3-bosqich: Excel o'qish/yozish, import/eksport buyruqlari va veb-sahifa."""
import io
import time
from pathlib import Path

import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from openpyxl import Workbook, load_workbook

from pcep import excel_import, excel_io
from pcep import question_service as qs
from pcep.models import PcepModule, PcepQuestion
from pcep.test_question_service import ALL, BASE, SINGLE

pytestmark = pytest.mark.django_db
DATA_DIR = Path(__file__).resolve().parent / "data"
HEADERS = qs.HEADERS


def make_xlsx(path, rows, headers=None, sheet="Savollar", extra=None):
    """rows: fields lug'atlari (ichki kalitlar). headers: ustun kalitlari ro'yxati (standart: hamma ishlatilganlar)."""
    keys = headers or [k for k, _ in qs.COLUMNS if any(k in r for r in rows)]
    wb = Workbook()
    ws = wb.active
    ws.title = sheet
    ws.append([HEADERS[k] for k in keys] + (extra or []))
    for i, r in enumerate(rows, start=2):
        for j, k in enumerate(keys, start=1):
            excel_io._put(ws.cell(i, j), r.get(k))      # "=" bilan boshlangan matn: Excel'da '= deb yozilgandek, formula emas
    wb.save(path)
    return path


def run(*a, **k):
    out = io.StringIO()
    call_command(*a, stdout=out, **k)
    return out.getvalue()


def rowset(*types, **over):
    return [{**ALL[t], "num": i + 1, **over} for i, t in enumerate(types)]


# ================= o'qish =================
def test_reader_maps_headers_numbers_and_skips_blank_and_sample_rows(tmp_path):
    rows = [{**SINGLE, "mark": "NAMUNA", "num": 1}, {}, {**SINGLE, "num": 2, "module": 1.0}, {k: None for k in SINGLE}]
    f = make_xlsx(tmp_path / "a.xlsx", rows, headers=["mark", "bank", "module", "num", "section", "type", "text", "option_a",
                                                         "option_b", "option_c", "correct"])
    sheet = excel_io.read_questions(f)
    assert [r.number for r in sheet.rows] == [4] and sheet.skipped_samples == 1      # Excel qator raqami (sarlavha = 1)
    assert sheet.rows[0].fields["type"] == "single"
    assert [r.number for r in excel_io.read_questions(f, include_samples=True).rows] == [2, 4]


def test_reader_unknown_and_duplicate_columns_warn_and_error_column_is_ignored(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", [SINGLE], headers=["type", "text", "section", "option_a", "option_b", "correct"],
                  extra=["Mening ustunim", "Xato xabari"])
    sheet = excel_io.read_questions(f)
    assert any("Mening ustunim" in w and "tanilmadi" in w for w in sheet.warnings)
    assert not any("Xato xabari" in w for w in sheet.warnings)


@pytest.mark.parametrize("builder,msg", [
    (lambda p: make_xlsx(p, [SINGLE], sheet="Boshqa"), "«Savollar» varag'i topilmadi"),
    (lambda p: make_xlsx(p, [SINGLE], headers=["type", "text", "option_a"]), "Majburiy ustun(lar) topilmadi: Bo'lim"),
])
def test_reader_file_errors(tmp_path, builder, msg):
    with pytest.raises(excel_io.ExcelFileError, match=msg.replace("(", r"\(").replace(")", r"\)")):
        excel_io.read_questions(builder(tmp_path / "a.xlsx"))


def test_reader_rejects_non_xlsx_and_garbage(tmp_path):
    f = tmp_path / "x.xlsx"
    f.write_bytes(b"bu excel emas")
    with pytest.raises(excel_io.ExcelFileError, match="xlsx fayl emas"):
        excel_io.read_questions(f)
    import zipfile
    z = tmp_path / "z.xlsx"
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr("a.txt", "x")
    with pytest.raises(excel_io.ExcelFileError, match="xlsx fayl emas"):
        excel_io.read_questions(z)


def test_reader_row_and_size_limits(tmp_path, monkeypatch):
    monkeypatch.setattr(excel_io, "MAX_ROWS", 3)
    f = make_xlsx(tmp_path / "a.xlsx", [{**SINGLE, "num": i, "text": f"S{i}"} for i in range(1, 6)])
    with pytest.raises(excel_io.ExcelFileError, match="3 tadan ortiq"):
        excel_io.read_questions(f)
    monkeypatch.setattr(excel_io, "MAX_FILE_BYTES", 100)
    with pytest.raises(excel_io.ExcelFileError, match="MB dan oshmasligi"):
        excel_io.read_questions(f)


def test_reader_rejects_zip_bomb(tmp_path, monkeypatch):
    f = make_xlsx(tmp_path / "a.xlsx", [SINGLE])
    monkeypatch.setattr(excel_io, "MAX_UNZIPPED_BYTES", 10)
    with pytest.raises(excel_io.ExcelFileError, match="juda katta"):
        excel_io.read_questions(f)


# ================= buyruq: import =================
def test_import_command_loads_all_six_types_and_numbers_work(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", "multiple", "match", "order", "categorize", "code_gap"))
    out = run("import_pcep_excel", str(f), "--no-run-code")
    assert "yangi 6" in out
    assert sorted(PcepQuestion.objects.values_list("question_type", flat=True)) == sorted(ALL)
    assert PcepModule.objects.filter(number=1).exists()


def test_import_command_dry_run_writes_nothing_even_modules_and_reports(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", "match"))
    out = run("import_pcep_excel", str(f), "--dry-run")
    assert "dry-run" in out and "tayyor: 2" in out
    assert PcepQuestion.objects.count() == 0 and PcepModule.objects.count() == 0


def test_import_command_errors_block_everything_by_default_with_row_numbers(tmp_path):
    rows = rowset("single", "match") + [{**ALL["single"], "num": 3, "correct": "Z"}]
    f = make_xlsx(tmp_path / "a.xlsx", rows)
    with pytest.raises(CommandError, match="1 ta qatorda xato bor, shuning uchun hech narsa yuklanmadi"):
        run("import_pcep_excel", str(f))
    assert PcepQuestion.objects.count() == 0
    with pytest.raises(CommandError, match="1 ta qatorda xato"):
        run("import_pcep_excel", str(f), "--dry-run")


def test_import_command_only_valid_loads_good_rows_and_lists_failed(tmp_path):
    rows = rowset("single", "match") + [{**ALL["single"], "num": 3, "correct": "Z", "text": "Xato qator"}]
    f = make_xlsx(tmp_path / "a.xlsx", rows)
    out = run("import_pcep_excel", str(f), "--only-valid")
    assert "yangi 2" in out and "xato 1" in out and "4-qator" in out and "variant harfi emas" in out
    assert PcepQuestion.objects.count() == 2


def test_import_command_reports_error_row_numbers_and_columns(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", [{**ALL["match"], "answer": "1\n2"}])
    with pytest.raises(CommandError):
        out = io.StringIO()
        call_command("import_pcep_excel", str(f), stdout=out)
    out = run("import_pcep_excel", str(f), "--only-valid")
    assert "2-qator" in out and "Javob: Javoblar soni (2) katakchalar soniga (4)" in out


def test_import_command_skips_samples_but_include_samples_loads_them(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", mark="NAMUNA"))
    out = run("import_pcep_excel", str(f))
    assert "1 ta NAMUNA" in out and PcepQuestion.objects.count() == 0
    run("import_pcep_excel", str(f), "--include-samples")
    assert PcepQuestion.objects.count() == 1


def test_import_command_duplicates_and_update_mode(tmp_path):
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", "match"))
    run("import_pcep_excel", str(f))
    out = run("import_pcep_excel", str(f))                          # ikkinchi marta: takror
    assert "takror 2" in out and PcepQuestion.objects.count() == 2
    rows = rowset("single", "match")
    rows[0]["option_a"] = "tuzatilgan"
    f2 = make_xlsx(tmp_path / "b.xlsx", rows)
    out = run("import_pcep_excel", str(f2), "--update")
    assert "yangilangan 1" in out and "o'zgarishsiz 1" in out
    assert PcepQuestion.objects.get(source_ref="1").options.order_by("order").first().text == "tuzatilgan"


def test_import_command_taken_number_is_row_error_not_silent(tmp_path):
    run("import_pcep_excel", str(make_xlsx(tmp_path / "a.xlsx", rowset("single"))))
    f = make_xlsx(tmp_path / "b.xlsx", [{**ALL["single"], "num": 1, "text": "Butunlay boshqa matn"}])
    with pytest.raises(CommandError):
        run("import_pcep_excel", str(f))
    out = run("import_pcep_excel", str(f), "--only-valid")
    assert "№ 1 band" in out and PcepQuestion.objects.count() == 1


def test_import_command_auto_numbers_when_blank(tmp_path):
    rows = [{k: v for k, v in r.items() if k != "num"} for r in rowset("single", "match")]
    run("import_pcep_excel", str(make_xlsx(tmp_path / "a.xlsx", rows)))
    assert sorted(PcepQuestion.objects.values_list("source_ref", flat=True)) == ["1", "2"]


def test_import_whole_batch_is_one_transaction(tmp_path, monkeypatch):
    real = qs.create_or_update
    calls = {"n": 0}

    def flaky(data, mode="create", editing=None):
        calls["n"] += 1
        if calls["n"] == 3:
            raise qs.QuestionError("sun'iy xato")
        return real(data, mode, editing)

    monkeypatch.setattr(excel_import, "create_or_update", flaky)
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", "match", "order", "categorize"))
    with pytest.raises(CommandError, match="Hech narsa yuklanmadi"):
        run("import_pcep_excel", str(f), "--no-run-code")
    assert PcepQuestion.objects.count() == 0 and PcepModule.objects.count() == 0     # yarim holat yo'q
    calls["n"] = 0
    out = run("import_pcep_excel", str(f), "--only-valid", "--no-run-code")           # only-valid: faqat shu qator tushib qoladi
    assert "yangi 3" in out and PcepQuestion.objects.count() == 3


def test_code_gap_expected_result_verified_through_excel(tmp_path):
    row = {**ALL["code_gap"], "blocks": "print(\n\"salom\"\n)", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3", "expected": "salom", "num": 1}
    run("import_pcep_excel", str(make_xlsx(tmp_path / "a.xlsx", [row])))
    assert PcepQuestion.objects.get().verified is True


def test_code_run_limit_per_import(tmp_path, monkeypatch):
    monkeypatch.setattr(excel_import, "MAX_CODE_RUNS", 1)
    rows = [{**ALL["code_gap"], "blocks": "print(\n\"a\"\n)", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3", "expected": "a", "num": i,
             "text": f"K{i}"} for i in (1, 2)]
    sheet = excel_io.read_questions(make_xlsx(tmp_path / "a.xlsx", rows))
    res = excel_import.validate(sheet.rows)
    assert res[0].data["verified"] is True and res[1].data["verified"] is False
    assert any("eng ko'pi bilan" in str(w) for w in res[1].warnings)


# ================= buyruq: eksport + aylanib o'tish =================
def test_export_command_filters_and_formula_safety(tmp_path):
    from pcep.test_question_service import make
    make({**SINGLE, "num": 1, "text": "=1+1 formula emas, matn", "option_a": "+x", "option_b": "@y"})
    make({**ALL["match"], "num": 2})
    make({**SINGLE, "bank": "final", "num": 1, "text": "Final savol"})
    out = tmp_path / "e.xlsx"
    assert "2 ta savol" in run("export_pcep_excel", str(out), "--bank", "module")
    assert "1 ta savol" in run("export_pcep_excel", str(out), "--bank", "module", "--type", "match")
    run("export_pcep_excel", str(out), "--bank", "module")
    ws = load_workbook(out)["Savollar"]
    cell = next(c for c in ws["G"] if c.value and str(c.value).startswith("=1+1"))
    assert cell.data_type == "s"                                            # Excel formula deb ishga tushirmaydi
    assert [s.title for s in load_workbook(out).worksheets] == ["Savollar", "Qiymatlar", "Bo'limlar"]
    sheet = excel_io.read_questions(out)
    assert sheet.rows[0].fields["text"].startswith("=1+1")                  # qayta o'qilganda aynan o'sha matn


def test_export_roundtrip_over_real_data_changes_nothing(tmp_path):
    call_command("import_pcep", str(DATA_DIR))
    snap = lambda: {q.id: (q.interaction, q.text, q.code, q.fingerprint, q.explanation_uz, q.explanation_en, q.verified,  # noqa: E731
                           q.needs_review, q.review_note, q.section, q.source_ref, q.source_file,
                           [(o.id, o.text, o.is_correct) for o in q.options.all()]) for q in PcepQuestion.objects.all()}
    before = snap()
    out = tmp_path / "all.xlsx"
    run("export_pcep_excel", str(out))
    res = run("import_pcep_excel", str(out), "--update", "--no-run-code")
    assert f"o'zgarishsiz {len(before)}" in res and "yangilangan 0" in res and "yangi 0" in res, res
    assert snap() == before and PcepQuestion.objects.count() == len(before)
    # "faqat yangilarini qo'sh" rejimida ham hammasi takror
    assert f"takror {len(before)}" in run("import_pcep_excel", str(out), "--no-run-code")


def test_export_import_into_empty_database_recreates_questions(tmp_path):
    call_command("import_pcep", str(DATA_DIR))
    n = PcepQuestion.objects.count()
    by_type = sorted(PcepQuestion.objects.values_list("question_type", flat=True))
    with_uz = PcepQuestion.objects.exclude(explanation_uz={}).count()
    assert 0 < with_uz < n
    out = tmp_path / "all.xlsx"
    run("export_pcep_excel", str(out))
    PcepQuestion.objects.all().delete()
    res = run("import_pcep_excel", str(out), "--no-run-code")
    assert f"yangi {n}" in res
    assert sorted(PcepQuestion.objects.values_list("question_type", flat=True)) == by_type
    assert PcepQuestion.objects.exclude(explanation_uz={}).count() == with_uz        # tushuntirishlar ham qaytdi


# ================= veb-sahifa =================
@pytest.fixture
def teacher(client, settings, tmp_path):
    settings.PCEP_IMPORT_TMP = str(tmp_path / "imports")
    u = get_user_model().objects.create_user("ustoz", password="x")
    client.force_login(u)
    return u


def upload(client, path, mode="create", name=None):
    from django.core.files.uploadedfile import SimpleUploadedFile
    f = SimpleUploadedFile(name or Path(path).name, Path(path).read_bytes())
    return client.post("/panel/pcep/savollar/import/", {"action": "check", "mode": mode, "file": f})


def test_pages_require_teacher_login_anonymous_and_student_redirected(client, settings, tmp_path):
    from questions.models import SchoolClass
    from students.models import Student
    settings.PCEP_IMPORT_TMP = str(tmp_path / "imports")
    urls = ["/panel/pcep/savollar/", "/panel/pcep/savollar/import/", "/panel/pcep/savollar/shablon/", "/panel/pcep/savollar/eksport/", "/panel/pcep/savollar/import/xatolar/abcdefghijklmnop/"]
    for u in urls:
        r = client.get(u)
        assert r.status_code == 302 and "/accounts/login/" in r["Location"], u
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    for u in urls:
        assert client.get(u).status_code == 302, u
    assert client.post("/panel/pcep/savollar/import/", {"action": "check"}).status_code == 302


def test_web_check_shows_table_and_does_not_write(client, teacher, tmp_path):
    rows = rowset("single", "multiple", "match", "order", "categorize", "code_gap") + [{**ALL["single"], "num": 7, "correct": "Z", "text": "Xato"}]
    rows[1]["correct"] = "A, B, C"                                   # ogohlantirish: Select two
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rows))
    html = r.content.decode()
    assert r.status_code == 200 and "Tekshiruv natijasi" in html
    assert "✓ tayyor" in html and "⚠ ogohlantirish" in html and "✗ xato" in html
    assert "Variant harfi emas" in html or "variant harfi emas" in html
    assert "Tasdiqlab yuklash (6 ta)" in html                        # 6 ta to'g'ri (biri ogohlantirish bilan), 1 ta xato
    assert PcepQuestion.objects.count() == 0 and PcepModule.objects.count() == 0
    assert "To'g'ri moslik" in html                                  # ✓ qator preview'i (javob kaliti)
    assert 'name="token"' in html


def test_web_confirm_imports_only_valid_or_nothing(client, teacher, tmp_path):
    rows = rowset("single", "match") + [{**ALL["single"], "num": 3, "correct": "Z", "text": "Xato qator"}]
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rows))
    token = r.context["token"]
    # hammasi yoki hech narsa (only_valid yuborilmadi)
    r2 = client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": token, "mode": "create"})
    assert "Hech narsa yuklanmadi" in r2.content.decode() and PcepQuestion.objects.count() == 0
    # faqat to'g'rilari
    r3 = client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": token, "mode": "create", "only_valid": "1"})
    html = r3.content.decode()
    assert PcepQuestion.objects.count() == 2 and "Yuklash tugadi" in html and '<td class="p-2 num">4</td>' in html
    assert r3.context["report"].created == 2


def test_web_confirm_revalidates_against_current_database(client, teacher, tmp_path):
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rowset("single")))
    from pcep.test_question_service import make
    make({**SINGLE, "num": 1, "text": "Oradan boshqa foydalanuvchi shu raqamni band qildi"})
    r2 = client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": r.context["token"], "mode": "create"})
    assert "Hech narsa yuklanmadi" in r2.content.decode() and "№ 1 band" in r2.content.decode()


def test_web_errors_download_is_fixable_excel_with_row_numbers(client, teacher, tmp_path):
    rows = rowset("single") + [{**ALL["single"], "num": 2, "correct": "Z", "text": "Xato qator"}]
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rows))
    d = client.get(f"/panel/pcep/savollar/import/xatolar/{r.context['token']}/")
    assert d.status_code == 200 and "spreadsheetml" in d["Content-Type"]
    ws = load_workbook(io.BytesIO(d.content))["Savollar"]
    assert ws.max_row == 2 and ws.cell(2, 7).value == "Xato qator"
    assert "[3-qator]" in ws.cell(2, len(qs.COLUMNS) + 1).value and "variant harfi emas" in ws.cell(2, len(qs.COLUMNS) + 1).value
    # tuzatib qayta yuklasa bo'ladi (Xato xabari ustuni e'tiborga olinmaydi)
    sheet = excel_io.read_questions(d.content)
    assert sheet.rows[0].fields["text"] == "Xato qator" and not any("Xato xabari" in w for w in sheet.warnings)


def test_web_token_is_private_to_the_uploader(client, teacher, tmp_path):
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rowset("single")))
    token = r.context["token"]
    other = get_user_model().objects.create_user("boshqa", password="x")
    client.force_login(other)
    assert client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": token, "mode": "create"}).status_code == 404
    assert client.get(f"/panel/pcep/savollar/import/xatolar/{token}/").status_code == 404
    client.force_login(teacher)
    assert client.get("/panel/pcep/savollar/import/xatolar/../../etc/passwd/").status_code == 404
    assert client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": "../x", "mode": "create"}).status_code == 404


@pytest.mark.parametrize("name,content,msg", [
    ("savollar.xls", b"x", "Faqat .xlsx"),
    ("savollar.xlsx", b"bu excel emas", "xlsx fayl emas"),
])
def test_web_rejects_bad_uploads_with_clear_message(client, teacher, tmp_path, name, content, msg):
    f = tmp_path / name
    f.write_bytes(content)
    r = upload(client, f)
    assert r.status_code == 200 and msg in r.content.decode() and PcepQuestion.objects.count() == 0


def test_web_missing_file_and_missing_sheet(client, teacher, tmp_path):
    assert "Fayl tanlanmadi" in client.post("/panel/pcep/savollar/import/", {"action": "check"}).content.decode()
    r = upload(client, make_xlsx(tmp_path / "a.xlsx", rowset("single"), sheet="Boshqa"))
    assert "«Savollar» varag" in r.content.decode()


def test_web_size_limit(client, teacher, tmp_path, monkeypatch):
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single"))
    monkeypatch.setattr(excel_io, "MAX_FILE_BYTES", 100)
    assert "MB dan oshmasligi" in upload(client, f).content.decode()


def test_web_update_mode_shows_update_action_and_applies(client, teacher, tmp_path):
    run("import_pcep_excel", str(make_xlsx(tmp_path / "a.xlsx", rowset("single"))))
    rows = rowset("single")
    rows[0]["option_a"] = "yangi matn"
    r = upload(client, make_xlsx(tmp_path / "b.xlsx", rows), mode="update")
    assert "yangilanadi" in r.content.decode()
    client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": r.context["token"], "mode": "update"})
    assert PcepQuestion.objects.get().options.order_by("order").first().text == "yangi matn"


def test_web_template_and_export_downloads(client, teacher):
    t = client.get("/panel/pcep/savollar/shablon/")
    assert t.status_code == 200 and "attachment" in t["Content-Disposition"]
    wb = load_workbook(io.BytesIO(t.content))
    assert wb["Savollar"].cell(1, 7).value == "Savol matni" and wb["Savollar"].data_validations.dataValidation
    from pcep.test_question_service import make
    make({**SINGLE, "num": 1})
    make({**ALL["match"], "num": 2})
    e = client.get("/panel/pcep/savollar/eksport/?type=match")
    ws = load_workbook(io.BytesIO(e.content))["Savollar"]
    assert ws.max_row == 2 and ws.cell(2, 6).value == "match"
    assert client.get("/panel/pcep/savollar/eksport/?type=zzz&module=99").status_code == 200   # noto'g'ri filtr e'tiborga olinmaydi


def test_downloaded_template_is_readable_by_the_importer(client, teacher, tmp_path):
    t = client.get("/panel/pcep/savollar/shablon/")
    sheet = excel_io.read_questions(t.content)
    assert sheet.rows == [] and not sheet.warnings


def test_old_tmp_uploads_are_cleaned_up(client, teacher, tmp_path, settings):
    d = Path(settings.PCEP_IMPORT_TMP)
    d.mkdir(parents=True, exist_ok=True)
    old = d / "1_oldoldoldoldoldoldold.xlsx"
    old.write_bytes(b"x")
    import os
    os.utime(old, (time.time() - 3 * 86400,) * 2)
    upload(client, make_xlsx(tmp_path / "a.xlsx", rowset("single")))
    assert not old.exists()


def test_sidebar_has_pcep_manage_link(client, teacher):
    assert 'href="/panel/pcep/savollar/"' in client.get("/panel/pcep/savollar/").content.decode()
