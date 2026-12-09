"""PCEP loyihaning bir qismi sifatida: yagona URL tuzilmasi, o'quvchi/o'qituvchi ramkalari, eski manzillar va panel."""
from datetime import timedelta

import pytest
from django.contrib.auth.models import User
from django.template import Context, Template
from django.test import RequestFactory
from django.urls import resolve, reverse
from django.utils import timezone

from pcep.models import PcepAttempt, PcepModule, PcepQuestion
from questions.models import SchoolClass
from students.factories import make_student

pytestmark = pytest.mark.django_db


@pytest.fixture
def teacher():
    return User.objects.create_user("ustoz", password="x", first_name="Malika")


def login_student(client, student):
    s = client.session
    s["student_id"] = student.id
    s.save()


def finished(student, percent, mode="mixed", module=None, days_ago=0):
    at = timezone.now() - timedelta(days=days_ago)
    return PcepAttempt.objects.create(student=student, mode=mode, module=module, total=30,
                                      correct=round(percent * 30 / 100), percent=percent, finished_at=at)


# ------------------------------------------------------------------ manzillar
@pytest.mark.parametrize("name,kwargs,url", [
    ("pcep:home", {}, "/pcep/"),
    ("pcep:stats", {}, "/pcep/stats/"),
    ("pcep:panel", {}, "/panel/pcep/"),
    ("pcep:manage", {}, "/panel/pcep/savollar/"),
    ("pcep:manage_import", {}, "/panel/pcep/savollar/import/"),
    ("pcep:manage_edit", {"pk": 7}, "/panel/pcep/savollar/7/"),
    ("pcep:manage_new", {"qtype": "single"}, "/panel/pcep/savollar/yangi/single/"),
])
def test_pcep_lives_inside_the_main_project_urls(name, kwargs, url):
    assert reverse(name, kwargs=kwargs) == url


@pytest.mark.parametrize("old,new", [
    ("/pcep/manage/", "/panel/pcep/savollar/"),
    ("/pcep/manage/12/edit/", "/panel/pcep/savollar/12/"),
    ("/pcep/manage/12/copy/", "/panel/pcep/savollar/12/nusxa/"),
    ("/pcep/manage/12/delete/", "/panel/pcep/savollar/12/ochirish/"),
    ("/pcep/manage/new/", "/panel/pcep/savollar/yangi/"),
    ("/pcep/manage/new/order/", "/panel/pcep/savollar/yangi/order/"),
    ("/pcep/manage/help/", "/panel/pcep/savollar/yordam/"),
    ("/pcep/manage/import/", "/panel/pcep/savollar/import/"),
    ("/pcep/manage/template/", "/panel/pcep/savollar/shablon/"),
    ("/pcep/manage/export/?bank=final", "/panel/pcep/savollar/eksport/?bank=final"),
    ("/pcep/manage/nomalum/", "/panel/pcep/savollar/"),
])
def test_old_manage_urls_redirect_to_teacher_panel(client, old, new):
    r = client.get(old)
    assert r.status_code == 302 and r["Location"] == new


# ------------------------------------------------------------------ ramkalar
def test_pcep_home_asks_anonymous_visitor_to_log_in(client):
    r = client.get("/pcep/")
    assert r.status_code == 302
    assert r["Location"].startswith(reverse("student_login")) and "next=/pcep/" in r["Location"]


def test_student_sees_pcep_inside_student_cabinet(client):
    student = make_student(SchoolClass.objects.create(name="7-A"), "Aziza", "Karimova")
    login_student(client, student)
    html = client.get("/pcep/").content.decode()
    assert 'class="s-header"' in html and "t-sidebar" not in html
    assert 'href="/mashq/"' in html and 'href="/pcep/"' in html   # umumiy o'quvchi menyusi
    assert "Aziza" in html


def test_teacher_trying_pcep_stays_inside_teacher_panel(client, teacher):
    client.force_login(teacher)
    html = client.get("/pcep/").content.decode()
    assert "t-sidebar" in html and 'class="s-header"' not in html
    assert 'href="/panel/pcep/"' in html and 'href="/panel/pcep/savollar/"' in html


def test_teacher_sidebar_marks_pcep_section_active(client, teacher):
    client.force_login(teacher)
    html = client.get("/panel/pcep/savollar/import/").content.decode()
    assert 'href="/panel/pcep/savollar/" class="t-link is-active"' in html
    assert 'href="/panel/pcep/" class="t-link "' in html


# ------------------------------------------------------------------ o'qituvchi paneli
def test_pcep_overview_is_for_teachers_only(client):
    assert client.get("/panel/pcep/").status_code == 302
    login_student(client, make_student(SchoolClass.objects.create(name="7-A")))
    r = client.get("/panel/pcep/")
    assert r.status_code == 302 and "/accounts/login/" in r["Location"]


def test_pcep_overview_shows_students_and_filters_by_class(client, teacher):
    m = PcepModule.objects.create(number=1, title="Basics", exam_weight=18)
    PcepQuestion.objects.create(bank="module", module=m, text="Q", question_type="single", fingerprint="f1")
    a, b = SchoolClass.objects.create(name="7-A"), SchoolClass.objects.create(name="8-B")
    aziza = make_student(a, "Aziza", "Karimova")
    bekzod = make_student(b, "Bekzod", "Toshmatov")
    for p in (80, 76, 90):
        finished(aziza, p)
    finished(bekzod, 40, mode="module", module=m)
    client.force_login(teacher)

    r = client.get("/panel/pcep/")
    html = r.content.decode()
    assert r.status_code == 200
    assert "Aziza Karimova" in html and "Bekzod Toshmatov" in html
    assert r.context["tiles"]["students"] == 2 and r.context["tiles"]["attempts"] == 4
    assert r.context["tiles"]["ready"] == 1          # Aziza: (80+76+90)/3 = 82% > 70%
    assert 'class="subnav"' in html                  # PCEP bo'limi ichki menyusi

    html = client.get(f"/panel/pcep/?sinf={b.pk}").content.decode()
    assert "Bekzod Toshmatov" in html and "Aziza Karimova" not in html


def test_teacher_dashboard_links_to_pcep(client, teacher):
    client.force_login(teacher)
    r = client.get(reverse("dashboard"))
    assert r.status_code == 200 and r.context["pcep"]["questions"] == 0
    assert 'href="/panel/pcep/"' in r.content.decode()


# ------------------------------------------------------------------ {% active %} tegi
@pytest.mark.parametrize("path,pattern,expected", [
    ("/panel/pcep/savollar/import/", "pcep:manage*", "is-active"),
    ("/panel/pcep/savollar/import/", "pcep:panel", ""),
    ("/panel/pcep/", "pcep:panel", "is-active"),
    ("/panel/pcep/", "dashboard pcep:panel", "is-active"),
    ("/panel/", "dashboard", "is-active"),
    ("/panel/", "pcep:dashboard", ""),                 # nom bir xil, lekin namespace boshqa
])
def test_active_tag(path, pattern, expected):
    request = RequestFactory().get(path)
    request.resolver_match = resolve(path)
    out = Template("{% load ui %}{% active pattern %}").render(Context({"request": request, "pattern": pattern}))
    assert out == expected
