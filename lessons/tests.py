"""Python darslari: dars fayllari, kod misollari va test javoblari, sahifalar, o'quvchi jarayoni va o'qituvchi paneli."""
import re
from datetime import timedelta

import pytest
from django.contrib.auth.models import User
from django.contrib.messages import get_messages
from django.urls import reverse
from django.utils import timezone
from django.utils.html import escape

from questions.models import SchoolClass
from students.factories import make_student

from . import content, examples
from .models import LessonProgress
from .views import summary_for

LESSON_FILES = sorted(content.CONTENT_DIR.glob("*.md"))
FIRST, SECOND, LAST = "kerakli-dasturlar", "hello-world", "moslashuvchan-funksiya"


# ============================================================================ dars fayllari
def test_course_has_22_lessons_in_order():
    lessons = content.all_lessons()
    assert [x.number for x in lessons] == list(range(1, 23))
    assert (lessons[0].slug, lessons[-1].slug) == (FIRST, LAST)
    assert len({x.slug for x in lessons}) == len(lessons)
    # har bir bo'limda dars bor va bo'limlar kurs tartibida
    assert [g[0] for g in content.grouped()] == [p[0] for p in content.PARTS]


def test_neighbors_of_first_and_last_lesson():
    lessons = content.all_lessons()
    assert content.neighbors(lessons[0]) == (None, lessons[1])
    assert content.neighbors(lessons[-1]) == (lessons[-2], None)


@pytest.mark.parametrize("lesson", content.all_lessons(), ids=lambda x: x.slug)
def test_every_lesson_is_complete(lesson):
    assert lesson.title and lesson.summary and lesson.minutes > 0
    sections = [t["name"] for t in lesson.toc]
    assert len(sections) >= 4
    assert "O'zingizni tekshiring" in sections and "Mashqlar" in sections
    assert lesson.quiz_count >= 4
    assert lesson.body.count("data-quiz>") == 1
    assert 'class="solution"' in lesson.body
    assert "LESSONBLOCK" not in lesson.body


# ============================================================================ kod misollari va test javoblari
@pytest.mark.parametrize("path", LESSON_FILES, ids=lambda p: p.stem)
def test_code_examples_run_and_match_shown_output(path):
    """Darsdagi har bir ```python bloki va Python yechimlari haqiqiy Python'da ishlaydi; ```output bo'lsa — mos keladi."""
    found = examples.run(examples.extract(path))
    assert found
    problems = [p for p in map(examples.problem, found) if p]
    assert not problems, "\n\n".join(problems)


OUTPUT_QUESTION = re.compile(r"chiqaradi|natija beradi")
TICKED = re.compile(r"`([^`]+)`")


def _quiz_code_questions():
    for path in LESSON_FILES:
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        for m in content.BLOCK_RE.finditer(text):
            if m.group(1) == "quiz":
                for q in content.parse_quiz(m.group(3)):
                    if q["code"] and OUTPUT_QUESTION.search(q["text"]):
                        yield path.name, q


def _answer_matches(answer, out, err):
    """To'g'ri variant: `qiymat` · `A` va `B` (qatorlar) · 1, 2, 3 (qatorlar) · N ta (qatorlar soni) · `XError` xatosi."""
    m = re.fullmatch(r"`(\w+Error)` xatosi", answer)
    if m:
        return bool(err) and err[-1].startswith(m.group(1) + ":")
    if err:
        return False
    m = re.fullmatch(r"(\d+) ta", answer)
    if m:
        return len(out) == int(m.group(1))
    parts = TICKED.findall(answer) or [x.strip() for x in answer.split(",")]
    if len(parts) == 1:
        return "\n".join(out).strip() == parts[0]
    return [x.strip() for x in out] == parts


def test_quiz_answers_match_real_output():
    """«Bu kod nimani chiqaradi?» savollarining to'g'ri javobi kodning haqiqiy natijasi bilan bir xil."""
    items = list(_quiz_code_questions())
    assert len(items) > 50
    runs = examples.run([examples.Example(name, 0, "\n".join(q["code"])) for name, q in items])
    wrong = []
    for (name, q), ex in zip(items, runs):
        answer = next(text for text, ok in q["options"] if ok)
        out = [x.rstrip() for x in ex.out.rstrip("\n").split("\n")] if ex.out.strip() else []
        err = ex.err.strip().splitlines()
        if not _answer_matches(answer, out, err):
            wrong.append(f"{name}: {q['text']}\n  javob: {answer}\n  natija: {ex.out!r} {err[-1:] or ''}")
    assert not wrong, "\n".join(wrong)


def _write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def test_example_checker_compares_output_stdin_and_errors(tmp_path):
    path = _write(tmp_path, "01-sinov.md", (
        "```python\nprint(2 + 2)\n```\n\n```output\n5\n```\n\n"
        "```python\nism = input('Ism: ')\nprint('Salom,', ism)\n```\n\n```stdin\nAli\n```\n\n"
        "```output\nIsm: Ali\nSalom, Ali\n```\n\n"
        "```python\nprint('boshi')\nprint(1 / 0)\n```\n\n"
        "```output\nboshi\nTraceback (most recent call last):\n  File \"<kod>\", line 2, in <module>\n"
        "ZeroDivisionError: division by zero\n```\n\n"
        "```python\nprint(1)\n```\n\nOradagi matn.\n\n```output\n2\n```\n\n"
        "```solution\nprint(input())\n```\n\n```stdin\nqiymat\n```\n\n"
        "```solution text\nbu kod emas\n```\n"
    ))
    found = examples.run(examples.extract(path))
    assert [e.stdin for e in found] == [[], ["Ali"], [], [], ["qiymat"]]
    assert "natija mos emas" in examples.problem(found[0])
    assert examples.problem(found[1]) is None
    assert examples.problem(found[2]) is None
    assert found[3].expected is None          # natija bloki koddan keyin bevosita emas — bog'lanmaydi
    assert examples.problem(found[4]) is None and found[4].out == "qiymat\nqiymat\n"


def test_example_checker_reports_unexpected_error(tmp_path):
    found = examples.run(examples.extract(_write(tmp_path, "01-sinov.md", "```python\nprint(x)\n```\n")))
    assert "NameError" in examples.problem(found[0])


# ============================================================================ dars formati
GOOD = "---\ntitle: Sinov darsi\npart: while\nsummary: Qisqa tavsif\nminutes: 5\n---\n\n## Bo'lim\n\nMatn.\n"


def test_parse_lesson_renders_quiz_and_solutions(tmp_path):
    text = GOOD + (
        "\n```quiz\n? `1 + 1` nechaga teng?\n| print(1 + 1)\n|\n| # izoh\n- 1\n+ 2\n> Oddiy qo'shish\n\n"
        "? Ikkinchi savol\n+ ha\n- yo'q\n- bilmayman\n```\n\n"
        "```solution\nprint('<salom>')\n```\n\n```solution text\noddiy matn\n```\n"
    )
    lesson = content.parse_lesson(_write(tmp_path, "07-sinov-darsi.md", text))
    assert (lesson.number, lesson.slug, lesson.title, lesson.part, lesson.minutes) == (7, "sinov-darsi", "Sinov darsi", "while", 5)
    assert lesson.quiz_count == 2
    assert lesson.toc[0]["name"] == "Bo'lim"
    body = lesson.body
    assert body.count('class="quiz-opt"') == 5 and body.count('data-ok="1"') == 2
    assert "<code>1 + 1</code>" in body and "Oddiy qo" in body
    assert "print(1 + 1)\n\n# izoh" in body
    assert "language-python" in body and "print(&#x27;&lt;salom&gt;&#x27;)" in body
    assert "language-text" in body


@pytest.mark.parametrize("name,text,error", [
    ("sinov.md", GOOD, "NN-slug.md"),
    ("01-sinov.md", "title: X\n", "bilan boshlanishi"),
    ("01-sinov.md", "---\ntitle: X\n", "yopilmagan"),
    ("01-sinov.md", GOOD.replace("part: while", "part: nomalum"), "noma'lum bo'lim"),
    ("01-sinov.md", GOOD.replace("summary: Qisqa tavsif\n", ""), "summary"),
    ("01-sinov.md", GOOD.replace("minutes: 5", "minutes: besh"), "butun son"),
    ("01-sinov.md", GOOD + "\n```quiz\n? Savol\n+ a\n+ b\n```\n", "aniq bitta"),
])
def test_parse_lesson_reports_format_errors(tmp_path, name, text, error):
    with pytest.raises(content.LessonFormatError, match=error):
        content.parse_lesson(_write(tmp_path, name, text))


def test_parse_quiz_reads_code_options_and_explanation():
    qs = content.parse_quiz("? Nima chiqadi?\n| x = 1\n|\n| print(x)\n- `0`\n+ `1`\n> Izoh\n\n? Ikkinchi\n+ ha\n- yo'q\n")
    assert len(qs) == 2
    assert qs[0]["code"] == ["x = 1", "", "print(x)"]
    assert qs[0]["options"] == [("`0`", False), ("`1`", True)]
    assert qs[0]["why"] == "Izoh" and qs[1]["why"] == ""


@pytest.mark.parametrize("src,error", [
    ("? S\n- a\n- b", "aniq bitta"),
    ("? S\n+ a\n+ b", "aniq bitta"),
    ("? S\n+ a", "2 tadan"),
    ("+ a\n- b", "savol matni"),
    ("? S\n+ a\n- b\nnimadir", "tushunarsiz qator"),
    ("? S\n+ a\n- b\n? T\n+ c\n- d", "ikkita «\\?»"),
])
def test_parse_quiz_rejects_bad_questions(src, error):
    with pytest.raises(content.LessonFormatError, match=error):
        content.parse_quiz(src)


# ============================================================================ sahifalar
@pytest.fixture
def klass(db):
    return SchoolClass.objects.create(name="7-A")


@pytest.fixture
def student(klass):
    return make_student(klass, "Aziza", "Karimova")


@pytest.fixture
def student_client(client, student):
    session = client.session
    session["student_id"] = student.id
    session.save()
    return client


@pytest.fixture
def teacher_client(client, db):
    client.force_login(User.objects.create_user("ustoz", password="x", first_name="Malika"))
    return client


def _templates(resp):
    return {t.name for t in resp.templates}


def test_lesson_urls():
    assert reverse("lessons:index") == "/darslar/"
    assert reverse("lessons:detail", args=[FIRST]) == f"/darslar/{FIRST}/"
    assert reverse("lessons:complete", args=[FIRST]) == f"/darslar/{FIRST}/tugatdim/"
    assert reverse("lessons:panel") == "/panel/darslar/"


@pytest.mark.django_db
@pytest.mark.parametrize("url", ["/darslar/", f"/darslar/{FIRST}/"])
def test_anonymous_visitor_is_sent_to_student_login(client, url):
    resp = client.get(url)
    assert resp.status_code == 302 and resp.url == f"/hisob/kirish/?next={url}"


@pytest.mark.django_db
def test_anonymous_complete_goes_to_login_and_saves_nothing(client):
    resp = client.post(reverse("lessons:complete", args=[FIRST]))
    assert resp.status_code == 302 and resp.url == "/hisob/kirish/?next=/darslar/"
    assert not LessonProgress.objects.exists()


def test_student_sees_course_map_in_student_shell(student_client):
    resp = student_client.get("/darslar/")
    assert resp.status_code == 200
    assert "student/base.html" in _templates(resp)
    assert (resp.context["total"], resp.context["done"], resp.context["next"].slug) == (22, 0, FIRST)
    html = resp.content.decode()
    for lesson in content.all_lessons():
        assert f'href="{reverse("lessons:detail", args=[lesson.slug])}"' in html
    assert "python.sariq.dev" in html and "w3schools.com/python" in html


def test_opening_a_lesson_records_progress_once(student_client, student):
    url = reverse("lessons:detail", args=[SECOND])
    resp = student_client.get(url)
    assert resp.status_code == 200 and "student/base.html" in _templates(resp)
    html = resp.content.decode()
    assert escape(content.get(SECOND).title) in html
    assert "data-quiz>" in html and 'name="quiz_correct"' in html
    assert f'action="{reverse("lessons:complete", args=[SECOND])}"' in html
    student_client.get(url)
    progress = LessonProgress.objects.get(student=student)
    assert progress.lesson == SECOND and progress.completed_at is None


def test_completing_a_lesson_saves_score_and_opens_next(student_client, student):
    lesson = content.get(FIRST)
    resp = student_client.post(reverse("lessons:complete", args=[FIRST]), {"quiz_correct": "3"})
    assert resp.status_code == 302 and resp.url == reverse("lessons:detail", args=[SECOND])
    progress = LessonProgress.objects.get(student=student, lesson=FIRST)
    assert progress.completed_at is not None
    assert (progress.quiz_correct, progress.quiz_total) == (3, lesson.quiz_count)
    # tabrik keyingi dars sahifasida ko'rinadi
    html = student_client.get(resp.url).content.decode()
    assert "Barakalla!" in html and escape(lesson.title) in html


def test_completing_again_keeps_first_date_and_best_score(student_client, student):
    url = reverse("lessons:complete", args=[FIRST])
    student_client.post(url, {"quiz_correct": "4"}, follow=True)
    first = LessonProgress.objects.get(student=student, lesson=FIRST).completed_at
    resp = student_client.post(url, {"quiz_correct": "1"})
    progress = LessonProgress.objects.get(student=student, lesson=FIRST)
    assert progress.completed_at == first and progress.quiz_correct == 4
    assert not [m for m in get_messages(resp.wsgi_request) if "Barakalla" in str(m)]


@pytest.mark.parametrize("sent,saved", [("999", "max"), ("-5", 0), ("abc", 0), ("", 0), (None, 0)])
def test_quiz_score_is_clamped(student_client, student, sent, saved):
    data = {} if sent is None else {"quiz_correct": sent}
    student_client.post(reverse("lessons:complete", args=[FIRST]), data)
    progress = LessonProgress.objects.get(student=student, lesson=FIRST)
    assert progress.quiz_correct == (content.get(FIRST).quiz_count if saved == "max" else saved)


def test_last_lesson_returns_to_course_map(student_client):
    resp = student_client.post(reverse("lessons:complete", args=[LAST]))
    assert resp.status_code == 302 and resp.url == reverse("lessons:index")


def test_complete_accepts_only_post(student_client):
    assert student_client.get(reverse("lessons:complete", args=[FIRST])).status_code == 405


def test_unknown_lesson_is_404(student_client):
    assert student_client.get("/darslar/bunday-dars-yoq/").status_code == 404
    assert student_client.post("/darslar/bunday-dars-yoq/tugatdim/").status_code == 404
    assert not LessonProgress.objects.exists()


def test_continue_points_to_last_opened_unfinished_lesson(student_client, student):
    assert summary_for(student)["next"].slug == FIRST
    student_client.post(reverse("lessons:complete", args=[FIRST]))
    summary = summary_for(student)
    assert (summary["done"], summary["pct"], summary["next"].slug) == (1, round(100 / 22), SECOND)
    student_client.get(reverse("lessons:detail", args=["funksiyalar"]))
    assert summary_for(student)["next"].slug == "funksiyalar"
    resp = student_client.get("/darslar/")
    assert resp.context["done"] == 1 and resp.context["next"].slug == "funksiyalar"


def test_student_home_and_menu_lead_to_lessons(student_client):
    html = student_client.get("/").content.decode()
    assert "Python darslari" in html
    assert f'href="{reverse("lessons:detail", args=[FIRST])}"' in html
    assert 'href="/darslar/"' in html


# ============================================================================ o'qituvchi
def test_teacher_previews_lessons_in_teacher_shell_without_progress(teacher_client):
    resp = teacher_client.get("/darslar/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    assert resp.context["as_teacher"] is True
    resp = teacher_client.get(reverse("lessons:detail", args=[FIRST]))
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    html = resp.content.decode()
    assert 'name="quiz_correct"' not in html and 'href="/panel/darslar/"' in html
    resp = teacher_client.post(reverse("lessons:complete", args=[FIRST]), {"quiz_correct": "2"})
    assert resp.url == reverse("lessons:detail", args=[FIRST])
    assert not LessonProgress.objects.exists()


def test_panel_is_for_teachers_only(client, student):
    resp = client.get("/panel/darslar/")
    assert resp.status_code == 302 and resp.url.startswith("/accounts/login/")
    session = client.session
    session["student_id"] = student.id
    session.save()
    resp = client.get("/panel/darslar/")
    assert resp.status_code == 302 and resp.url.startswith("/accounts/login/")


def test_panel_shows_progress_by_class(teacher_client, klass):
    other = SchoolClass.objects.create(name="8-B")
    aziza, bobur = make_student(klass, "Aziza", "Karimova"), make_student(klass, "Bobur", "Aliyev")
    dilnoza = make_student(other, "Dilnoza", "Rahimova")
    total = content.get(FIRST).quiz_count
    now = timezone.now()
    done = LessonProgress.objects.create(student=aziza, lesson=FIRST, completed_at=now, quiz_correct=total, quiz_total=total)
    LessonProgress.objects.filter(pk=done.pk).update(seen_at=now - timedelta(hours=1))
    LessonProgress.objects.create(student=aziza, lesson=SECOND)
    LessonProgress.objects.create(student=dilnoza, lesson=FIRST, completed_at=now, quiz_correct=0, quiz_total=total)

    resp = teacher_client.get("/panel/darslar/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    rows = {r["s"].first_name: r for r in resp.context["table"]}
    assert set(rows) == {"Aziza", "Dilnoza"}                       # barcha sinflar: faqat boshlaganlar
    assert (rows["Aziza"]["done"], rows["Aziza"]["quiz"], rows["Aziza"]["last"].slug) == (1, 100, SECOND)
    assert rows["Dilnoza"]["quiz"] == 0
    tiles = resp.context["tiles"]
    assert (tiles["lessons"], tiles["active"], tiles["completed"], tiles["quiz"]) == (22, 2, 2, 50)
    assert 'href="/panel/darslar/"' in resp.content.decode()          # yon menyudagi bo'lim

    resp = teacher_client.get(f"/panel/darslar/?sinf={klass.id}")
    rows = {r["s"].first_name: r for r in resp.context["table"]}
    assert set(rows) == {"Aziza", "Bobur"}                         # sinf tanlansa — boshlamaganlar ham
    assert (rows["Bobur"]["done"], rows["Bobur"]["quiz"]) == (0, None)
    first_row = next(r for r in resp.context["lesson_rows"] if r["l"].slug == FIRST)
    assert (first_row["n"], first_row["pct"]) == (1, 50)
