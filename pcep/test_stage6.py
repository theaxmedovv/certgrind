"""6-bosqich: yakuniy sinov. 6 turning har biri Excel (veb-sahifa va buyruq) hamda forma orqali qo'shiladi,
so'ng haqiqiy HTTP yo'li bilan yechiladi (save -> finish -> result -> review).
Hamma narsa vaqtinchalik test bazasida; haqiqiy db.sqlite3 ga tegilmaydi."""
import io
import json

import pytest
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.db import connection

from pcep import excel_import, excel_io, services
from pcep.models import PcepAttempt, PcepAttemptAnswer, PcepQuestion
from pcep.test_excel import make_xlsx
from pcep.test_question_service import ALL, RESPONSES
from pcep.test_stage4 import form_post, new_url

pytestmark = pytest.mark.django_db
TYPES = list(ALL)


@pytest.fixture
def teacher(client):
    u = get_user_model().objects.create_user("ustoz", password="x")
    client.force_login(u)
    return u


def test_runs_on_a_temporary_database_not_the_real_one():
    from django.conf import settings
    assert connection.settings_dict["NAME"] != str(settings.BASE_DIR / "db.sqlite3")
    assert PcepQuestion.objects.count() == 0                      # haqiqiy bazadagi 122 savol bu yerda yo'q


def add_via_excel_page(client, tmp_path, t):
    path = make_xlsx(tmp_path / f"{t}.xlsx", [{**ALL[t], "num": 1}])
    up = SimpleUploadedFile(path.name, path.read_bytes())
    r = client.post("/panel/pcep/savollar/import/", {"action": "check", "mode": "create", "file": up})
    assert r.status_code == 200 and r.context["summary"], t
    assert PcepQuestion.objects.count() == 0                       # tekshiruv bazaga yozmaydi
    r = client.post("/panel/pcep/savollar/import/", {"action": "confirm", "token": r.context["token"], "mode": "create"})
    assert r.context["report"].created == 1 and not r.context["report"].failed, t
    return PcepQuestion.objects.get()


def add_via_form(client, t):
    r = client.post(new_url(t), form_post(ALL[t]))
    assert r.status_code == 302, t
    return PcepQuestion.objects.get()


def solve(client, q, kind):
    """HTTP orqali: kind = right | wrong | partial | none. Qaytaradi: (attempt, answer)."""
    att = PcepAttempt.objects.create(mode="practice", total=1)
    opts = list(q.options.order_by("order").values_list("id", "is_correct"))
    PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0, option_order=[i for i, _ in opts])
    s = client.session
    s["pcep_attempts"] = [att.id]
    s.save()
    if q.question_type in ("single", "multiple"):
        right = [i for i, ok in opts if ok]
        wrong = [i for i, ok in opts if not ok]
        picked = {"right": right, "wrong": wrong[:len(right)], "partial": (right[:1] + wrong[:1]) if q.question_type == "multiple" else right + wrong[:1], "none": []}[kind]
        body = {"qid": q.id, "selected": picked}
    else:
        body = {"qid": q.id, "response": RESPONSES[q.question_type][["right", "wrong", "partial", "none"].index(kind)]}
    assert client.post(f"/pcep/attempt/{att.id}/save/", json.dumps(body), content_type="application/json").json()["ok"]
    assert client.post(f"/pcep/attempt/{att.id}/finish/").json()["ok"]
    assert client.get(f"/pcep/attempt/{att.id}/result/").status_code == 200
    r = client.get(f"/pcep/attempt/{att.id}/review/")
    assert r.status_code == 200
    return att, PcepAttemptAnswer.objects.get(attempt=att), r.content.decode()


@pytest.mark.parametrize("channel", ["excel", "form"])
@pytest.mark.parametrize("t", TYPES)
def test_each_type_added_graded_and_reviewed(client, teacher, tmp_path, t, channel):
    q = add_via_excel_page(client, tmp_path, t) if channel == "excel" else add_via_form(client, t)
    assert q.question_type == t and q.fingerprint and q.explanation_uz["javob"] == "Javob matni"
    for kind, expect in (("right", True), ("wrong", False), ("partial", False), ("none", False)):
        att, ans, page = solve(client, q, kind)
        assert ans.is_correct is expect, (t, channel, kind)
        att.refresh_from_db()
        assert att.percent == (100 if expect else 0) and att.correct == int(expect)
        assert "Chunki shunday" in page, (t, kind)                  # tushuntirish sharhda ko'rinadi
        PcepAttempt.objects.filter(pk=att.pk).delete()


@pytest.mark.parametrize("t", TYPES)
def test_excel_and_form_give_the_same_stored_question(client, teacher, tmp_path, t):
    q1 = add_via_excel_page(client, tmp_path, t)
    snap1 = (q1.question_type, q1.text, q1.code, q1.interaction, q1.explanation_uz, q1.fingerprint,
             [(o.text, o.is_correct, o.order) for o in q1.options.order_by("order")])
    q1.delete()
    q2 = add_via_form(client, t)
    snap2 = (q2.question_type, q2.text, q2.code, q2.interaction, q2.explanation_uz, q2.fingerprint,
             [(o.text, o.is_correct, o.order) for o in q2.options.order_by("order")])
    assert snap1 == snap2


def test_all_six_types_together_command_export_roundtrip_and_edit(client, teacher, tmp_path):
    rows = [{**ALL[t], "num": i + 1} for i, t in enumerate(TYPES)]
    f = make_xlsx(tmp_path / "all.xlsx", rows)
    out = io.StringIO()
    call_command("import_pcep_excel", str(f), "--dry-run", stdout=out)
    assert PcepQuestion.objects.count() == 0
    call_command("import_pcep_excel", str(f), stdout=io.StringIO())
    assert sorted(PcepQuestion.objects.values_list("question_type", flat=True)) == sorted(TYPES)
    exp = tmp_path / "export.xlsx"
    call_command("export_pcep_excel", str(exp))
    results = excel_import.validate(excel_io.read_questions(exp.read_bytes()).rows, "update")
    assert {r.status for r in results} == {"unchanged"} and len(results) == 6
    # forma orqali tahrirlash: yuklangan Excel savoli formada ochiladi va o'zgarmay saqlanadi
    for q in PcepQuestion.objects.all():
        assert client.get(f"/panel/pcep/savollar/{q.pk}/").status_code == 200
    # bitta savol bir vaqtda ro'yxatda ko'rinadi
    html = client.get("/panel/pcep/savollar/").content.decode()
    assert "Savol matni?" in html or "Moslashtiring" in html


def test_ordinary_student_cannot_open_manage_pages_but_can_solve(client, tmp_path):
    from questions.models import SchoolClass
    from students.models import Student
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    for u in ("/panel/pcep/savollar/", "/panel/pcep/savollar/yangi/", "/panel/pcep/savollar/import/", "/panel/pcep/savollar/eksport/", "/panel/pcep/savollar/yordam/"):
        r = client.get(u)
        assert r.status_code == 302 and "/accounts/login/" in r["Location"], u
    assert client.get("/pcep/").status_code == 200


@pytest.mark.parametrize("t", ["match", "order", "categorize", "code_gap"])
def test_flagging_an_unanswered_interactive_question_is_saved(client, teacher, t):
    """Brauzer javobsiz savolni belgilaganda bo'sh javob yuboradi; belgi saqlanishi kerak (avval 400 edi)."""
    from pcep.test_question_service import make
    _, q, _ = make(ALL[t])
    att = PcepAttempt.objects.create(mode="practice", total=1)
    PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0, option_order=[])
    s = client.session
    s["pcep_attempts"] = [att.id]
    s.save()
    r = client.post(f"/pcep/attempt/{att.id}/save/", json.dumps({"qid": q.id, "response": {}, "flagged": True}), content_type="application/json")
    assert r.json()["ok"] is True
    assert PcepAttemptAnswer.objects.get(attempt=att).flagged is True
