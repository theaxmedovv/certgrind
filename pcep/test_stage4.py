"""4-bosqich: bitta-bitta forma, ro'yxat, tahrirlash/nusxa/o'chirish, jonli preview va «Sinab ko'rish»."""
import json
import re
import shutil
import subprocess

import pytest
from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.utils import timezone

from pcep import question_service as qs
from pcep.models import PcepAttempt, PcepAttemptAnswer, PcepOption, PcepQuestion
from pcep.test_question_service import ALL, BASE, RESPONSES, make
from questions.models import SchoolClass
from students.factories import make_student

pytestmark = pytest.mark.django_db
TYPES = list(ALL)


@pytest.fixture
def teacher(client):
    u = get_user_model().objects.create_user("ustoz", password="x")
    client.force_login(u)
    return u


def form_post(fields, **extra):
    """Forma yuboradigan POST: yoqilmagan checkbox yuborilmaydi."""
    d = {k: v for k, v in fields.items() if k not in ("needs_review", "verified", "mark", "_warning") and v is not None}
    for k in ("needs_review", "verified"):
        if fields.get(k):
            d[k] = "ha"
    d.update(extra)
    return d


def new_url(t):
    return f"/panel/pcep/savollar/yangi/{t}/"


def flash(r):
    return [str(m) for m in get_messages(r.wsgi_request)]


def jpost(client, url, body):
    return client.post(url, json.dumps(body), content_type="application/json")


# ================= ruxsat =================
URLS = ["/panel/pcep/savollar/", "/panel/pcep/savollar/yangi/", "/panel/pcep/savollar/yangi/single/", "/panel/pcep/savollar/korinish/", "/panel/pcep/savollar/korinish/tekshirish/"]


def test_anonymous_and_student_cannot_use_any_new_page(client):
    from questions.models import SchoolClass
    from students.models import Student
    q = make(ALL["single"])[1]
    urls = URLS + [f"/panel/pcep/savollar/{q.pk}/", f"/panel/pcep/savollar/{q.pk}/nusxa/", f"/panel/pcep/savollar/{q.pk}/ochirish/"]
    for u in urls:
        assert client.get(u).status_code == 302, u
        assert client.post(u, {}).status_code == 302, u
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    for u in urls:
        assert client.get(u).status_code == 302, u
        assert client.post(u, {}).status_code == 302, u
    assert PcepQuestion.objects.count() == 1 and PcepQuestion.objects.get().pk == q.pk      # POST'lar hech narsani o'zgartirmadi


def test_preview_endpoints_require_post_and_valid_json(client, teacher):
    assert client.get("/panel/pcep/savollar/korinish/").status_code == 405
    assert client.get("/panel/pcep/savollar/korinish/tekshirish/").status_code == 405
    assert client.post("/panel/pcep/savollar/korinish/", "not json", content_type="application/json").status_code == 400
    assert client.post("/panel/pcep/savollar/korinish/", json.dumps({"fields": [1]}), content_type="application/json").status_code == 400
    assert client.post("/panel/pcep/savollar/korinish/tekshirish/", "[]", content_type="application/json").status_code == 400


# ================= ro'yxat =================
def test_list_shows_questions_and_filters(client, teacher):
    for t in TYPES:
        make(ALL[t])
    make({**ALL["single"], "bank": "practice", "text": "Practice savoli xyz"})
    r = client.get("/panel/pcep/savollar/")
    assert r.status_code == 200 and r.context["total"] == 7
    assert client.get("/panel/pcep/savollar/?type=match").context["total"] == 1
    assert client.get("/panel/pcep/savollar/?bank=practice").context["total"] == 1
    assert client.get("/panel/pcep/savollar/?module=1").context["total"] == 7
    assert client.get("/panel/pcep/savollar/?q=xyz").context["total"] == 1
    assert client.get("/panel/pcep/savollar/?q=Tartiblang").context["total"] == 1
    assert client.get("/panel/pcep/savollar/?section=1.3").context["total"] == 7
    assert client.get("/panel/pcep/savollar/?section=2.1").context["total"] == 0
    assert client.get("/panel/pcep/savollar/?verified=1").context["total"] == 0
    assert client.get("/panel/pcep/savollar/?verified=0").context["total"] == 7
    assert client.get("/panel/pcep/savollar/?review=1").context["total"] == 0
    assert client.get("/panel/pcep/savollar/?type=zzz").context["total"] == 7          # noto'g'ri filtr e'tiborga olinmaydi
    pk = PcepQuestion.objects.get(question_type="order").pk
    assert client.get(f"/panel/pcep/savollar/?q=%23{pk}").context["total"] >= 1        # #id bo'yicha qidirish


def test_list_sorts_and_paginates(client, teacher):
    for i in range(30):
        make({**ALL["single"], "text": f"Savol raqami {i}"})
    r = client.get("/panel/pcep/savollar/")
    assert r.context["total"] == 30 and len(r.context["rows"]) == 25 and r.context["page"].paginator.num_pages == 2
    assert len(client.get("/panel/pcep/savollar/?page=2").context["rows"]) == 5
    assert client.get("/panel/pcep/savollar/?page=999").status_code == 200            # Paginator.get_page chegaradan oshganda oxirgisini beradi
    nums = [int(x["q"].source_ref) for x in r.context["rows"]]
    assert nums == sorted(nums)                                               # 2 xonali raqamlar to'g'ri tartiblanadi (1, 2, ... 10, 11 — "10" < "2" emas)
    for s in ("num", "new", "type", "used", "nonsense"):
        assert client.get(f"/panel/pcep/savollar/?sort={s}").status_code == 200
    first = client.get("/panel/pcep/savollar/?sort=new").context["rows"][0]["q"]
    assert first.pk == PcepQuestion.objects.order_by("-id").first().pk


def test_list_marks_used_questions_and_missing_uz(client, teacher):
    q = make(ALL["single"])[1]
    make({**ALL["order"], "uz_javob": "", "uz_nega": "", "uz_xato": "", "uz_eslab": ""})
    att = PcepAttempt.objects.create(student=_student(), mode="practice", total=1, started_at=timezone.now())
    PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0)
    for trial in (PcepAttempt.objects.create(user=teacher, mode="practice", total=1),   # o'qituvchi sinovi va mehmon
                  PcepAttempt.objects.create(mode="practice", total=1)):              # urinishi sanalmaydi
        PcepAttemptAnswer.objects.create(attempt=trial, question=q, order=0)
    rows = {r["q"].question_type: r for r in client.get("/panel/pcep/savollar/").context["rows"]}
    assert rows["single"]["q"].n_used == 1 and rows["order"]["q"].n_used == 0 and rows["order"]["has_uz"] is False and rows["single"]["has_uz"]


# ================= yaratish: 6 tur ham forma orqali =================
def test_choose_type_page_lists_all_six_types(client, teacher):
    r = client.get("/panel/pcep/savollar/yangi/")
    assert r.status_code == 200 and len(r.context["cards"]) == 6
    for t in TYPES:
        assert new_url(t) in r.content.decode()
    assert client.get("/panel/pcep/savollar/yangi/nonsense/").status_code == 404


@pytest.mark.parametrize("t", TYPES)
def test_form_page_renders_for_every_type(client, teacher, t):
    r = client.get(new_url(t))
    assert r.status_code == 200 and r.context["initial"]["type"] == t and r.context["initial"]["editing"] is None
    html = r.content.decode()
    assert 'name="text"' in html and 'name="section"' in html and "pcepQuestionCore" in html


def test_try_button_posts_to_the_check_url_given_by_the_server(client, teacher):
    """«Sinab ko'rish» serverdan kelgan check_url ga yuboradi. Avval manzilni o'zi yasardi (preview_url + 'check/'),
    manzillar o'zbekchalashtirilgach u 404 berib, «Tekshirib bo'lmadi (tarmoq xatosi)» chiqardi."""
    r = client.get(new_url("single"))
    init = r.context["initial"]
    assert init["check_url"] == "/panel/pcep/savollar/korinish/tekshirish/"
    html = r.content.decode()
    assert "post(D.check_url" in html and "D.preview_url +" not in html
    f = {k: v for k, v in ALL["single"].items() if k != "num"}
    j = jpost(client, init["check_url"], {"fields": f, "selected": []})
    assert j.status_code == 200 and j.json()["ok"]


@pytest.mark.parametrize("t", TYPES)
def test_create_each_type_through_the_form(client, teacher, t):
    r = client.post(new_url(t), form_post(ALL[t]))
    assert r.status_code == 302 and r["Location"] == "/panel/pcep/savollar/", getattr(r, "context", None) and r.context["initial"]["errors"]
    q = PcepQuestion.objects.get()
    assert q.question_type == t and q.bank == "module" and q.section == "1.3" and q.module.number == 1
    assert q.source_ref == "1" and q.fingerprint and q.explanation_uz["javob"] == ALL[t]["uz_javob"]
    assert any("qo'shildi" in m for m in flash(r))
    if t in ("single", "multiple"):
        assert q.options.count() == (3 if t == "single" else 4)
        assert {o.text for o in q.options.filter(is_correct=True)} == ({"b"} if t == "single" else {"a", "c"})
    else:
        assert q.interaction and not q.options.exists()


def test_save_and_add_another_keeps_bank_module_section_but_not_content(client, teacher):
    r = client.post(new_url("single"), form_post({**ALL["single"], "bank": "practice", "section": "2.1", "module": 2}, then="again"))
    q = PcepQuestion.objects.get()
    assert r.status_code == 302 and r["Location"] == f"/panel/pcep/savollar/yangi/single/?keep={q.pk}"
    f = client.get(r["Location"]).context["initial"]["fields"]
    assert (f["bank"], f["module"], f["section"]) == ("practice", 2, "2.1") and f["text"] == "" and f["num"] == ""
    assert not f.get("option_a")


def test_consecutive_additions_get_consecutive_numbers(client, teacher):
    for i in range(3):
        client.post(new_url("single"), form_post({**ALL["single"], "text": f"Savol {i}"}))
    assert sorted(int(x) for x in PcepQuestion.objects.values_list("source_ref", flat=True)) == [1, 2, 3]


def test_validation_errors_are_shown_per_field_and_nothing_is_saved(client, teacher):
    bad = {**ALL["single"], "text": "", "section": "", "option_b": "", "option_c": "", "correct": "Z"}
    r = client.post(new_url("single"), form_post(bad))
    assert r.status_code == 200 and PcepQuestion.objects.count() == 0
    errs = r.context["initial"]["errors"]
    assert {"text", "section", "option_a", "correct"} <= set(errs)
    assert r.context["initial"]["fields"]["option_a"] == "a"          # foydalanuvchi yozgani yo'qolmaydi
    r = client.post(new_url("match"), form_post({**ALL["match"], "answer": "1\n2\n9\n4"}))
    assert r.status_code == 200 and "answer" in r.context["initial"]["errors"] and "3-qator" in r.context["initial"]["errors"]["answer"][0]


def test_duplicate_is_rejected_with_link_to_existing(client, teacher):
    first = make(ALL["single"])[1]
    r = client.post(new_url("single"), form_post(ALL["single"]))
    assert r.status_code == 200 and PcepQuestion.objects.count() == 1
    dup = r.context["initial"]["dup"]
    assert dup["id"] == first.pk and dup["url"] == f"/panel/pcep/savollar/{first.pk}/"
    assert "allaqachon bor" in r.context["initial"]["errors"][""][0]


def test_taken_number_is_an_error(client, teacher):
    make({**ALL["single"], "num": 5})
    r = client.post(new_url("single"), form_post({**ALL["single"], "text": "Boshqa matn", "num": 5}))
    assert r.status_code == 200 and "num" in r.context["initial"]["errors"] and PcepQuestion.objects.count() == 1


def test_form_save_verifies_code_gap_by_running_it_in_the_sandbox(client, teacher):
    f = {**BASE, "type": "code_gap", "text": "Joylang", "blocks": "print(\n'hi'\n)\nlen(", "template": "{{1}}{{2}}{{3}}",
         "answer": "1\n2\n3", "expected": "hi"}
    client.post(new_url("code_gap"), form_post(f))
    assert PcepQuestion.objects.get().verified is True


# ================= tahrirlash =================
@pytest.mark.parametrize("t", TYPES)
def test_edit_roundtrip_unchanged_for_every_type(client, teacher, t):
    """Formada ochilgan savol hech narsasi o'zgartirilmay saqlansa — «o'zgarish yo'q», bazadagi hech narsa o'zgarmaydi."""
    q = make(ALL[t])[1]
    before = (q.interaction, [(o.id, o.text, o.is_correct) for o in q.options.all()], q.fingerprint)
    r = client.get(f"/panel/pcep/savollar/{q.pk}/")
    assert r.status_code == 200 and r.context["initial"]["editing"] == q.pk
    fields = r.context["initial"]["fields"]
    assert fields["type"] == t and fields["text"] == q.text
    r = client.post(f"/panel/pcep/savollar/{q.pk}/", form_post(fields))
    assert r.status_code == 302, r.context["initial"]["errors"]
    assert any("o'zgarish yo'q" in m.lower() for m in flash(r))
    q.refresh_from_db()
    assert (q.interaction, [(o.id, o.text, o.is_correct) for o in q.options.all()], q.fingerprint) == before


def test_edit_updates_text_and_options_in_place_keeping_option_ids(client, teacher):
    q = make(ALL["single"])[1]
    ids = list(q.options.values_list("id", flat=True))
    fields = client.get(f"/panel/pcep/savollar/{q.pk}/").context["initial"]["fields"]
    fields.update(text="Yangi matn?", option_a="aa", correct="A")
    r = client.post(f"/panel/pcep/savollar/{q.pk}/", form_post(fields))
    assert r.status_code == 302
    q.refresh_from_db()
    assert q.text == "Yangi matn?" and q.source_ref == "1" and PcepQuestion.objects.count() == 1
    assert list(q.options.values_list("id", flat=True)) == ids
    assert [(o.text, o.is_correct) for o in q.options.all()] == [("aa", True), ("b", False), ("c", False)]
    assert any("yangilandi" in m for m in flash(r))


def test_edit_keeps_past_attempts_intact(client, teacher):
    q = make(ALL["single"])[1]
    right = q.options.get(is_correct=True)
    att = PcepAttempt.objects.create(student=_student(), mode="practice", total=1, started_at=timezone.now())
    ans = PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0, selected_option_ids=[right.id])
    fields = client.get(f"/panel/pcep/savollar/{q.pk}/").context["initial"]["fields"]
    fields.update(text="Matn o'zgardi", uz_javob="Yangi tushuntirish")
    assert client.post(f"/panel/pcep/savollar/{q.pk}/", form_post(fields)).status_code == 302
    ans.refresh_from_db()
    assert ans.question_id == q.pk and ans.selected_option_ids == [right.id] and PcepOption.objects.filter(pk=right.pk).exists()
    assert client.get(f"/panel/pcep/savollar/{q.pk}/").context["used"] == 1


def test_edit_cannot_collide_with_another_question(client, teacher):
    a = make(ALL["single"])[1]
    b = make({**ALL["single"], "text": "Ikkinchi savol"})[1]
    fields = client.get(f"/panel/pcep/savollar/{b.pk}/").context["initial"]["fields"]
    r = client.post(f"/panel/pcep/savollar/{b.pk}/", form_post({**fields, "text": a.text}))
    assert r.status_code == 200 and "allaqachon bor" in r.context["initial"]["errors"][""][0]
    r = client.post(f"/panel/pcep/savollar/{b.pk}/", form_post({**fields, "num": a.source_ref}))
    assert r.status_code == 200 and "num" in r.context["initial"]["errors"]
    b.refresh_from_db()
    assert b.text == "Ikkinchi savol" and b.source_ref == "2"


def test_edit_missing_question_is_404(client, teacher):
    assert client.get("/panel/pcep/savollar/99999/").status_code == 404
    assert client.get("/panel/pcep/savollar/99999/ochirish/").status_code == 404
    assert client.get("/panel/pcep/savollar/99999/nusxa/").status_code == 404


def test_edit_leaves_unrelated_optional_fields_when_checkbox_untouched(client, teacher):
    q = make({**ALL["single"], "needs_review": "ha", "note": "ichki izoh"})[1]
    fields = client.get(f"/panel/pcep/savollar/{q.pk}/").context["initial"]["fields"]
    assert fields["needs_review"] == "ha" and fields["note"] == "ichki izoh"
    fields["needs_review"] = ""                      # belgini olib tashlash
    client.post(f"/panel/pcep/savollar/{q.pk}/", form_post(fields))
    q.refresh_from_db()
    assert q.needs_review is False and q.review_note == "ichki izoh"


# ================= nusxa =================
def test_copy_prefills_everything_but_number_and_saves_as_new(client, teacher):
    q = make(ALL["match"])[1]
    r = client.get(f"/panel/pcep/savollar/{q.pk}/nusxa/")
    assert r.status_code == 302 and r["Location"] == f"/panel/pcep/savollar/yangi/match/?copy={q.pk}"
    f = client.get(r["Location"]).context["initial"]["fields"]
    assert f["num"] == "" and f["blocks"].startswith("Integer")
    r = client.post(new_url("match"), form_post({**f, "text": "Nusxa: " + f["text"]}))
    assert r.status_code == 302 and PcepQuestion.objects.count() == 2
    assert PcepQuestion.objects.order_by("-id").first().source_ref == "2"


def test_copy_without_changes_is_a_duplicate(client, teacher):
    q = make(ALL["single"])[1]
    f = client.get(f"/panel/pcep/savollar/yangi/single/?copy={q.pk}").context["initial"]["fields"]
    r = client.post(new_url("single"), form_post(f))
    assert r.status_code == 200 and r.context["initial"]["dup"]["id"] == q.pk and PcepQuestion.objects.count() == 1


# ================= o'chirish =================
def test_delete_unused_question_confirms_then_deletes(client, teacher):
    q = make(ALL["match"])[1]
    r = client.get(f"/panel/pcep/savollar/{q.pk}/ochirish/")
    assert r.status_code == 200 and r.context["used"] == 0 and PcepQuestion.objects.count() == 1       # GET o'chirmaydi
    r = client.post(f"/panel/pcep/savollar/{q.pk}/ochirish/")
    assert r.status_code == 302 and PcepQuestion.objects.count() == 0 and any("o'chirildi" in m for m in flash(r))


def _student():
    return make_student(SchoolClass.objects.get_or_create(name="7-A")[0])


def test_delete_is_blocked_when_question_was_used_in_student_attempts(client, teacher):
    q = make(ALL["single"])[1]
    att = PcepAttempt.objects.create(student=_student(), mode="practice", total=1, started_at=timezone.now())
    ans = PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0)
    assert client.get(f"/panel/pcep/savollar/{q.pk}/ochirish/").context["used"] == 1
    r = client.post(f"/panel/pcep/savollar/{q.pk}/ochirish/")
    assert r.status_code == 302 and any("o'chirilmaydi" in m for m in flash(r))
    assert PcepQuestion.objects.filter(pk=q.pk).exists() and PcepAttemptAnswer.objects.filter(pk=ans.pk).exists()


def test_teacher_and_guest_trials_do_not_block_deleting_and_go_with_the_question(client, teacher):
    q, other = make(ALL["single"])[1], make(ALL["order"])[1]
    trials = [PcepAttempt.objects.create(user=teacher, mode="practice", total=2), PcepAttempt.objects.create(mode="practice", total=2)]
    for att in trials:
        PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0)
        PcepAttemptAnswer.objects.create(attempt=att, question=other, order=1)
    kept = PcepAttempt.objects.create(user=teacher, mode="practice", total=1)     # bu savolsiz sinov qoladi
    PcepAttemptAnswer.objects.create(attempt=kept, question=other, order=0)
    assert client.get(f"/panel/pcep/savollar/{q.pk}/ochirish/").context["used"] == 0
    r = client.post(f"/panel/pcep/savollar/{q.pk}/ochirish/")
    assert r.status_code == 302 and any("o'chirildi" in m for m in flash(r))
    assert not PcepQuestion.objects.filter(pk=q.pk).exists()
    assert list(PcepAttempt.objects.all()) == [kept] and PcepQuestion.objects.filter(pk=other.pk).exists()


# ================= jonli preview =================
@pytest.mark.parametrize("t", TYPES)
def test_preview_item_matches_student_format_and_hides_the_answer(client, teacher, t):
    r = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": ALL[t]})
    j = r.json()
    assert j["ok"] and j["valid"] and not j["errors"] and j["item"]["kind"] == t and j["item"]["id"] == 0
    raw = r.content.decode()
    for secret in ('"is_correct"', '"correct"', '"answer"', '"solution"', '"result"', "uz_javob", "Javob matni"):
        assert secret not in raw, secret
    if t in ("single", "multiple"):
        assert sorted(o["text"] for o in j["item"]["options"]) == sorted(x for x in ALL[t].values() if x in ("a", "b", "c", "d"))
        assert j["item"]["multiple"] == (t == "multiple") and j["item"]["n_correct"] == (2 if t == "multiple" else 1)
    elif t == "code_gap":
        assert j["item"]["n_slots"] == 5 and j["item"]["decoys"] is True and j["item"]["lines"]
    elif t == "order":
        assert j["item"]["top_label"] == "Eng yuqori"


def test_preview_item_has_same_keys_as_the_student_page_item(client, teacher):
    """Bitta qurilish funksiyasi (views.build_client_item): o'quvchi va preview kalitlari bir xil."""
    from pcep import services
    from pcep.views import _client_item
    for t in TYPES:
        q = make(ALL[t])[1]
        att = PcepAttempt.objects.create(user=teacher, mode="practice", total=1, started_at=timezone.now())
        ans = PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0,
                                               option_order=services.shuffle_ids(q) if t in qs.INTERACTIVE else list(q.options.values_list("id", flat=True)))
        real = _client_item(PcepAttemptAnswer.objects.select_related("question", "question__module").get(pk=ans.pk))
        prev = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {**ALL[t], "text": ALL[t]["text"] + " (preview)"}}).json()["item"]
        assert set(real) == set(prev), t


def test_preview_reports_errors_and_still_renders_when_partially_valid(client, teacher):
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {**ALL["single"], "section": "", "correct": ""}}).json()
    assert j["ok"] and not j["valid"] and {"section", "correct"} <= set(j["errors"]) and j["item"]["kind"] == "single"
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {"type": "single"}}).json()
    assert not j["valid"] and j["item"] is None
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {"type": "match", "blocks": "x"}}).json()
    assert not j["valid"] and j["item"] is None
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {**ALL["single"], "text": "Boshqa", "num": ""}}).json()
    assert j["valid"] and j["num_auto"] and j["num"] == 1


def test_preview_flags_duplicate_with_link_and_writes_nothing(client, teacher):
    q = make(ALL["single"])[1]
    before = PcepQuestion.objects.count()
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": ALL["single"]}).json()
    assert not j["valid"] and j["dup"] == {"id": q.pk, "url": f"/panel/pcep/savollar/{q.pk}/"}
    # tahrirlash rejimida o'zi takror emas
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": ALL["single"], "editing": q.pk}).json()
    assert j["valid"] and j["dup"] is None
    assert PcepQuestion.objects.count() == before


def test_preview_never_runs_code_or_writes_to_database(client, teacher, monkeypatch):
    def boom(*a, **k):
        raise AssertionError("preview kodni ishga tushirmasligi kerak")
    monkeypatch.setattr(qs, "run_python", boom)
    f = {**BASE, "type": "code_gap", "text": "Joylang", "blocks": "print(\n'hi'\n)", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3", "expected": "hi"}
    assert jpost(client, "/panel/pcep/savollar/korinish/", {"fields": f}).json()["valid"]
    assert jpost(client, "/panel/pcep/savollar/korinish/tekshirish/", {"fields": f, "response": {}}).json()["ok"]
    assert PcepQuestion.objects.count() == 0 and not PcepOption.objects.exists()


def test_preview_ignores_unknown_and_nested_fields(client, teacher):
    j = jpost(client, "/panel/pcep/savollar/korinish/", {"fields": {**ALL["single"], "evil": {"a": 1}, "bank": ["x"], "__class__": "y"}}).json()
    assert j["ok"]                                  # 500 emas: begona/ichma-ich qiymatlar tashlab yuboriladi


# ================= «Sinab ko'rish»: haqiqiy baholash =================
def check(client, fields, **extra):
    return jpost(client, "/panel/pcep/savollar/korinish/tekshirish/", {"fields": fields, **extra}).json()


@pytest.mark.parametrize("t", ["match", "order", "categorize", "code_gap"])
def test_check_grades_interactive_with_real_grading(client, teacher, t):
    right, wrong, partial, none = RESPONSES[t]
    j = check(client, ALL[t], response=right)
    assert j["ok"] and j["answered"] and j["correct"] and j["partial"] is None
    assert "Javob matni" in j["key_html"]                            # javob kaliti va tushuntirish — faqat o'qituvchi endpoint'ida
    j = check(client, ALL[t], response=wrong)
    assert j["answered"] and not j["correct"] and j["partial"]["total"] >= 2
    j = check(client, ALL[t], response=partial)
    assert j["answered"] and not j["correct"] and 0 < j["partial"]["ok"] < j["partial"]["total"]
    j = check(client, ALL[t], response=none)
    assert j["ok"] and not j["answered"] and not j["correct"]


def test_check_grades_choice_all_or_nothing_like_students(client, teacher):
    assert check(client, ALL["single"], selected=[2])["correct"]
    assert not check(client, ALL["single"], selected=[1])["correct"]
    assert not check(client, ALL["single"], selected=[])["answered"]
    assert check(client, ALL["multiple"], selected=[1, 3])["correct"]
    j = check(client, ALL["multiple"], selected=[1])
    assert j["answered"] and not j["correct"] and j["partial"] is None            # qisman ball yo'q
    assert not check(client, ALL["multiple"], selected=[1, 2, 3])["correct"]
    assert not check(client, ALL["multiple"], selected=[99, 1])["correct"]       # begona id tashlab yuboriladi


def test_check_rejects_garbage_responses_without_crashing(client, teacher):
    for resp in ("zzz", [], {"slots": "x"}, {"slots": {"t1": "b1", "t2": "b1"}}, {"order": ["i1"]}):
        j = check(client, ALL["match"], response=resp)
        assert j["ok"] and not j["correct"]
    assert jpost(client, "/panel/pcep/savollar/korinish/tekshirish/", {"fields": ALL["single"], "selected": ["x"]}).status_code == 400


def test_check_with_invalid_fields_returns_errors_not_a_key(client, teacher):
    j = check(client, {**ALL["single"], "correct": ""}, selected=[1])
    assert not j["ok"] and "correct" in j["errors"] and "key_html" not in j


def test_student_pages_never_contain_the_answer_key_or_teacher_html(client, teacher):
    """O'quvchi sahifasi (attempt.html) endi umumiy komponentlardan quriladi: javob kalitlari tushib qolmasligi kerak."""
    from questions.models import SchoolClass
    from students.models import Student
    from pcep import services
    for t in TYPES:
        make({**ALL[t], "text": ALL[t]["text"] + " (o'quvchi)"})
    client.logout()
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    att = PcepAttempt.objects.create(student=st, mode="practice", total=6, started_at=timezone.now())
    for i, q in enumerate(PcepQuestion.objects.all()):
        PcepAttemptAnswer.objects.create(attempt=att, question=q, order=i,
                                         option_order=services.shuffle_ids(q) if q.question_type in qs.INTERACTIVE else list(q.options.values_list("id", flat=True)))
    r = client.get(f"/pcep/attempt/{att.pk}/")
    assert r.status_code == 200
    html = r.content.decode()
    assert "function attemptApp" in html and "function pcepQuestionCore" in html and "Blokni sudrab tashlang" in html
    data = json.loads(re.search(r'<script id="pcep-data" type="application/json">(.*?)</script>', html, re.S).group(1))
    for it in data["items"]:
        assert not ({"answer", "solution", "result", "alternatives"} & set(it)), it["kind"]
        for o in it.get("options", []):
            assert set(o) == {"id", "text"}
    assert "Javob matni" not in html and "key_html" not in html


# ================= brauzer kodi: sintaksis =================
@pytest.mark.skipif(not shutil.which("node"), reason="node o'rnatilmagan")
def test_inline_javascript_of_form_and_attempt_pages_is_syntactically_valid(client, teacher, tmp_path):
    from questions.models import SchoolClass
    from students.models import Student
    from pcep import services
    q = make(ALL["match"])[1]
    pages = {"form": client.get(new_url("match")).content.decode(), "edit": client.get(f"/panel/pcep/savollar/{q.pk}/").content.decode(),
             "choice": client.get(new_url("multiple")).content.decode()}
    client.logout()
    st = Student.objects.create(first_name="A", last_name="B", school_class=SchoolClass.objects.create(name="7-A"), code_hash="h" * 64)
    s = client.session
    s["student_id"] = st.id
    s.save()
    att = PcepAttempt.objects.create(student=st, mode="practice", total=1, started_at=timezone.now())
    PcepAttemptAnswer.objects.create(attempt=att, question=q, order=0, option_order=services.shuffle_ids(q))
    pages["attempt"] = client.get(f"/pcep/attempt/{att.pk}/").content.decode()
    for name, html in pages.items():
        scripts = [b for attrs, b in re.findall(r"<script([^>]*)>(.*?)</script>", html, re.S) if "src=" not in attrs and "application/json" not in attrs]
        assert scripts, name
        f = tmp_path / f"{name}.js"
        f.write_text("\n".join(scripts), encoding="utf-8")
        res = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
        assert res.returncode == 0, f"{name}: {res.stderr}"
