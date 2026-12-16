"""Qo'shimcha modullar va «Savollar qayerga qo'shilsin?» tanlovi (Excel import, yangi savol, buyruq, o'quvchi sahifasi)."""
import io
from pathlib import Path

import pytest
from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.core.management.base import CommandError
from openpyxl import load_workbook

from pcep import modules, services
from pcep import question_service as qs
from pcep.models import PcepAttempt, PcepModule, PcepQuestion
from pcep.test_excel import make_xlsx, rowset
from pcep.fingerprint import fingerprint
from pcep.test_question_service import ORDER, SINGLE, errors_of, make
from pcep.test_stage4 import form_post
from pcep.views import attempt_title
from questions.models import SchoolClass
from students.factories import make_student

pytestmark = pytest.mark.django_db


@pytest.fixture
def teacher(client, settings, tmp_path):
    settings.PCEP_IMPORT_TMP = str(tmp_path / "imports")
    u = get_user_model().objects.create_user("ustoz", password="x")
    client.force_login(u)
    return u


def flash(r):
    return [str(m) for m in get_messages(r.wsgi_request)]


def extra(title="Takrorlash"):
    return modules.create_extra(title)


def in_module5(**kw):
    return make({**SINGLE, "module": 5, "section": "", **kw})[1]


# ================= modul qoidalari =================
def test_extra_module_gets_the_next_number_and_no_exam_weight():
    a = extra("Takrorlash")
    assert (a.number, a.exam_weight, a.is_extra) == (5, 0, True)
    assert extra("Qiyin savollar").number == 6
    listed = modules.all_modules()                       # rasmiy 1–4 bazada hali bo'lmasa ham ro'yxatda
    assert [m.number for m in listed] == [1, 2, 3, 4, 5, 6] and [m.is_extra for m in listed] == [False] * 4 + [True] * 2


@pytest.mark.parametrize("title,msg", [("   ", "nomini yozing"), ("x" * 201, "200 belgidan"), (" takrorlash ", "allaqachon bor"),
                                       ("Functions and Exceptions", "allaqachon bor")])
def test_extra_module_title_rules(title, msg):
    extra("Takrorlash")
    with pytest.raises(modules.ModuleError, match=msg):
        modules.create_extra(title)
    assert PcepModule.objects.count() == 1


def test_only_an_empty_extra_module_can_be_deleted_and_official_ones_are_protected():
    m = extra()
    q = in_module5()
    with pytest.raises(modules.ModuleError, match="1 ta savol bor"):
        modules.delete_extra(m)
    q.delete()
    st = PcepAttempt.objects.create(mode="module", module=m,
                                    student=make_student(SchoolClass.objects.create(name="7-A")))
    PcepAttempt.objects.create(mode="module", module=m, user=get_user_model().objects.create_user("u2"))
    PcepAttempt.objects.create(mode="module", module=m)                       # mehmon
    assert [r["tries"] for r in modules.module_rows() if r["m"].number == 5] == [1]   # faqat o'quvchi urinishi
    with pytest.raises(modules.ModuleError, match="1 ta urinish bor"):
        modules.delete_extra(m)
    st.delete()
    modules.delete_extra(m)                                  # o'qituvchi/mehmon sinovlari bloklamaydi, birga o'chadi
    assert not PcepModule.objects.filter(number=5).exists() and not PcepAttempt.objects.exists()
    one = PcepModule.objects.create(number=1, title="Asoslar", exam_weight=18)
    for act in (modules.delete_extra, lambda x: modules.rename_extra(x, "Boshqa nom")):
        with pytest.raises(modules.ModuleError, match="Rasmiy"):
            act(one)
    assert PcepModule.objects.get(number=1).title == "Asoslar"


def test_extra_module_questions_have_an_optional_section_of_any_pcep_module():
    extra()
    for section in ("", "2.2", "4.3"):
        assert errors_of({**SINGLE, "module": 5, "section": section}) == [], section
    assert any("noto'g'ri bo'lim" in e for e in errors_of({**SINGLE, "module": 5, "section": "9.9"}))
    assert any("Bo'lim ko'rsatilmagan" in e for e in errors_of({**SINGLE, "module": 1, "section": ""}))   # rasmiyda majburiy
    assert any("1-modulga tegishli" in e for e in errors_of({**SINGLE, "module": 3, "section": "1.3"}))
    assert any("6-modul yo'q" in e and "1, 2, 3, 4, 5" in e for e in errors_of({**SINGLE, "module": 6}))
    q = in_module5()
    assert (q.module.number, q.module.title, q.section, q.bank) == (5, "Takrorlash", "", "module")


def test_writing_into_an_extra_module_deleted_meanwhile_is_refused():
    m = extra()
    data, errs, _ = qs.compile_question({**SINGLE, "module": 5, "section": ""}, run_code=False)
    assert not errs
    m.delete()
    with pytest.raises(qs.QuestionError, match="5-modul topilmadi"):
        qs.create_or_update(data)
    assert PcepQuestion.objects.count() == 0


# ================= takror: har qo'shimcha modul alohida to'plam =================
def test_existing_fingerprints_stay_and_only_extra_modules_get_their_own_pool():
    t, c = "Savol?", "x = 1"
    assert fingerprint("module", t, c, 3) == fingerprint("module", t, c) == fingerprint("module", t, c, None)
    assert fingerprint("practice", t, c, 5) == fingerprint("practice", t, c)          # bankda modul raqami ahamiyatsiz
    assert len({fingerprint("module", t, c, 5), fingerprint("module", t, c, 6), fingerprint("module", t, c)}) == 3


def test_an_extra_module_may_reuse_an_official_question_but_not_hold_it_twice():
    extra()
    _, one, _ = make(SINGLE)                                                        # 1-modul
    action, five, _ = make({**SINGLE, "module": 5, "section": ""})
    assert action == "create" and five.pk != one.pk and five.module.number == 5
    assert make({**SINGLE, "module": 5, "section": "2.2"})[0] == "duplicate"         # shu modulning o'zida takror
    assert make({**SINGLE, "module": 2, "section": "2.1"})[0] == "duplicate"         # rasmiy 1–4 bitta to'plam: avvalgidek
    assert one.fingerprint == fingerprint("module", SINGLE["text"], "")               # mavjud savol izi o'zgarmadi
    for q in PcepQuestion.objects.all():
        assert q.fingerprint == q.compute_fingerprint()                               # model va servis bir xil hisoblaydi


def test_interactive_content_duplicates_are_looked_up_only_in_the_same_pool():
    """Mazmuni bir xil, lekin JSON i boshqacha saqlangan savol (fingerprint ushlamaydi) ham faqat o'z to'plamida qidiriladi."""
    extra()
    _, q, _ = make({**ORDER, "num": 1})
    PcepQuestion.objects.filter(pk=q.pk).update(interaction={
        "items": [{"id": "i1", "text": "ADDITION"}, {"id": "i2", "text": "DIVISION"}, {"id": "i3", "text": "EXPONENTIATION"}],
        "answer": ["i3", "i2", "i1"], "top_label": "Eng yuqori", "bottom_label": "Eng past"},
        fingerprint="boshqa-json-dan-olingan-iz")                                           # iz bo'yicha topilmaydi
    data, errs, _ = qs.compile_question({**ORDER, "module": 2, "section": "2.1", "num": 9}, run_code=False)
    assert not errs and data["action"] == "duplicate" and data["existing_id"] == q.id   # rasmiy modullar orasida: takror
    data, errs, _ = qs.compile_question({**ORDER, "module": 5, "section": "", "num": 1}, run_code=False)
    assert not errs and data["action"] == "create"                                      # qo'shimcha modulga: yangi savol


# ================= «Modullar» sahifasi =================
def test_modules_page_lists_modules_and_adds_one(client, teacher):
    html = client.get("/panel/pcep/modullar/").content.decode()
    assert "Functions and Exceptions" in html and "Yangi modul qo'shish" in html and "Rasmiy · imtihonda 28%" in html
    r = client.post("/panel/pcep/modullar/", {"title": "Takrorlash"})
    assert r.status_code == 302 and r["Location"] == "/panel/pcep/modullar/"
    assert any("5-modul · Takrorlash" in m for m in flash(r))
    assert client.post("/panel/pcep/modullar/", {"title": "Qiyin", "next": "import"})["Location"] == "/panel/pcep/savollar/import/?qayerga=6"
    assert client.post("/panel/pcep/modullar/", {"title": "Yana", "next": "yangi"})["Location"] == "/panel/pcep/savollar/yangi/?qayerga=7"
    r = client.post("/panel/pcep/modullar/", {"title": " ", "next": "import"})
    assert r["Location"] == "/panel/pcep/savollar/import/" and any("nomini yozing" in m for m in flash(r))
    r = client.post("/panel/pcep/modullar/", {"title": "Boshqa", "next": "https://evil.example/"})
    assert r["Location"] == "/panel/pcep/modullar/"          # next — faqat ma'lum sahifa nomi, tashqi manzil emas
    assert PcepModule.objects.count() == 4
    html = client.get("/panel/pcep/modullar/").content.decode()
    assert "Qo'shimcha · imtihonga kirmaydi" in html and "/panel/pcep/savollar/import/?qayerga=5" in html


def test_rename_and_delete_through_the_page(client, teacher):
    m = extra()
    r = client.post(f"/panel/pcep/modullar/{m.pk}/nomi/", {"title": "Takrorlash 2"})
    m.refresh_from_db()
    assert r.status_code == 302 and m.title == "Takrorlash 2"
    assert client.get(f"/panel/pcep/modullar/{m.pk}/ochirish/").status_code == 405
    in_module5()
    r = client.post(f"/panel/pcep/modullar/{m.pk}/ochirish/")
    assert PcepModule.objects.filter(pk=m.pk).exists() and any("1 ta savol bor" in x for x in flash(r))
    PcepQuestion.objects.all().delete()
    client.post(f"/panel/pcep/modullar/{m.pk}/ochirish/")
    assert not PcepModule.objects.filter(pk=m.pk).exists()


def test_module_pages_need_a_teacher(client):
    m = extra()
    for url in ("/panel/pcep/modullar/", f"/panel/pcep/modullar/{m.pk}/nomi/", f"/panel/pcep/modullar/{m.pk}/ochirish/"):
        r = client.post(url, {"title": "Begona"})
        assert r.status_code == 302 and "/accounts/login/" in r["Location"], url
    assert list(PcepModule.objects.values_list("title", flat=True)) == ["Takrorlash"]


# ================= Excel import: qayerga =================
def check(client, path, qayerga, mode="create"):
    f = SimpleUploadedFile(Path(path).name, Path(path).read_bytes())
    return client.post("/panel/pcep/savollar/import/", {"action": "check", "mode": mode, "qayerga": qayerga, "file": f})


def confirm(client, checked, qayerga, mode="create"):
    return client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": checked.context["token"], "mode": mode,
                                                        "qayerga": qayerga, "only_valid": "1"})


def test_import_page_asks_where_the_questions_go(client, teacher):
    extra()
    html = client.get("/panel/pcep/savollar/import/").content.decode()
    assert "Savollar qayerga qo'shilsin?" in html and "Takrorlash" in html
    assert html.count('type="radio" name="qayerga"') == 1 + 5 + 2      # fayldagidek + 5 modul + Practice + Final
    assert html.count('x-model="joy" required') == 8 and "joy: ''" in html   # oldindan tanlanmagan: o'qituvchi tanlashi shart
    assert 'form="new-module"' in html and 'name="next" value="import"' in html
    assert "joy: '5'" in client.get("/panel/pcep/savollar/import/?qayerga=5").content.decode()


def test_import_puts_every_row_into_the_chosen_module(client, teacher, tmp_path):
    extra()
    rows = rowset("single", "match", "order")              # faylda: modul 1, bo'lim 1.3
    rows[1]["bank"] = "practice"
    r = check(client, make_xlsx(tmp_path / "a.xlsx", rows), "5")
    assert r.context["target_label"] == "5-modul · Takrorlash" and r.context["summary"]["ready"] == 3
    html = r.content.decode()
    assert "Qayerga:" in html and '<input type="hidden" name="qayerga" value="5">' in html
    assert PcepQuestion.objects.count() == 0                  # tekshiruv bazani o'zgartirmaydi
    r = confirm(client, r, "5")
    assert r.context["report"].created == 3 and "5-modul · Takrorlash" in r.content.decode()
    assert set(PcepQuestion.objects.values_list("bank", "module__number", "section")) == {("module", 5, "1.3")}


def test_import_into_an_extra_module_reuses_questions_already_in_official_modules(client, teacher, tmp_path):
    extra()
    path = make_xlsx(tmp_path / "a.xlsx", rowset("single", "match"))
    confirm(client, check(client, path, "1"), "1")
    r = check(client, path, "5")
    assert (r.context["summary"]["ready"], r.context["summary"]["duplicate"]) == (2, 0)
    confirm(client, r, "5")
    assert sorted(PcepQuestion.objects.values_list("module__number", flat=True)) == [1, 1, 5, 5]
    assert check(client, path, "5").context["summary"]["duplicate"] == 2               # ikkinchi marta — takror


def test_import_into_a_test_bank_or_as_in_the_file(client, teacher, tmp_path):
    confirm(client, check(client, make_xlsx(tmp_path / "a.xlsx", rowset("single", "multiple")), "practice"), "practice")
    assert set(PcepQuestion.objects.values_list("bank", "module__number")) == {("practice", 1)}
    PcepQuestion.objects.all().delete()
    rows = rowset("single", "multiple")
    rows[1].update(module=2, section="2.1")
    confirm(client, check(client, make_xlsx(tmp_path / "b.xlsx", rows), "fayl"), "fayl")
    assert sorted(PcepQuestion.objects.values_list("module__number", flat=True)) == [1, 2]


def test_an_official_module_target_keeps_the_section_rule_and_error_download_uses_it(client, teacher, tmp_path):
    rows = rowset("single", "multiple")
    rows[1]["section"] = "3.1"
    r = check(client, make_xlsx(tmp_path / "a.xlsx", rows), "3")
    by_row = {x["number"]: x for x in r.context["rows"]}
    assert by_row[2]["status"] == "error" and "1-modulga tegishli" in " ".join(by_row[2]["errors"])
    assert by_row[3]["status"] == "ready"
    url = f"/panel/pcep/savollar/import/xatolar/{r.context['token']}/?mode=create&qayerga=3"
    assert 'xatolar/' in r.content.decode() and "qayerga=3" in r.content.decode()
    assert load_workbook(io.BytesIO(client.get(url).content))["Savollar"].max_row == 2        # faqat bitta xatoli qator
    assert client.get(url.replace("qayerga=3", "qayerga=77")).status_code == 404


def test_unknown_target_is_rejected_before_reading_the_file(client, teacher, tmp_path):
    r = check(client, make_xlsx(tmp_path / "a.xlsx", rowset("single")), "9")
    assert "«9» degan modul yoki test yo'q" in r.context["file_error"] and r.context.get("token") is None


def test_import_command_target_option(tmp_path):
    extra()
    f = make_xlsx(tmp_path / "a.xlsx", rowset("single", "multiple"))
    out = io.StringIO()
    call_command("import_pcep_excel", str(f), "--target", "5", "--no-run-code", stdout=out)
    assert "Qayerga: 5-modul · Takrorlash" in out.getvalue()
    assert set(PcepQuestion.objects.values_list("module__number", flat=True)) == {5}
    with pytest.raises(CommandError, match="degan modul yoki test yo'q"):
        call_command("import_pcep_excel", str(f), "--target", "8", stdout=io.StringIO())


# ================= yangi savol: qayerga, keyin tur =================
def test_new_question_page_asks_where_then_opens_the_form_there(client, teacher):
    extra()
    html = client.get("/panel/pcep/savollar/yangi/").content.decode()
    assert "Savol qayerga qo'shiladi?" in html and html.count('type="radio" name="qayerga"') == 5 + 2
    assert 'formaction="/panel/pcep/savollar/yangi/single/"' in html and 'name="next" value="yangi"' in html
    r = client.get("/panel/pcep/savollar/yangi/single/?qayerga=5")
    f = r.context["initial"]["fields"]
    assert (f["bank"], f["module"], f["section"]) == ("module", 5, "") and r.context["initial"]["extra_modules"] == ["5"]
    assert '<option value="5">5-modul · Takrorlash</option>' in r.content.decode()
    f = client.get("/panel/pcep/savollar/yangi/code_gap/?qayerga=final").context["initial"]["fields"]
    assert (f["bank"], f["module"]) == ("final", "")
    f = client.get("/panel/pcep/savollar/yangi/single/?qayerga=99").context["initial"]["fields"]
    assert (f["bank"], f["module"]) == ("module", 1)                     # noma'lum joy — odatdagidek
    r = client.post("/panel/pcep/savollar/yangi/single/", form_post({**SINGLE, "module": 5, "section": ""}))
    assert r.status_code == 302
    q = PcepQuestion.objects.get()
    assert (q.module.number, q.section) == (5, "")


def test_question_list_filters_by_extra_module(client, teacher):
    extra()
    in_module5()
    make({**SINGLE, "text": "Rasmiy savol"})
    r = client.get("/panel/pcep/savollar/?module=5")
    html = r.content.decode()
    assert r.context["total"] == 1 and '<option value="5" selected>5-modul · Takrorlash</option>' in html
    assert 'href="/panel/pcep/savollar/yangi/?qayerga=5"' in html and 'href="/panel/pcep/modullar/"' in html


def test_excel_lists_include_extra_modules_and_export_filters_by_them(client, teacher):
    extra()
    in_module5()
    make({**SINGLE, "text": "Rasmiy savol"})
    wb = load_workbook(io.BytesIO(client.get("/panel/pcep/savollar/shablon/").content))
    assert [c.value for c in wb["Qiymatlar"]["C"][:6]] == ["Modul", 1, 2, 3, 4, 5]
    assert any("$C$2:$C$6" in dv.formula1 for dv in wb["Savollar"].data_validations.dataValidation)
    ws = load_workbook(io.BytesIO(client.get("/panel/pcep/savollar/eksport/?module=5").content))["Savollar"]
    assert ws.max_row == 2 and ws.cell(2, 3).value == 5


# ================= o'quvchi =================
def test_students_get_a_test_for_an_extra_module_but_the_mixed_test_stays_official(client):
    from questions.models import SchoolClass
    from students.analytics import _pcep_label
    from students.models import Student
    extra()
    modules.create_extra("Hali bo'sh")
    in_module5(text="Qo'shimcha savol")
    make({**SINGLE, "text": "Rasmiy savol"})
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"),
                                code_hash="h" * 64, status=Student.Status.ACTIVE)
    s = client.session
    s["student_id"] = st.id
    s.save()
    html = client.get("/pcep/").content.decode()
    assert "5-modul" in html and "Qo'shimcha modul" in html and "6-modul" not in html   # savolsiz modul ko'rinmaydi
    r = client.post("/pcep/start/5/", {"size": 0})
    a = PcepAttempt.objects.get()
    assert r.status_code == 302 and (a.mode, a.module.number, a.total) == ("module", 5, 1) and attempt_title(a) == "5-modul testi"
    assert client.post("/pcep/start/6/", {"size": 0}).status_code == 302 and PcepAttempt.objects.count() == 1
    assert client.post("/pcep/start/9/").status_code == 404
    picked = services.pick_questions("mixed", 10, {})
    assert [q.text for q in picked] == ["Rasmiy savol"]
    assert _pcep_label("5") == "5-modul" and _pcep_label("2.2").startswith("2.2 · ")
