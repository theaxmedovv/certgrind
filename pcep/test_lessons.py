"""PCEP darsliklari: fayllar (o'zbekcha + inglizcha), kod misollari va savollar javobi, o'quvchi va o'qituvchi sahifalari."""
import re

import pytest
from django.contrib.auth.models import User
from django.contrib.messages import get_messages
from django.utils.html import escape

from lessons import examples
from lessons.content import BLOCK_RE, LessonFormatError, parse_quiz
from pcep import lessons as content
from pcep.models import PcepLessonOpen, PcepModule, PcepQuestion
from pcep.services import SECTION_NAMES
from questions.models import SchoolClass
from students.factories import make_student

FILES = sorted(content.CONTENT_DIR.glob("*/*.md"))
NAMES = sorted({p.name for p in FILES})
SHOWN = re.compile(r"^```(python|py|output)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
LESSONS = content.all_lessons()
FIRST = LESSONS[0]


def _text(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def _quiz(path):
    return [q for m in BLOCK_RE.finditer(_text(path)) if m.group(1) == "quiz" for q in parse_quiz(m.group(3))]


# ============================================================================ fayllar
def test_lessons_cover_every_exam_section_in_order():
    assert [x.number for x in LESSONS] == list(range(1, len(LESSONS) + 1))
    assert FIRST.section == content.INTRO and FIRST.module is None
    order = [tuple(map(int, x.section.split("."))) for x in LESSONS[1:]]
    assert order == sorted(order)
    assert {x.section for x in LESSONS[1:]} == set(SECTION_NAMES)          # har bir imtihon bo'limiga darslik bor


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda x: x.slug)
def test_every_lesson_is_complete_in_both_languages(lesson):
    for v, quiz_title in ((lesson.uz, "Imtihon uslubidagi savollar"), (lesson.en, "Exam-style questions")):
        assert v.title and v.summary and lesson.minutes > 0
        assert len(v.toc) >= 4
        assert v.quiz_count >= 4 and v.body.count("data-quiz>") == 1 and quiz_title in v.body
        assert "LESSONBLOCK" not in v.body
    assert lesson.uz.title != lesson.en.title


@pytest.mark.parametrize("name", NAMES)
def test_both_languages_show_the_same_code_and_the_same_answers(name):
    uz, en = content.CONTENT_DIR / "uz" / name, content.CONTENT_DIR / "en" / name
    assert SHOWN.findall(_text(uz)) == SHOWN.findall(_text(en))
    qu, qe = _quiz(uz), _quiz(en)
    assert [q["code"] for q in qu] == [q["code"] for q in qe]
    assert [[ok for _, ok in q["options"]] for q in qu] == [[ok for _, ok in q["options"]] for q in qe]
    ticks = [[re.findall(r"`[^`]+`", t) for t, _ in q["options"]] for q in qu]   # variantlardagi kod bir xil
    assert ticks == [[re.findall(r"`[^`]+`", t) for t, _ in q["options"]] for q in qe]


# ============================================================================ kod misollari va savollar javobi
@pytest.mark.parametrize("path", FILES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_code_examples_run_and_match_shown_output(path):
    """Har bir ```python bloki haqiqiy Python'da ishlaydi; ```output bo'lsa — natija aynan shunday."""
    found = examples.run(examples.extract(path))
    assert found
    problems = [p for p in map(examples.problem, found) if p]
    assert not problems, "\n\n".join(problems)


OUTPUT_QUESTION = re.compile(r"nima(?:ni)? chiqaradi|output", re.I)
ERROR_ANSWER = re.compile(r"xato|raises", re.I)
TICKED = re.compile(r"`([^`]+)`")


def _answer_matches(answer, out, err):
    """To'g'ri variant: `qiymat` (butun natija) · `a` va `b` (har biri alohida qator) · `XError` xatosi / raises `XError`."""
    name = re.search(r"`(\w+(?:Error|Exception))`", answer)
    if name and ERROR_ANSWER.search(answer):
        return bool(err) and err[-1].startswith(name.group(1))
    if err:
        return False
    parts = TICKED.findall(answer)
    if len(parts) == 1:
        return "\n".join(out).strip() == parts[0]
    return [x.strip() for x in out] == parts


def test_quiz_answers_match_real_output():
    """«Bu kod nimani chiqaradi?» savollarining to'g'ri javobi — kodning haqiqiy natijasi (ikkala tilda)."""
    items = [(p, q) for p in FILES for q in _quiz(p) if q["code"] and OUTPUT_QUESTION.search(q["text"])]
    assert len(items) >= 2 * len(NAMES)
    runs = examples.run([examples.Example(p.name, 0, "\n".join(q["code"])) for p, q in items])
    wrong = []
    for (path, q), ex in zip(items, runs):
        answer = next(text for text, ok in q["options"] if ok)
        out = [x.rstrip() for x in ex.out.rstrip("\n").split("\n")] if ex.out.strip() else []
        err = ex.err.strip().splitlines()
        if not _answer_matches(answer, out, err):
            wrong.append(f"{path.parent.name}/{path.name}: {q['text']}\n  javob: {answer}\n  natija: {ex.out!r} {err[-1:]}")
    assert not wrong, "\n".join(wrong)


def test_answer_checker_understands_values_lines_and_errors():
    assert _answer_matches("`3 6`", ["3 6"], [])
    assert _answer_matches("`1` va `2`", ["1", "2"], []) and not _answer_matches("`1` va `2`", ["1 2"], [])
    assert _answer_matches("`ZeroDivisionError` xatosi", [], ["ZeroDivisionError: division by zero"])
    assert _answer_matches("The code raises `TypeError`", [], ["TypeError: x"])
    assert not _answer_matches("`5`", ["5"], ["ValueError: x"])


# ============================================================================ fayl formati
def _lesson_dir(tmp_path, monkeypatch, files):
    for rel, text in files.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    monkeypatch.setattr(content, "CONTENT_DIR", tmp_path)


def _md(section="1.1", minutes=5, title="Sarlavha"):
    return f"---\ntitle: {title}\nsection: {section}\nsummary: Qisqa\nminutes: {minutes}\n---\n\n## Bo'lim\n\nMatn.\n"


@pytest.mark.parametrize("files,error", [
    ({"uz/01-a.md": _md()}, "o'zbekcha va inglizcha fayli"),
    ({"uz/01-a.md": _md("9.9"), "en/01-a.md": _md("9.9")}, "noma'lum bo'lim"),
    ({"uz/01-a.md": _md(minutes=5), "en/01-a.md": _md(minutes=7)}, "bir xil bo'lsin"),
    ({"uz/02-a.md": _md(), "en/02-a.md": _md()}, "ketma-ket"),
    ({"uz/1-a.md": _md(), "en/1-a.md": _md()}, "NN-slug.md"),
])
def test_lesson_files_are_validated(tmp_path, monkeypatch, files, error):
    _lesson_dir(tmp_path, monkeypatch, files)
    with pytest.raises(LessonFormatError, match=error):
        content.all_lessons()


def test_english_version_gets_english_block_labels(tmp_path, monkeypatch):
    quiz = "```quiz\n? Savol?\n- a\n+ b\n```\n\n```solution\nprint(1)\n```\n"
    _lesson_dir(tmp_path, monkeypatch, {"uz/01-a.md": _md() + quiz, "en/01-a.md": _md(title="Title") + quiz})
    lesson = content.get("a")
    assert "Imtihon uslubidagi savollar" in lesson.uz.body and "1 ta savol" in lesson.uz.body and "Yechimni ko'rish" in lesson.uz.body
    assert "Exam-style questions" in lesson.en.body and "1 questions" in lesson.en.body and "Show solution" in lesson.en.body


# ============================================================================ sahifalar
@pytest.fixture
def student_client(client, db):
    session = client.session
    session["student_id"] = make_student(SchoolClass.objects.create(name="7-A"), "Aziza", "Karimova").id
    session.save()
    return client


@pytest.fixture
def teacher(db):
    return User.objects.create_user("ustoz", password="x")


@pytest.fixture
def teacher_client(client, teacher):
    client.force_login(teacher)
    return client


def flash(r):
    return [str(m) for m in get_messages(r.wsgi_request)]


def lesson_url(lesson, til=""):
    return f"/pcep/darsliklar/{lesson.slug}/" + (f"?til={til}" if til else "")


def test_student_sees_only_the_lessons_the_teacher_opened(student_client):
    html = student_client.get("/pcep/darsliklar/").content.decode()
    assert "Hozircha ochiq darslik yo'q" in html and FIRST.uz.title not in html
    r = student_client.get(lesson_url(FIRST))
    assert r.status_code == 302 and r.url == "/pcep/darsliklar/" and "hali ochilmagan" in flash(r)[0]
    PcepLessonOpen.objects.create(lesson=LESSONS[1].slug)
    html = student_client.get("/pcep/darsliklar/").content.decode()
    assert LESSONS[1].uz.title in html and FIRST.uz.title not in html and "Yopiq" not in html
    r = student_client.get(lesson_url(LESSONS[1]))
    assert r.status_code == 200 and r.context["v"] == LESSONS[1].uz and r.context["prev"] is None
    assert "student/base.html" in {t.name for t in r.templates}


def test_navigation_between_open_lessons_skips_closed_ones(student_client):
    a, c = LESSONS[0], LESSONS[2]
    PcepLessonOpen.objects.bulk_create([PcepLessonOpen(lesson=a.slug), PcepLessonOpen(lesson=c.slug)])
    r = student_client.get(lesson_url(a))
    assert r.context["next"] == c and r.context["prev"] is None
    assert student_client.get(lesson_url(c)).context["prev"] == a


def test_language_is_chosen_per_visit_and_remembered(student_client):
    PcepLessonOpen.objects.create(lesson=FIRST.slug)
    r = student_client.get(lesson_url(FIRST, "en"))
    html = r.content.decode()
    assert r.context["v"] == FIRST.en and 'class="lesson-body" lang="en"' in html and "In this lesson" in html
    assert student_client.get(lesson_url(FIRST)).context["lang"] == "en"                  # sessiyada eslab qolindi
    assert FIRST.en.title in student_client.get("/pcep/darsliklar/").content.decode()
    assert student_client.get(lesson_url(FIRST, "fr")).context["lang"] == "en"             # noma'lum til e'tiborsiz
    r = student_client.get(lesson_url(FIRST, "uz"))
    assert r.context["lang"] == "uz" and "Bu darslikda" in r.content.decode()


def test_unknown_lesson_is_404(teacher_client):
    assert teacher_client.get("/pcep/darsliklar/bunday-darslik-yoq/").status_code == 404


def test_anonymous_visitor_is_sent_to_student_login(client, db):
    for url in ("/pcep/darsliklar/", lesson_url(FIRST)):
        r = client.get(url)
        assert r.status_code == 302 and "/kirish/" in r.url


def test_teacher_sees_every_lesson_with_its_state_and_a_banner(teacher_client):
    PcepLessonOpen.objects.create(lesson=FIRST.slug)
    r = teacher_client.get("/pcep/darsliklar/")
    html = r.content.decode()
    assert all(escape(x.uz.title) in html for x in LESSONS) and "Ochiq" in html and "Yopiq" in html
    assert "teacher/base.html" in {t.name for t in r.templates}
    html = teacher_client.get(lesson_url(LESSONS[1])).content.decode()
    assert "hali yopiq" in html and "O'quvchilarga ochish" in html


def set_state(client, holat, **kw):
    return client.post("/panel/pcep/darsliklar/holat/", {"holat": holat, **kw})


def opened():
    return set(PcepLessonOpen.objects.values_list("lesson", flat=True))


def test_teacher_opens_and_closes_any_lessons(teacher_client, teacher):
    page = teacher_client.get("/panel/pcep/darsliklar/").content.decode()
    assert f"0</span> / <span class=\"num\">{len(LESSONS)}" in page and 'href="/panel/pcep/darsliklar/"' in page
    pick = [LESSONS[1].slug, LESSONS[-1].slug]                     # ixtiyoriy, ketma-ket bo'lmagan darsliklar
    r = set_state(teacher_client, "och", darslik=pick)
    assert r.status_code == 302 and r.url == "/panel/pcep/darsliklar/" and "2 ta darslik ochildi." in flash(r)
    assert opened() == set(pick) and PcepLessonOpen.objects.get(lesson=pick[0]).opened_by == teacher
    set_state(teacher_client, "och", darslik=pick[0])                # qayta ochish — takror qator yo'q
    assert PcepLessonOpen.objects.count() == 2
    r = set_state(teacher_client, "yop", darslik=pick[0], next="darslik")
    assert r.url == lesson_url(LESSONS[1]) and f"«{LESSONS[1].uz.title}» darsligi yopildi." in flash(r)
    assert opened() == {pick[1]}


def test_teacher_opens_a_whole_module_or_everything(teacher_client):
    set_state(teacher_client, "och", guruh="1")
    assert opened() == {x.slug for x in LESSONS if x.module == 1}
    set_state(teacher_client, "och", hammasi="1")
    assert opened() == {x.slug for x in LESSONS}
    set_state(teacher_client, "yop", guruh="kirish")
    assert FIRST.slug not in opened() and len(opened()) == len(LESSONS) - 1
    set_state(teacher_client, "yop", hammasi="1")
    assert opened() == set()


@pytest.mark.parametrize("data", [{"holat": "och"}, {"holat": "och", "darslik": "yoq"}, {"holat": "boshqa", "hammasi": "1"},
                                  {"holat": "och", "guruh": "9"}])
def test_bad_requests_change_nothing(teacher_client, data):
    r = teacher_client.post("/panel/pcep/darsliklar/holat/", data)
    assert r.status_code == 302 and "Qaysi darslikni" in flash(r)[0] and opened() == set()


def test_only_teachers_manage_lessons(client, student_client):
    assert student_client.get("/panel/pcep/darsliklar/").status_code == 302
    r = set_state(student_client, "och", hammasi="1")
    assert r.status_code == 302 and opened() == set()
    assert student_client.get("/panel/pcep/darsliklar/holat/").status_code == 302


def test_state_change_needs_post(teacher_client):
    assert teacher_client.get("/panel/pcep/darsliklar/holat/").status_code == 405


def test_pcep_home_links_to_lessons_only_when_some_are_open(student_client):
    assert "PCEP darsliklari" not in student_client.get("/pcep/").content.decode()
    PcepLessonOpen.objects.create(lesson=FIRST.slug)
    html = student_client.get("/pcep/").content.decode()
    assert "PCEP darsliklari" in html and "1 ta darslik" in html and 'href="/pcep/darsliklar/"' in html


def test_teacher_tab_and_home_card(teacher_client):
    html = teacher_client.get("/panel/pcep/modullar/").content.decode()
    assert 'href="/panel/pcep/darsliklar/"' in html and "Darsliklar" in html
    html = teacher_client.get("/pcep/").content.decode()
    assert f"{len(LESSONS)} ta darslik · o'quvchilarga ochiq: 0 ta" in html


def test_module_test_button_appears_when_the_module_has_questions(student_client):
    lesson = next(x for x in LESSONS if x.module == 2)
    PcepLessonOpen.objects.create(lesson=lesson.slug)
    assert "/pcep/start/2/" not in student_client.get(lesson_url(lesson)).content.decode()
    m = PcepModule.objects.create(number=2, title="Control Flow", exam_weight=29)
    PcepQuestion.objects.create(bank="module", module=m, text="Savol?", question_type="single", fingerprint="fp-1")
    html = student_client.get(lesson_url(lesson)).content.decode()
    assert 'action="/pcep/start/2/"' in html and 'name="size" value="10"' in html
