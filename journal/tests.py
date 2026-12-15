"""Baholash jadvali: umumiy natija qoidasi, sinflar ro'yxati, kunlik jadval va katakchalarni saqlash."""
import json
from datetime import timedelta

import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

from questions.models import SchoolClass
from students.factories import make_student
from students.models import Student

from .models import DayGrade, Mark, overall_mark

G, Y, R = Mark.GREEN, Mark.YELLOW, Mark.RED


@pytest.mark.parametrize("marks, expected", [
    ((G, G, G, G), G),  # 2,0
    ((G, G, G, R), G),  # 1,5 — chegara Yashilga kiradi
    ((G, G, Y, R), Y),  # 1,25
    ((G, Y, R, R), Y),  # 0,75
    ((Y, Y, R, R), R),  # 0,5 — 0,6 dan past
    ((R, R, R, R), R),
    ((G, G, G, None), None),
    ((None, None, None, None), None),
])
def test_overall_rule(marks, expected):
    assert overall_mark(marks) == expected


@pytest.fixture
def teacher(client, db):
    user = User.objects.create_user("ustoz", password="x")
    client.force_login(user)
    return user


@pytest.fixture
def school_class(db):
    return SchoolClass.objects.create(name="5-A")


def post(client, school_class, student, field, value, day=None):
    body = {"student": student.pk, "field": field, "value": value, "date": str(day or timezone.localdate())}
    url = reverse("journal:save", args=[school_class.pk])
    return client.post(url, json.dumps(body), content_type="application/json")


def test_class_list_links_to_every_class(client, teacher, school_class):
    other = SchoolClass.objects.create(name="6-B")
    student = make_student(school_class)
    make_student(school_class, first_name="Kutayotgan", status=Student.Status.PENDING)
    DayGrade.objects.create(student=student, date=timezone.localdate(), behavior=G)
    response = client.get(reverse("journal:index"))
    assert [(c.name, c.n_students, c.n_graded) for c in response.context["classes"]] == [("5-A", 1, 1), ("6-B", 0, 0)]
    for c in (school_class, other):
        assert reverse("journal:sheet", args=[c.pk]) in response.content.decode()


def test_sheet_opens_today_with_only_this_classs_active_students(client, teacher, school_class):
    make_student(school_class, first_name="Vali", last_name="Zokirov")
    make_student(school_class, first_name="Ali", last_name="Aliyev")
    make_student(school_class, first_name="Kutayotgan", status=Student.Status.PENDING)
    make_student(SchoolClass.objects.create(name="6-B"), first_name="Boshqa")
    response = client.get(reverse("journal:sheet", args=[school_class.pk]))
    assert response.context["day"] == timezone.localdate()
    assert [r["student"].last_name for r in response.context["rows"]] == ["Aliyev", "Zokirov"]
    assert response.context["n_pending"] == 1
    assert timezone.localdate().strftime("%d.%m.%Y") in response.content.decode()


def test_overall_appears_after_all_four_marks(client, teacher, school_class):
    student = make_student(school_class)
    for field, value in (("behavior", "2"), ("attendance", "2"), ("homework", "2")):
        assert post(client, school_class, student, field, value).json() == {"ok": True, "overall": None}
    response = post(client, school_class, student, "handwriting", "0")
    assert response.json()["overall"] == {"label": "Yashil", "css": "is-g"}
    grade = DayGrade.objects.get()
    assert (grade.behavior, grade.attendance, grade.homework, grade.handwriting) == (2, 2, 2, 0)
    html = client.get(reverse("journal:sheet", args=[school_class.pk])).content.decode()
    assert 'class="mark-total is-g" data-overall>Yashil<' in html
    assert 'class="mark is-r" data-field="handwriting"' in html


def test_each_day_is_separate(client, teacher, school_class):
    student = make_student(school_class)
    yesterday = timezone.localdate() - timedelta(days=1)
    post(client, school_class, student, "note", "  Kechikdi  ", day=yesterday)
    url = reverse("journal:sheet", args=[school_class.pk])
    assert client.get(url).context["rows"][0]["note"] == ""
    old = client.get(url, {"sana": str(yesterday)})
    assert old.context["rows"][0]["note"] == "Kechikdi"
    assert list(old.context["recent"]) == [yesterday]


@pytest.mark.parametrize("raw", ["", "abc", "2026-13-45", "2999-01-01"])
def test_bad_or_future_date_falls_back_to_today(client, teacher, school_class, raw):
    response = client.get(reverse("journal:sheet", args=[school_class.pk]), {"sana": raw})
    assert response.context["day"] == timezone.localdate()


def test_clearing_every_cell_removes_the_row(client, teacher, school_class):
    student = make_student(school_class)
    post(client, school_class, student, "behavior", "0")
    post(client, school_class, student, "note", "x")
    post(client, school_class, student, "behavior", "")
    assert DayGrade.objects.count() == 1
    post(client, school_class, student, "note", "")
    assert DayGrade.objects.count() == 0


def test_save_rejects_wrong_input(client, teacher, school_class):
    student = make_student(school_class)
    stranger = make_student(SchoolClass.objects.create(name="6-B"))
    waiting = make_student(school_class, status=Student.Status.PENDING)
    tomorrow = timezone.localdate() + timedelta(days=1)
    assert post(client, school_class, student, "behavior", "3").status_code == 400
    assert post(client, school_class, student, "student_id", "1").status_code == 400
    assert post(client, school_class, student, "behavior", "2", day=tomorrow).status_code == 400
    assert post(client, school_class, stranger, "behavior", "2").status_code == 404
    assert post(client, school_class, waiting, "behavior", "2").status_code == 404
    assert client.get(reverse("journal:save", args=[school_class.pk])).status_code == 405
    assert DayGrade.objects.count() == 0


def test_only_teachers_can_open(client, school_class):
    student = make_student(school_class)
    for url in (reverse("journal:index"), reverse("journal:sheet", args=[school_class.pk])):
        assert client.get(url).url.startswith("/accounts/login/")
    assert post(client, school_class, student, "behavior", "2").status_code == 302
    assert DayGrade.objects.count() == 0
