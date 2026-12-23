"""O'qituvchi panelidagi xonalar ro'yxati: sinf bo'yicha saralash (?sinf=<id> | sinfsiz)."""
import pytest
from django.contrib.auth.models import User
from django.urls import reverse

from questions.models import SchoolClass
from rooms.models import Room
from rooms.views import NO_CLASS

pytestmark = pytest.mark.django_db


def make_room(teacher, name, school_class=None, status=Room.Status.WAITING):
    return Room.objects.create(
        teacher=teacher, name=name, code=Room.generate_code(), password="x",
        school_class=school_class, status=status,
    )


@pytest.fixture
def data(client):
    t = User.objects.create_user("ustoz", password="pw12345")
    other = User.objects.create_user("boshqa", password="pw12345")
    a, b = SchoolClass.objects.create(name="7-A"), SchoolClass.objects.create(name="8-B")
    empty = SchoolClass.objects.create(name="9-V")          # bu o'qituvchining xonasi yo'q
    foreign = SchoolClass.objects.create(name="10-G")       # faqat boshqa o'qituvchining xonasi bor
    rooms = {
        "a1": make_room(t, "A1", a),
        "a2": make_room(t, "A2", a, Room.Status.FINISHED),
        "b1": make_room(t, "B1", b, Room.Status.FINISHED),
        "free": make_room(t, "Hamma uchun", None),
    }
    make_room(other, "Begona", foreign)
    make_room(other, "Begona 2", a)
    client.login(username="ustoz", password="pw12345")
    return client, {"a": a, "b": b, "empty": empty, "foreign": foreign}, rooms


def names(response):
    return sorted(r.name for r in response.context["rooms"])


def tabs(response):
    return [(t["label"], t["n"]) for t in response.context["class_tabs"]]


def test_tabs_list_only_classes_with_own_rooms(data):
    client, _, _ = data
    r = client.get(reverse("room_list"))
    assert r.status_code == 200
    assert tabs(r) == [("Hammasi", 4), ("7-A", 2), ("8-B", 1), ("Sinfsiz", 1)]
    assert r.context["active_tab"]["key"] == ""
    assert names(r) == ["A1", "A2", "B1", "Hamma uchun"]
    html = r.content.decode()
    assert 'href="?sinf=' in html and "9-V" not in html and "10-G" not in html and "Begona" not in html


def test_filter_by_class_and_no_class(data):
    client, cls, _ = data
    r = client.get(reverse("room_list"), {"sinf": cls["a"].pk})
    assert names(r) == ["A1", "A2"]
    assert r.context["active_tab"]["label"] == "7-A"
    # tanlov sahifada belgilanadi, ro'yxat (sonlar) o'zgarmaydi
    assert tabs(r)[1] == ("7-A", 2) and 'aria-current="page"' in r.content.decode()
    r = client.get(reverse("room_list"), {"sinf": NO_CLASS})
    assert names(r) == ["Hamma uchun"] and r.context["active_tab"]["label"] == "Sinfsiz"


@pytest.mark.parametrize("value", ["", "abc", "999999", "²", "-1", "1.5", "sinfsiz2"])
def test_unknown_class_falls_back_to_all(data, value):
    client, _, _ = data
    r = client.get(reverse("room_list"), {"sinf": value})
    assert r.status_code == 200 and r.context["active_tab"]["key"] == ""
    assert names(r) == ["A1", "A2", "B1", "Hamma uchun"]


def test_class_without_own_rooms_falls_back_to_all(data):
    client, cls, _ = data
    for c in (cls["empty"], cls["foreign"]):
        r = client.get(reverse("room_list"), {"sinf": c.pk})
        assert r.status_code == 200 and r.context["active_tab"]["key"] == ""
        assert names(r) == ["A1", "A2", "B1", "Hamma uchun"]       # boshqa o'qituvchining xonasi chiqmaydi


def test_results_list_counts_only_finished_rooms(data):
    client, cls, _ = data
    r = client.get(reverse("results_list"))
    assert tabs(r) == [("Hammasi", 2), ("7-A", 1), ("8-B", 1)]   # yakunlangan sinfsiz xona yo'q
    assert names(client.get(reverse("results_list"), {"sinf": cls["b"].pk})) == ["B1"]
    # sinfsiz xonasi yakunlanmagan: «Sinfsiz» kaliti bu sahifada yo'q -> hammasi
    assert names(client.get(reverse("stats_list"), {"sinf": NO_CLASS})) == ["A2", "B1"]


def test_rooms_newest_first(data):
    from datetime import timedelta

    from django.utils import timezone

    client, cls, rooms = data
    now = timezone.now()
    for i, key in enumerate(["b1", "free", "a2", "a1"]):          # a1 — eng yangisi
        Room.objects.filter(pk=rooms[key].pk).update(created_at=now - timedelta(days=10 - i))
    r = client.get(reverse("room_list"))
    assert [x.name for x in r.context["rooms"]] == ["A1", "A2", "Hamma uchun", "B1"]
    r = client.get(reverse("room_list"), {"sinf": cls["a"].pk})
    assert [x.name for x in r.context["rooms"]] == ["A1", "A2"]


def test_selector_hidden_when_single_group(client):
    t = User.objects.create_user("t", password="x")
    a = SchoolClass.objects.create(name="5-A")
    make_room(t, "R1", a)
    make_room(t, "R2", a)
    client.login(username="t", password="x")
    r = client.get(reverse("room_list"))
    assert r.context["class_tabs"] == [] and names(r) == ["R1", "R2"]
    assert "Sinf bo'yicha saralash" not in r.content.decode()
    # xonasiz o'qituvchi: bo'sh holat
    Room.objects.all().delete()
    r = client.get(reverse("room_list"))
    assert r.status_code == 200 and r.context["class_tabs"] == [] and "Hali xona yo'q" in r.content.decode()
