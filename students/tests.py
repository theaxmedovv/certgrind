"""O'quvchi hisobi, mashq testi, kuchli/zaif tomonlar va o'qituvchi ko'rinishi testlari."""
import json
import uuid

import pytest
from django.contrib.auth.models import User
from django.core.cache import cache
from django.urls import reverse

from pcep import services as pcep_services
from pcep.models import PcepAttempt, PcepModule, PcepOption, PcepQuestion
from questions.models import Question, QuestionOption, QuestionSet, QuestionSetItem, SchoolClass, Subject, Topic
from quiz import services as quiz_services
from quiz.models import Participant
from quiz.tests import answer as room_answer
from quiz.tests import start_and_begin
from rooms.models import Room
from rooms.services import create_room_with_questions

from . import analytics, codes, logins, practice
from . import stats as S
from .factories import make_student
from .models import (
    ClassPracticeSetting,
    PracticeAttempt,
    Student,
    StudentTopicStat,
)

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def _clean_rate_limits():
    cache.clear()  # IP bo'yicha so'rov cheklovi testlar orasida o'tib ketmasin
    yield
    cache.clear()


# ---------------------------------------------------------------- yordamchilar
def make_topic(teacher, subject, name, n, order=1):
    topic = Topic.objects.create(teacher=teacher, subject=subject, name=name, order=order)
    qs = []
    for i in range(n):
        q = Question.objects.create(teacher=teacher, topic=topic, text=f"{name} savol {i}")
        for j in range(3):
            QuestionOption.objects.create(question=q, text=f"V{j}", is_correct=(j == 0))
        qs.append(q)
    return topic, qs


@pytest.fixture
def world():
    teacher = User.objects.create_user("t", password="x")
    subject = Subject.objects.create(teacher=teacher, name="Python")
    t1, q1 = make_topic(teacher, subject, "Sikllar", 30, 1)
    t2, q2 = make_topic(teacher, subject, "Funksiyalar", 30, 2)
    t3, q3 = make_topic(teacher, subject, "Ro'yxatlar", 30, 3)
    cls = SchoolClass.objects.create(name="7-A")
    return {"teacher": teacher, "subject": subject, "topics": [t1, t2, t3], "cls": cls}


def login(client, student):
    s = client.session
    s["student_id"] = student.id
    s.save()


def post_json(client, url, data):
    return client.post(url, json.dumps(data), content_type="application/json")


def seed_stat(student, topic, answered, correct, source="practice"):
    flags = [1] * correct + [0] * (answered - correct)
    StudentTopicStat.objects.update_or_create(
        student=student, source=source, topic=topic, pcep_section="",
        defaults={"answered": answered, "correct": correct, "recent": flags[-10:]},
    )


# ================================================================ ro'yxatdan o'tish
def student_login(client, username, code):
    return client.post(reverse("student_login"), {"username": username, "code": code})


def test_class_code_lookup_case_insensitive(client, world):
    cls = world["cls"]
    r = post_json(client, reverse("register_class"), {"code": cls.code.lower()})
    assert r.json() == {"ok": True, "class_name": "7-A", "requires_approval": False}
    bad = post_json(client, reverse("register_class"), {"code": "NOPE12"}).json()
    assert not bad["ok"] and "Sinf kodi topilmadi" in bad["message"]


def register(client, cls, code, code2=None, first="Ali", last="Valiyev", username=None):
    return post_json(client, reverse("register_submit"), {
        "class_code": cls.code, "first_name": first, "last_name": last, "code": code, "code2": code2 or code,
        "username": first.lower() if username is None else username,
    }).json()


def test_register_success_hashes_code_and_logs_in(client, world):
    d = register(client, world["cls"], "Olma2025", username=" Ali_07 ")
    assert d == {"ok": True, "pending": False}
    s = Student.objects.get()
    assert s.school_class == world["cls"] and s.is_active and s.username == "ali_07"
    assert "olma2025" not in s.code_hash.lower() and s.code_hash == codes.hash_code("OLMA2025")  # ochiq saqlanmaydi
    assert client.get("/").status_code == 200 and b"Guruh o'yini" in client.get("/").content


@pytest.mark.parametrize("bad", [
    "12345", "a" * 21, "olma 2025", "olma-2025", "олма2025",  # uzunlik / belgilar / kirill
    "123456", "111111", "qwerty", "parol", "PAROL123", "aaaaaa", "abcdef", "654321",  # juda oddiy
])
def test_weak_or_invalid_codes_rejected(client, world, bad):
    d = register(client, world["cls"], bad)
    assert not d["ok"] and d["field"] == "code"
    assert not Student.objects.exists()


def test_code_must_be_confirmed(client, world):
    d = register(client, world["cls"], "Olma2025", "Olma2026")
    assert not d["ok"] and d["field"] == "code2"


def test_login_is_unique_case_insensitive_but_password_need_not_be(client, world):
    cls = world["cls"]
    assert register(client, cls, "Olma2025", username="ali")["ok"]
    client.cookies.clear()
    d = register(client, cls, "Nok2025x", first="Vali", username="ALI")
    assert not d["ok"] and d["field"] == "username" and d["message"] == "Bu login band, boshqasini tanla"
    client.cookies.clear()
    assert register(client, cls, "OLMA2025", first="Vali")["ok"]          # bir xil parol — boshqa login bilan mumkin
    assert Student.objects.count() == 2


@pytest.mark.parametrize("bad", ["", "ab", "a" * 31, "7ali", "ali vali", "ali-vali", "алі", "_ali"])
def test_invalid_logins_rejected(client, world, bad):
    d = register(client, world["cls"], "Olma2025", username=bad)
    assert not d["ok"] and d["field"] == "username"
    assert not Student.objects.exists()


@pytest.mark.parametrize("name,expected", [("Ali", "ali"), ("O'g'iloy", "ogiloy"), ("Gʻayrat", "gayrat"),
                                           ("Азиз", "aziz"), ("Bo", "bo1"), ("Anna-Mariya", "annamariya"), ("123", "oquvchi"),
                                           ("𝕸𝖎𝖗𝖐𝖔𝖒𝖎𝖑", "mirkomil"), ("Madina ✨", "madina"), ("Йўлдош", "yoldosh"),
                                           ("苏莱曼", "oquvchi")])
def test_login_suggested_from_first_name(name, expected):
    assert logins.suggest(name, lambda u: False) == expected


def test_register_name_step_suggests_a_free_login(client, world):
    cls = world["cls"]
    make_student(cls, "Ali", "Valiyev")
    make_student(cls, "Ali", "Karimov")
    d = post_json(client, reverse("register_name"), {"class_code": cls.code, "first_name": "Ali", "last_name": "Usmonov"}).json()
    assert d["ok"] and d["username"] == "ali3"


def test_duplicate_name_warns_but_can_continue(client, world):
    cls = world["cls"]
    make_student(cls, "Ali", "Valiyev")
    d = post_json(client, reverse("register_name"), {"class_code": cls.code, "first_name": " ali ", "last_name": "VALIYEV"}).json()
    assert d["ok"] and d["duplicate"]
    assert register(client, cls, "Olma2025", username="ali2")["ok"]  # davom etish mumkin (login boshqa)
    assert Student.objects.count() == 2


def test_approval_class_creates_pending_student_who_cannot_login(client, world):
    cls = world["cls"]
    cls.requires_approval = True
    cls.save()
    assert register(client, cls, "Olma2025") == {"ok": True, "pending": True}
    s = Student.objects.get()
    assert s.status == Student.Status.PENDING
    assert client.get(reverse("student_profile")).status_code == 302  # avtomatik kirmagan
    r = student_login(client, "ali", "olma2025")
    assert b"tasdiqlanmagan" in r.content
    s.status = Student.Status.ACTIVE
    s.save()
    assert student_login(client, "ALI", "OLMA2025").status_code == 302


def test_login_needs_the_right_login_and_password(client, world):
    make_student(world["cls"], code="Olma2025", username="ali")
    make_student(world["cls"], "Vali", code="Nok2025x", username="vali")
    for username, code in [("ali", "boshqa123"), ("vali", "olma2025"), ("yoq", "olma2025"), ("", "olma2025"), ("ali", "")]:
        r = student_login(client, username, code)
        assert r.status_code == 200 and "Login yoki parol noto" in r.content.decode(), (username, code)
    r = student_login(client, " Ali ", "olma2025")
    assert r.status_code == 302 and client.session["student_id"] == Student.objects.get(username="ali").pk


def test_student_changes_own_login(client, world):
    s = make_student(world["cls"], code="Olma2025", username="ali")
    make_student(world["cls"], "Vali", username="vali")
    url = reverse("student_change_username")
    assert post_json(client, url, {"username": "yangi"}).status_code == 401           # kirmagan
    login(client, s)
    assert "login: <b" in client.get(reverse("student_profile")).content.decode()
    for bad, msg in [("VALI", "band"), ("x", "3–30"), ("1abc", "lotin harfi")]:
        d = post_json(client, url, {"username": bad}).json()
        assert not d["ok"] and msg in d["message"], bad
    assert post_json(client, url, {"username": "ALI"}).json()["ok"]                     # o'zining logini — band emas
    d = post_json(client, url, {"username": "Ali.Valiyev"}).json()
    assert d == {"ok": True, "username": "ali.valiyev"}
    client.cookies.clear()
    assert student_login(client, "ali", "olma2025").status_code == 200                # eski login ishlamaydi
    assert student_login(client, "ali.valiyev", "olma2025").status_code == 302


def test_change_code(client, world):
    s = make_student(world["cls"], code="Olma2025")
    other = make_student(world["cls"], "Vali", "Aliyev", code="Nok2025x")
    login(client, s)
    url = reverse("student_change_code")
    assert not post_json(client, url, {"current": "xato", "code": "Yangi2025", "code2": "Yangi2025"}).json()["ok"]
    assert not post_json(client, url, {"current": "olma2025", "code": "123456", "code2": "123456"}).json()["ok"]
    assert post_json(client, url, {"current": "olma2025", "code": "Yangi2025", "code2": "yangi2025"}).json()["ok"]
    s.refresh_from_db()
    assert s.code_hash == codes.hash_code("YANGI2025") and other.code_hash != s.code_hash
    # boshqa o'quvchining paroli bilan bir xil bo'lishi mumkin: kirish login orqali
    assert post_json(client, url, {"current": "yangi2025", "code": "Nok2025x", "code2": "Nok2025x"}).json()["ok"]


# ================================================================ guruh o'yini faqat o'qituvchi bilan
def make_room(world, n=6):
    qs = list(Question.objects.filter(topic=world["topics"][0])[:n])
    return create_room_with_questions(world["teacher"], dict(name="Test", password="1234", duration_minutes=10, interval_seconds=3), qs)


def test_student_cannot_create_rooms(client, world):
    login(client, make_student(world["cls"]))
    for name in ("room_create", "room_list"):
        r = client.get(reverse(name))
        assert r.status_code == 302 and "/accounts/login/" in r["Location"]
    assert client.post(reverse("room_create"), {"school_class": "all", "password": "1"}).status_code == 302
    from rooms.models import Room
    assert not Room.objects.exists()


def test_student_cannot_play_without_room_or_login(client, world):
    s = make_student(world["cls"])
    body = {"code": "123456", "password": "x"}
    assert post_json(client, reverse("join_api"), body).status_code == 401  # kirmagan
    login(client, s)
    r = post_json(client, reverse("join_api"), body)  # xona yo'q
    assert r.status_code == 400 and not r.json()["ok"]
    assert not Participant.objects.exists()


def test_room_results_closed_to_student_until_teacher_opens(client, world):
    s = make_student(world["cls"])
    room = make_room(world)
    p = quiz_services.join_room(room.code, "1234", s)
    start_and_begin(room, p)
    for pos in range(6):
        room_answer(p, pos, correct=pos % 2 == 0)
    quiz_services.finish_room(room.id)
    login(client, s)
    url = reverse("student_attempt_detail", args=["room", p.id])
    assert client.get(url).json()["locked"] is True  # o'quvchiga yopiq
    # o'qituvchi doim ko'radi
    teacher_detail = analytics.attempt_detail("room", p.id, s, as_teacher=True)
    assert not teacher_detail["locked"] and len(teacher_detail["items"]) == 6
    quiz_services.set_results_visible(room.id, True)
    opened = client.get(url).json()
    assert opened["locked"] is False and len(opened["items"]) == 6
    # tarixda 5 ballik baho va o'rin
    row = analytics.history(s)[0]
    assert row["kind"] == "room" and row["result"] in {"2", "3", "4", "5"} and row["rank"] == 1 and row["score"] > 0


def test_room_answers_update_topic_stats_all_rounds(world):
    s = make_student(world["cls"])
    room = make_room(world, 4)
    p = quiz_services.join_room(room.code, "1234", s)
    start_and_begin(room, p)
    for pos in range(4):
        room_answer(p, pos, correct=True)
    for pos in range(4, 6):  # 2-aylana ham hisoblanadi
        room_answer(p, pos, correct=False)
    st = StudentTopicStat.objects.get(student=s, source="room", topic=world["topics"][0])
    assert (st.answered, st.correct, st.recent) == (6, 4, [1, 1, 1, 1, 0, 0])


def test_joining_again_returns_same_participant_and_kicked_cannot_rejoin(world):
    s = make_student(world["cls"])
    room = make_room(world)
    a = quiz_services.join_room(room.code, "1234", s)
    assert quiz_services.join_room(room.code, "1234", s).id == a.id
    quiz_services.kick_participant(room.id, a.id)
    with pytest.raises(quiz_services.GameError):
        quiz_services.join_room(room.code, "1234", s)


# ================================================================ statistika chegaralari
@pytest.mark.parametrize("answered,correct,expected", [
    (10, 10, S.STRONG), (10, 8, S.STRONG), (5, 4, S.STRONG),   # 80% va undan yuqori
    (10, 7, S.MEDIUM), (5, 3, S.MEDIUM), (100, 60, S.MEDIUM),  # 60–79%
    (100, 59, S.WEAK), (10, 5, S.WEAK), (5, 0, S.WEAK),        # 60% dan past
    (4, 4, S.NO_DATA), (0, 0, S.NO_DATA), (1, 0, S.NO_DATA),   # kamida 5 ta javob
])
def test_status_thresholds(answered, correct, expected):
    assert S.status_for(answered, correct) == expected


def test_trend():
    assert S.trend_for([1, 1, 1]) is None
    assert S.trend_for([0, 0, 0, 0, 0, 1, 1, 1, 1, 1]) == "up"
    assert S.trend_for([1, 1, 1, 1, 1, 0, 0, 0, 0, 0]) == "down"
    assert S.trend_for([1, 0, 1, 0, 1, 1, 0, 1, 0, 1]) == "flat"


def test_breakdown_strongest_weakest_and_insufficient(world):
    s = make_student(world["cls"])
    t1, t2, t3 = world["topics"]
    seed_stat(s, t1, 10, 9)   # kuchli
    seed_stat(s, t2, 10, 4)   # zaif
    seed_stat(s, t3, 3, 3)    # ma'lumot yetarli emas
    bd = analytics.student_breakdown(s)
    by = {r["label"]: r for r in bd["rows"]}
    assert by["Sikllar"]["status"] == S.STRONG and by["Funksiyalar"]["status"] == S.WEAK
    assert by["Ro'yxatlar"]["status"] == S.NO_DATA and by["Ro'yxatlar"]["status_label"] == "Ma'lumot yetarli emas"
    assert [r["label"] for r in bd["strongest"]] == ["Sikllar"]
    assert [r["label"] for r in bd["weakest"]] == ["Funksiyalar"]
    assert bd["advice"] and "Funksiyalar" in bd["advice"][0]


def test_breakdown_source_filter(world):
    s = make_student(world["cls"])
    t1, t2, _ = world["topics"]
    seed_stat(s, t1, 10, 9, source="room")
    seed_stat(s, t2, 10, 2, source="practice")
    assert [r["label"] for r in analytics.student_breakdown(s, "room")["rows"]] == ["Sikllar"]
    assert [r["label"] for r in analytics.student_breakdown(s, "practice")["rows"]] == ["Funksiyalar"]
    assert len(analytics.student_breakdown(s, "all")["rows"]) == 2
    assert analytics.student_breakdown(s, "pcep")["rows"] == []


def test_student_sees_only_own_stats_and_attempts(client, world):
    a = make_student(world["cls"], "Ali", "A")
    b = make_student(world["cls"], "Bobur", "B")
    t1 = world["topics"][0]
    seed_stat(b, t1, 10, 1)
    att = practice.start_attempt(b, [t1.id], 10)
    practice.finish_attempt(att)
    login(client, a)
    # A ning statistikasida B ning mavzulari yo'q
    page = client.get(reverse("student_stats")).content.decode()
    assert "Sikllar" not in page and "Bobur" not in page
    # B ning urinishini ko'ra olmaydi
    assert client.get(reverse("student_attempt_detail", args=["practice", att.id])).status_code == 404
    assert client.get(reverse("practice_result", args=[att.id])).status_code == 404
    assert client.get(reverse("practice_play", args=[att.id])).status_code == 404
    assert post_json(client, reverse("practice_answer", args=[att.id]), {"answer": 1, "option": 1}).status_code == 404
    # o'qituvchi paneli o'quvchiga yopiq
    assert client.get(reverse("student_list")).status_code == 302
    assert client.get(reverse("student_detail", args=[b.pk])).status_code == 302


# ================================================================ mashq testi
def test_practice_only_selected_topics_and_equal_split(world):
    s = make_student(world["cls"])
    t1, t2, t3 = world["topics"]
    att = practice.start_attempt(s, [t1.id, t2.id], 20)
    topics = [a.topic_id for a in att.answers.all()]
    assert set(topics) == {t1.id, t2.id} and t3.id not in topics
    assert topics.count(t1.id) == topics.count(t2.id) == 10  # teng taqsimot
    att3 = practice.start_attempt(s, [t1.id, t2.id, t3.id], 10)  # 10 / 3 -> 4,3,3 (teng)
    ids3 = [a.topic_id for a in att3.answers.all()]
    counts = sorted(ids3.count(t) for t in (t1.id, t2.id, t3.id))
    assert counts == [3, 3, 4]


def test_practice_redistributes_when_topic_has_few_questions(world):
    s = make_student(world["cls"])
    t1 = world["topics"][0]
    small, _ = make_topic(world["teacher"], world["subject"], "Kichik", 3, 9)
    att = practice.start_attempt(s, [t1.id, small.id], 20)
    ids = [a.topic_id for a in att.answers.all()]
    assert len(ids) == 20 and ids.count(small.id) == 3 and ids.count(t1.id) == 17
    assert len({a.question_id for a in att.answers.all()}) == 20  # takrorsiz


@pytest.mark.parametrize("count,ok", [(9, False), (10, True), (100, True), (101, False), (0, False), ("x", False), (None, False)])
def test_practice_question_count_bounds(world, count, ok):
    s = make_student(world["cls"])
    topics = [t.id for t in world["topics"]]
    if ok:
        att = practice.start_attempt(s, topics, count)
        assert att.total == min(int(count), 90)  # dunyoda jami 90 ta savol bor
    else:
        with pytest.raises(practice.PracticeError):
            practice.start_attempt(s, topics, count)


def test_practice_weak_topic_selection(world):
    s = make_student(world["cls"])
    t1, t2, t3 = world["topics"]
    t4, _ = make_topic(world["teacher"], world["subject"], "Satrlar", 30, 4)
    seed_stat(s, t1, 20, 19)   # kuchli
    seed_stat(s, t2, 10, 2)    # eng zaif
    seed_stat(s, t3, 10, 5)    # zaif
    seed_stat(s, t4, 10, 6)    # o'rtacha
    assert analytics.weak_topic_ids(s) == [t2.id, t3.id, t4.id]
    att = practice.start_weak_attempt(s, 30)
    assert att.mode == PracticeAttempt.Mode.WEAK
    assert set(att.topics.values_list("id", flat=True)) == {t2.id, t3.id, t4.id}
    assert t1.id not in {a.topic_id for a in att.answers.all()}


def test_practice_weak_requires_data(world):
    s = make_student(world["cls"])
    with pytest.raises(practice.PracticeError) as e:
        practice.start_weak_attempt(s, 10)
    assert e.value.code == "no_weak"


def test_practice_closed_topic_and_disabled_class(client, world):
    s = make_student(world["cls"])
    t1, t2, _ = world["topics"]
    setting = ClassPracticeSetting.objects.create(school_class=world["cls"], topics_restricted=True)
    setting.open_topics.add(t1)  # faqat o'tilgan mavzu ochiq
    assert practice.start_attempt(s, [t1.id], 10).total == 10
    with pytest.raises(practice.PracticeError) as e:
        practice.start_attempt(s, [t1.id, t2.id], 10)
    assert e.value.code == "closed"
    login(client, s)
    r = post_json(client, reverse("practice_start"), {"topics": [t2.id], "count": 10})
    assert r.status_code == 400 and not r.json()["ok"]
    # mashq o'chirilgan sinf
    setting.practice_enabled = False
    setting.save()
    with pytest.raises(practice.PracticeError) as e:
        practice.start_attempt(s, [t1.id], 10)
    assert e.value.code == "disabled"
    r = post_json(client, reverse("practice_start"), {"topics": [t1.id], "count": 10})
    assert r.status_code == 400 and "o'chirib" in r.json()["message"]
    assert b"o'chirib" in client.get(reverse("practice")).content
    assert not practice.open_topics(world["cls"]).exists()


def test_practice_pages_render(client, world):
    s = make_student(world["cls"])
    login(client, s)
    r = client.get(reverse("practice"))
    assert r.status_code == 200 and b"Sikllar" in r.content and b"Zaif mavzularim" in r.content
    assert client.get("/").status_code == 200
    login(client, s)
    cls = world["cls"]
    ClassPracticeSetting.objects.update_or_create(school_class=cls, defaults={"practice_enabled": False})
    assert "o'chirib qo'ygan" in client.get("/").content.decode()


def test_practice_flow_records_results_and_stats(client, world):
    s = make_student(world["cls"])
    t1, t2, _ = world["topics"]
    login(client, s)
    r = post_json(client, reverse("practice_start"), {"topics": [t1.id, t2.id], "count": 10})
    att = PracticeAttempt.objects.get()
    assert r.json()["url"] == f"/mashq/{att.id}/" and att.learning_mode
    page = client.get(f"/mashq/{att.id}/").content.decode()
    assert '"is_correct"' not in page  # to'g'ri javoblar oldindan yuborilmaydi
    for i, a in enumerate(att.answers.all()):
        correct = next(o["id"] for o in a.snapshot["options"] if o["is_correct"])
        wrong = next(o["id"] for o in a.snapshot["options"] if not o["is_correct"])
        out = post_json(client, reverse("practice_answer", args=[att.id]), {"answer": a.id, "option": correct if i < 7 else wrong}).json()
        assert out["ok"] and out["is_correct"] == (i < 7) and correct in out["correct_ids"]  # o'rganish rejimi
        # qayta javob berib bo'lmaydi
        assert post_json(client, reverse("practice_answer", args=[att.id]), {"answer": a.id, "option": wrong}).status_code == 409
    assert post_json(client, reverse("practice_finish", args=[att.id]), {}).json()["ok"]
    att.refresh_from_db()
    assert (att.correct, att.total, att.percent) == (7, 10, 70.0) and att.finished_at
    assert sum(x.answered for x in StudentTopicStat.objects.filter(student=s, source="practice")) == 10
    assert sum(x.correct for x in StudentTopicStat.objects.filter(student=s, source="practice")) == 7
    row = analytics.history(s)[0]
    assert row["kind"] == "practice" and row["percent"] == 70.0 and row["rank"] is None and row["score"] is None
    assert b"70%" in client.get(reverse("practice_result", args=[att.id])).content
    # xatolarim bo'yicha qayta yechish
    r = post_json(client, reverse("practice_retry", args=[att.id]), {})
    new = PracticeAttempt.objects.get(pk=int(r.json()["url"].strip("/").split("/")[-1]))
    assert new.mode == "mistakes" and new.total == 3
    assert set(new.answers.values_list("question_id", flat=True)) == set(att.answers.filter(is_correct=False).values_list("question_id", flat=True))


def test_practice_no_learning_mode_hides_correct_answers(world):
    s = make_student(world["cls"])
    att = practice.start_attempt(s, [world["topics"][0].id], 10, learning_mode=False)
    a = att.answers.first()
    opt = a.option_order[0]
    out = practice.submit_answer(att, a.id, opt)
    assert out == {"ok": True, "recorded": True}
    assert all("correct_ids" not in q and "is_correct" not in q for q in practice.client_questions(att))


def test_practice_rejects_foreign_option_and_finished_attempt(world):
    s = make_student(world["cls"])
    att = practice.start_attempt(s, [world["topics"][0].id], 10)
    a = att.answers.first()
    with pytest.raises(practice.PracticeError):
        practice.submit_answer(att, a.id, 10 ** 9)
    practice.finish_attempt(att)
    with pytest.raises(practice.PracticeError) as e:
        practice.submit_answer(att, a.id, a.option_order[0])
    assert e.value.code == "finished"


def test_practice_timer_deadline(world):
    from datetime import timedelta
    from django.utils import timezone

    s = make_student(world["cls"])
    att = practice.start_attempt(s, [world["topics"][0].id], 10, timer_minutes=10)
    assert att.time_limit_seconds == 600 and practice.remaining_seconds(att) <= 600
    PracticeAttempt.objects.filter(pk=att.pk).update(started_at=timezone.now() - timedelta(minutes=11))
    att.refresh_from_db()
    a = att.answers.first()
    with pytest.raises(practice.PracticeError) as e:
        practice.submit_answer(att, a.id, a.option_order[0])
    assert e.value.code == "timeout"
    att.refresh_from_db()
    assert att.finished_at


# ================================================================ PCEP
def make_pcep_question(module, section, text):
    q = PcepQuestion.objects.create(
        bank="module", module=module, section=section, text=text, fingerprint=uuid.uuid4().hex,
    )
    PcepOption.objects.create(question=q, text="to'g'ri", is_correct=True, order=0)
    PcepOption.objects.create(question=q, text="xato", is_correct=False, order=1)
    return q


def test_pcep_results_go_to_profile_and_stats(client, world):
    s = make_student(world["cls"])
    m1 = PcepModule.objects.create(number=1, title="Asoslar", exam_weight=18)
    qs = [make_pcep_question(m1, "1.1", f"S{i}") for i in range(5)]
    login(client, s)
    r = client.post(reverse("pcep:start", args=["1"]), {"size": 10})
    att = PcepAttempt.objects.get()
    assert att.student == s and r.status_code == 302
    for a in att.answers.all():
        correct = list(a.question.options.filter(is_correct=True).values_list("id", flat=True))
        wrong = list(a.question.options.filter(is_correct=False).values_list("id", flat=True))
        a.selected_option_ids = correct if a.order < 4 else wrong
        a.save()
    pcep_services.finish_attempt(att)
    st = StudentTopicStat.objects.get(student=s, source="pcep", pcep_section="1.1")
    assert (st.answered, st.correct) == (5, 4) and st.topic is None
    row = analytics.history(s)[0]
    assert row["kind"] == "pcep" and row["percent"] == 80.0 and row["result"] == "O'tdi"
    bd = analytics.student_breakdown(s, "pcep")
    assert bd["pcep_modules"][0]["label"] == "PCEP 1-modul" and bd["pcep_modules"][0]["children"][0]["status"] == S.STRONG
    # PCEP urinishi faqat o'ziga ko'rinadi
    other = make_student(world["cls"], "Vali", "B")
    client2 = type(client)()
    login(client2, other)
    assert client2.get(reverse("pcep:result", args=[att.id])).status_code == 404
    assert client.get(reverse("pcep:result", args=[att.id])).status_code == 200


# ================================================================ profil va o'qituvchi ko'rinishi
def test_profile_page_and_history_filter(client, world):
    s = make_student(world["cls"])
    t1 = world["topics"][0]
    att = practice.start_attempt(s, [t1.id], 10)
    for a in att.answers.all():
        practice.submit_answer(att, a.id, a.option_order[0])
    practice.finish_attempt(att)
    login(client, s)
    r = client.get(reverse("student_profile"))
    body = r.content.decode()
    assert r.status_code == 200 and "Yechilgan testlar" in body and "O'sish grafigi" in body and "Nishonlar" in body
    assert "avatar" not in body.lower()
    assert client.get(reverse("student_profile") + "?tur=pcep").status_code == 200
    assert client.get(reverse("student_stats") + "?manba=practice").status_code == 200


def test_teacher_sees_student_details_class_analysis_and_columns(client, world):
    teacher = world["teacher"]
    cls = world["cls"]
    a = make_student(cls, "Ali", "Valiyev")
    twin = make_student(cls, "ali", "valiyev")  # takror ism
    c = make_student(cls, "Vali", "Karimov")
    t1, t2, _ = world["topics"]
    seed_stat(a, t1, 10, 2)
    seed_stat(c, t1, 10, 3)
    seed_stat(twin, t1, 10, 9)
    seed_stat(a, t2, 10, 9)
    att = practice.start_attempt(a, [t1.id], 10)
    for x in att.answers.all():
        practice.submit_answer(att, x.id, x.option_order[0])
    practice.finish_attempt(att)
    client.login(username="t", password="x")
    lst = client.get(reverse("student_list")).content.decode()
    assert "takror ism" in lst and "Mashq testlari" in lst and "PCEP urinishlari" in lst and "Oxirgi faollik" in lst
    assert lst.count("takror ism") == 2
    detail = client.get(reverse("student_detail", args=[a.pk]))
    assert detail.status_code == 200 and b"Qoidabuzarliklar" in detail.content
    # urinish tafsiloti (mashq) o'qituvchiga ochiq
    d = client.get(reverse("student_attempt_teacher", args=[a.pk, "practice", att.id])).json()
    assert len(d["items"]) == 10 and not d["locked"]
    # sinf tahlili: Sikllar bo'yicha qiynalayotganlar
    data = analytics.class_overview(cls, "all")
    by = {r["label"]: r for r in data["rows"]}
    names = [x["student"].first_name.lower() for x in by["Sikllar"]["struggling"]]
    assert set(names) == {"ali", "vali"} and "ali" in names
    assert by["Sikllar"]["status"] == S.WEAK or by["Sikllar"]["percent"] < 70
    page = client.get(reverse("class_analysis") + f"?sinf={cls.pk}")
    assert page.status_code == 200 and b"Qiynalayotganlar" in page.content
    # ism va sinfni faqat o'qituvchi o'zgartiradi
    other_cls = SchoolClass.objects.create(name="8-B")
    client.post(reverse("student_update", args=[c.pk]), {"first_name": "Vali", "last_name": "Yangi", "school_class": other_cls.pk})
    c.refresh_from_db()
    assert c.last_name == "Yangi" and c.school_class == other_cls


def test_teacher_approves_or_rejects_pending(client, world):
    cls = world["cls"]
    cls.requires_approval = True
    cls.save()
    p1 = make_student(cls, "A", "A", status=Student.Status.PENDING)
    p2 = make_student(cls, "B", "B", status=Student.Status.PENDING)
    client.login(username="t", password="x")
    client.post(reverse("student_decide", args=[p1.pk]), {"action": "approve"})
    client.post(reverse("student_decide", args=[p2.pk]), {"action": "reject"})
    p1.refresh_from_db()
    assert p1.is_active and not Student.objects.filter(pk=p2.pk).exists()


def test_teacher_class_settings(client, world):
    cls = world["cls"]
    t1, t2, _ = world["topics"]
    client.login(username="t", password="x")
    old = cls.code
    client.post(reverse("class_settings", args=[cls.pk]), {"action": "regenerate"})
    cls.refresh_from_db()
    assert cls.code != old and len(cls.code) == 6
    client.post(reverse("class_settings", args=[cls.pk]), {"action": "approval", "value": "1"})
    cls.refresh_from_db()
    assert cls.requires_approval
    assert client.get(reverse("class_practice", args=[cls.pk])).status_code == 200
    client.post(reverse("class_practice", args=[cls.pk]), {"practice_enabled": "1", "topics_restricted": "1", "topics": [t2.pk]})
    s = ClassPracticeSetting.objects.get(school_class=cls)
    assert s.practice_enabled and s.topics_restricted and list(s.open_topics.all()) == [t2]
    assert [t.pk for t in practice.open_topics(cls)] == [t2.pk]
    assert client.get(reverse("classes")).status_code == 200


# ================================================================ avatar yo'q
def test_no_avatar_anywhere(world):
    assert "avatar" not in {f.name for f in Student._meta.get_fields()}
    assert "avatar" not in {f.name for f in Participant._meta.get_fields()}
    s = make_student(world["cls"])
    assert s.color.startswith("#") and s.color == Student.objects.get(pk=s.pk).color  # o'zgarmas, ID asosida
    room = make_room(world)
    p = quiz_services.join_room(room.code, "1234", s)
    st = quiz_services.student_state(p.id)
    assert st["me"]["color"] == s.color and "avatar" not in st["me"]


def test_teacher_sets_a_new_password_without_knowing_the_old_one(client, world):
    cls = world["cls"]
    a = make_student(cls, "Ali", "Valiyev", code="olma2025", username="ali")
    url = reverse("student_set_code", args=[a.pk])
    # kirmagan foydalanuvchi va o'quvchi parolni o'zgartira olmaydi
    assert client.post(url, {"code": "Yangi2025", "code2": "Yangi2025"}).status_code == 302
    login(client, a)
    client.post(url, {"code": "Yangi2025", "code2": "Yangi2025"})
    a.refresh_from_db()
    assert a.code_hash == codes.hash_code("olma2025")
    client.logout()
    client.login(username="t", password="x")
    assert client.get(url).status_code == 405                                     # faqat POST
    page = client.get(reverse("student_detail", args=[a.pk])).content.decode()
    assert "Login va parolni o'zgartirish" in page and url in page and "login: <b" in page
    # xato parollar saqlanmaydi: juda oddiy, takrori mos emas, juda qisqa
    for code, code2, why in [("123456", "123456", "juda oddiy"), ("Yangi2025", "Yangi2026", "bir xil emas"),
                             ("ab", "ab", "6–20")]:
        r = client.post(url, {"code": code, "code2": code2}, follow=True)
        msgs = [str(m) for m in r.context["messages"]]
        assert any(why in m for m in msgs), (code, msgs)
        a.refresh_from_db()
        assert a.code_hash == codes.hash_code("olma2025")
    r = client.post(url, {"code": "Yangi2025", "code2": "yangi2025"}, follow=True)
    assert any("yangi parol saqlandi" in str(m) for m in r.context["messages"])
    a.refresh_from_db()
    assert a.code_hash == codes.hash_code("yangi2025")
    # o'quvchi yangi parol bilan kiradi, eskisi ishlamaydi
    client.logout()
    assert student_login(client, "ali", "olma2025").status_code != 302
    assert student_login(client, "ali", "YANGI2025").status_code == 302


def test_teacher_changes_student_login(client, world):
    cls = world["cls"]
    a = make_student(cls, "Ali", "Valiyev", code="olma2025", username="ali")
    make_student(cls, "Vali", username="vali")
    url = reverse("student_set_username", args=[a.pk])
    assert client.post(url, {"username": "yangi"}).status_code == 302            # kirmagan: kirish sahifasiga
    a.refresh_from_db()
    assert a.username == "ali"
    client.login(username="t", password="x")
    for bad, why in [("Vali", "band"), ("ab", "3–30"), ("ali vali", "lotin harfi")]:
        r = client.post(url, {"username": bad}, follow=True)
        assert any(why in str(m) for m in r.context["messages"]), bad
        a.refresh_from_db()
        assert a.username == "ali"
    r = client.post(url, {"username": "Ali_V"}, follow=True)
    assert any("yangi login: ali_v" in str(m) for m in r.context["messages"])
    a.refresh_from_db()
    assert a.username == "ali_v"
    assert "ali_v" in client.get(reverse("student_list") + "?q=ali_").content.decode()   # ro'yxatda login bo'yicha qidiruv
    client.logout()
    assert student_login(client, "ali_v", "olma2025").status_code == 302


# ================================================================ sinf uchun xona: faqat parol bilan
def test_class_room_is_shown_on_home_and_joined_with_password_only(client, world):
    cls, other_cls = world["cls"], SchoolClass.objects.create(name="8-B")
    me, stranger = make_student(cls), make_student(other_cls, "Vali")
    qs = list(Question.objects.filter(topic=world["topics"][0])[:4])
    mine = create_room_with_questions(world["teacher"], dict(name="Sikllar nazorati", password="1234", duration_minutes=10,
                                                             interval_seconds=3, school_class=cls), qs)
    theirs = create_room_with_questions(world["teacher"], dict(name="8-B xonasi", password="1234", duration_minutes=10,
                                                               interval_seconds=3, school_class=other_cls), qs)
    login(client, me)
    home = client.get("/").content.decode()
    assert "Sikllar nazorati" in home and "8-B xonasi" not in home
    assert 'placeholder="Xona raqami"' not in home                       # «hamma uchun» xona yo'q: raqam so'ralmaydi
    url = reverse("join_api")
    d = post_json(client, url, {"room": mine.pk, "password": "xato"}).json()
    assert not d["ok"] and d["code"] == "auth"
    d = post_json(client, url, {"room": theirs.pk, "password": "1234"}).json()  # boshqa sinf xonasi
    assert not d["ok"] and d["code"] == "auth"
    d = post_json(client, url, {"room": mine.pk, "password": "1234"}).json()
    assert d["ok"] and Participant.objects.get(room=mine).student == me
    assert post_json(client, url, {"room": "abc", "password": "1234"}).status_code == 400
    # boshqa sinf o'quvchisi xona raqami bilan ham kira olmaydi
    login(client, stranger)
    d = post_json(client, url, {"code": mine.code, "password": "1234"}).json()
    assert not d["ok"] and d["code"] == "class" and "7-A sinf uchun" in d["message"]
    # tugagan sinf xonasi bosh sahifada ko'rinmaydi
    mine.status = mine.Status.FINISHED
    mine.save()
    login(client, me)
    assert "Sikllar nazorati" not in client.get("/").content.decode()


def test_room_form_offers_class_choice_and_saves_it(client, world):
    client.login(username="t", password="x")
    page = client.get(reverse("room_create")).content.decode()
    assert "Qaysi sinf uchun" in page and "7-A sinf" in page and "Hamma uchun" in page
    assert 'name="name"' not in page and "Xona nomi" not in page              # xona nomi so'ralmaydi
    qset = QuestionSet.objects.create(teacher=world["teacher"], name="To'plam", subject=world["subject"])
    for i, q in enumerate(Question.objects.filter(topic=world["topics"][0])[:3]):
        QuestionSetItem.objects.create(question_set=qset, question=q, order=i)
    base = {"password": "1234", "duration_minutes": 10, "interval_seconds": 3, "question_set": qset.pk,
            "steal_min_percent": 5, "steal_max_percent": 20, "freeze_min_seconds": 5, "freeze_max_seconds": 15,
            "grade_5": 86, "grade_4": 71, "grade_3": 56}
    # sinf tanlanmasa xona yaratilmaydi
    r = client.post(reverse("room_create"), {**base, "school_class": ""})
    assert r.status_code == 200 and "Sinfni tanlang" in r.content.decode() and not Room.objects.exists()
    assert client.post(reverse("room_create"), base).status_code == 200 and not Room.objects.exists()
    assert client.post(reverse("room_create"), {**base, "school_class": world["cls"].pk}).status_code == 302
    assert client.post(reverse("room_create"), {**base, "school_class": "all"}).status_code == 302
    rooms = list(Room.objects.order_by("id"))
    assert [r.school_class for r in rooms] == [world["cls"], None]
    # nom avtomatik: sinf va to'plamdan
    assert [r.name for r in rooms] == ["7-A sinf — To'plam", "To'plam"]


def test_class_room_qr_page_asks_only_password(client, world):
    cls, other_cls = world["cls"], SchoolClass.objects.create(name="8-B")
    qs = list(Question.objects.filter(topic=world["topics"][0])[:3])
    room = create_room_with_questions(world["teacher"], dict(name="7-A sinf — Sikllar", password="1234", duration_minutes=10,
                                                             interval_seconds=3, school_class=cls), qs)
    open_room = create_room_with_questions(world["teacher"], dict(name="Ochiq", password="1234", duration_minutes=10,
                                                                  interval_seconds=3), qs)
    login(client, make_student(cls))
    page = client.get(reverse("join", args=[room.code])).content.decode()
    assert 'type="password"' in page and 'class="otp"' not in page and "7-A sinf — Sikllar" in page
    assert 'class="otp"' in client.get(reverse("join", args=[open_room.code])).content.decode()
    login(client, make_student(other_cls, "Vali"))
    page = client.get(reverse("join", args=[room.code])).content.decode()
    assert "7-A sinf uchun" in page and 'type="password"' not in page
