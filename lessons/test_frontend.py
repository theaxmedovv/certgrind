"""Frontend (HTML va CSS) darslari: dars fayllari, misollar to'g'riligi, sahifalar, o'quvchi jarayoni va o'qituvchi paneli."""
import re
from html.parser import HTMLParser

import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.html import escape

from questions.models import SchoolClass
from students.factories import make_student

from . import content
from .models import LessonProgress
from .views import summary_for

FE = content.FRONTEND
LESSONS = FE.all_lessons()
FILES = sorted(FE.files())
FIRST, SECOND, LAST = LESSONS[0].slug, LESSONS[1].slug, LESSONS[-1].slug
HTML_PARTS = ("html-asoslari", "html-tuzilma")


# ============================================================================ dars fayllari
def test_course_covers_html_and_css_in_order():
    assert [x.number for x in LESSONS] == list(range(1, len(LESSONS) + 1))
    assert len(LESSONS) >= 18
    assert [g[0] for g in FE.grouped()] == [p[0] for p in content.FRONTEND_PARTS]   # bo'limlar kurs tartibida
    parts = [x.part for x in LESSONS]
    html_n = sum(1 for p in parts if p in HTML_PARTS)
    assert html_n >= 8 and len(LESSONS) - html_n >= 9                              # HTML ham, CSS ham to'liq
    assert parts == sorted(parts, key=[p[0] for p in content.FRONTEND_PARTS].index)  # HTML darslari CSS dan oldin
    titles = " ".join(x.title.lower() for x in LESSONS)
    for topic in ("havola", "rasm", "ro'yxat", "jadval", "forma", "semantik", "selektor", "box model",
                  "flexbox", "grid", "moslashuvchan", "animatsiya", "loyiha"):
        assert topic in titles, topic


def test_slugs_do_not_clash_with_python_lessons():
    assert not {x.slug for x in LESSONS} & {x.slug for x in content.all_lessons()}


def _section(body, section_id):
    """Dars HTML'idagi bitta <h2> bo'limi (keyingi <h2> gacha)."""
    m = re.search(rf'<h2 id="{section_id}">.*?</h2>(.*?)(?=<h2 |\Z)', body, re.S)
    assert m, f"«{section_id}» bo'limi yo'q"
    return m.group(1)


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda x: x.slug)
def test_every_lesson_has_rules_examples_steps_quiz_and_graded_tasks(lesson):
    assert lesson.title and lesson.summary and lesson.minutes > 0
    sections = [t["name"] for t in lesson.toc]
    assert sections[0] == "Qoidalar" and sections[-1] == "Topshiriqlar"
    assert sections[-3:-1] == ["Nima qilish kerak", "O'zingizni tekshiring"]
    assert len(sections) >= 6                                       # qoidalardan keyin kamida 2 ta mavzu bo'limi
    rules = _section(lesson.body, "qoidalar")
    assert rules.count("<li>") >= 5
    assert _section(lesson.body, "nima-qilish-kerak").count("<li>") >= 4

    # kod misollari: jonli HTML (natija oynasi bilan); yechimlardan tashqari kamida 3 ta
    assert lesson.body.count('<code class="language-html">') - lesson.body.count('class="solution"') >= 3
    # test
    assert lesson.quiz_count >= 5 and lesson.body.count("data-quiz>") == 1
    # topshiriqlar: aniq 2 ta oson, 2 ta o'rtacha, 1 ta qiyin — har biri yechimi bilan
    assert tuple(level for level, _ in lesson.tasks) == content.TASK_PLAN
    assert all(title for _, title in lesson.tasks)
    tasks = _section(lesson.body, "topshiriqlar")
    assert tasks.count('class="task-level oson">Oson<') == 2
    assert tasks.count('class="task-level ortacha">O\'rtacha<') == 2
    assert tasks.count('class="task-level qiyin">Qiyin<') == 1
    assert tasks.count('class="solution"') == 5
    assert "LESSONBLOCK" not in lesson.body


# ============================================================================ misollar to'g'riligi
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
HTML_BLOCK = re.compile(r"^```(html|solution html)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
CSS_BLOCK = re.compile(r"^```css[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
MARKED_BROKEN = re.compile(r"<!--((?!-->).)*\bxato", re.S | re.I)   # «<!-- Bu kodda xato bor -->» — atayin xato misol


class TagChecker(HTMLParser):
    """Teglar to'g'ri yopilgani, rasmlarda alt borligi va <style> ichidagi qavslar."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.problems, self.css = [], [], []

    def _check(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if tag == "img" and not attrs.get("alt") and "alt" not in attrs:
            self.problems.append(f"{line}-qator: <img> da alt yo'q")
        if tag == "script" or any(k.startswith("on") for k in attrs):
            self.problems.append(f"{line}-qator: JavaScript (natija oynasida skriptlar ishlamaydi)")

    def handle_starttag(self, tag, attrs):
        self._check(tag, attrs)
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        self._check(tag, attrs)

    def handle_endtag(self, tag):
        line = self.getpos()[0]
        if tag in VOID:
            self.problems.append(f"{line}-qator: </{tag}> — bo'sh elementning yopiluvchi tegi bo'lmaydi")
        elif not self.stack or self.stack[-1][0] != tag:
            opened = f"<{self.stack[-1][0]}> ({self.stack[-1][1]}-qator)" if self.stack else "hech narsa"
            self.problems.append(f"{line}-qator: </{tag}> kutilmagan, ochiq: {opened}")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] == "style":
            self.css.append(data)


def html_problems(src):
    checker = TagChecker()
    checker.feed(src)
    checker.close()
    problems = checker.problems + [f"<{tag}> ({line}-qator) yopilmagan" for tag, line in checker.stack]
    css = "".join(checker.css)
    if css.count("{") != css.count("}"):
        problems.append("<style> ichida { va } soni teng emas")
    return problems


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_html_examples_and_solutions_are_well_formed(path):
    """Har bir ```html misoli va HTML yechim: teglar yopilgan, rasmlarda alt bor, CSS qavslari juft.
    Atayin xato ko'rsatilgan misollar «<!-- ... xato ... -->» izohi bilan belgilanadi va tekshirilmaydi."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    blocks = list(HTML_BLOCK.finditer(text))
    assert blocks
    problems = []
    for m in blocks:
        if MARKED_BROKEN.search(m.group(2)):
            continue
        line = text.count("\n", 0, m.start()) + 1
        problems += [f"{path.name}:{line}: {p}" for p in html_problems(m.group(2))]
    for m in CSS_BLOCK.finditer(text):
        if m.group(1).count("{") != m.group(1).count("}"):
            problems.append(f"{path.name}:{text.count(chr(10), 0, m.start()) + 1}: ```css blokida {{ va }} soni teng emas")
    assert not problems, "\n".join(problems)


def test_example_checker_finds_unclosed_tags_and_missing_alt():
    assert html_problems("<h1>Salom</h1><p>Matn<br></p><img src='a.png' alt=''>") == []
    assert html_problems("<style>p { color: red; }</style><p>x</p>") == []
    problems = html_problems("<h1>Salom<p>Matn</p><img src='a.png'><br></br><style>p { color: red; </style>")
    assert any("alt yo'q" in p for p in problems)
    assert any("</br>" in p for p in problems)
    assert any("<h1>" in p and "yopilmagan" in p for p in problems)
    assert any("{ va }" in p for p in problems)
    assert MARKED_BROKEN.search("<!-- Bu kodda xato bor -->") and not MARKED_BROKEN.search("<!-- izoh --> xato")


# ============================================================================ dars formati
TASKS_OK = "".join(f"\n### {i}. Topshiriq · {w}\n\nMatn.\n\n```solution html\n<p>{i}</p>\n```\n"
                   for i, w in enumerate(["Oson", "Oson", "O'rtacha", "O'rtacha", "Qiyin"], 1))
GOOD = "---\ntitle: Sinov\npart: css-asoslari\nsummary: Qisqa\nminutes: 5\n---\n\n## Qoidalar\n\n1. Bitta\n\n## Topshiriqlar\n"


def test_task_headings_get_level_badges(tmp_path):
    path = tmp_path / "03-sinov.md"
    path.write_text(GOOD + TASKS_OK, encoding="utf-8")
    lesson = FE.parse_lesson(path)
    assert (lesson.course, lesson.number, lesson.slug, lesson.part_title) == ("frontend", 3, "sinov", "CSS asoslari")
    assert lesson.tasks == tuple((lvl, "Topshiriq") for lvl in content.TASK_PLAN)
    assert '1. Topshiriq <span class="task-level oson">Oson</span></h3>' in lesson.body
    assert '5. Topshiriq <span class="task-level qiyin">Qiyin</span></h3>' in lesson.body
    assert lesson.body.count('<code class="language-html">') == 5


@pytest.mark.parametrize("levels", [
    [],                                                    # topshiriq yo'q
    ["Oson", "Oson", "O'rtacha", "Qiyin"],                 # bittasi kam
    ["Oson", "O'rtacha", "Oson", "O'rtacha", "Qiyin"],     # tartib buzilgan
    ["Oson", "Oson", "O'rtacha", "O'rtacha", "Qiyin", "Qiyin"],
])
def test_wrong_task_plan_is_rejected(tmp_path, levels):
    path = tmp_path / "01-sinov.md"
    path.write_text(GOOD + "".join(f"\n### {i}. T · {w}\n" for i, w in enumerate(levels, 1)), encoding="utf-8")
    with pytest.raises(content.LessonFormatError, match="2 ta «Oson»"):
        FE.parse_lesson(path)


def test_each_course_has_its_own_parts_and_python_needs_no_tasks(tmp_path):
    path = tmp_path / "01-sinov.md"
    path.write_text(GOOD.replace("css-asoslari", "while"), encoding="utf-8")
    assert content.parse_lesson(path).tasks == ()                  # Python darsida topshiriq talabi yo'q
    with pytest.raises(content.LessonFormatError, match="noma'lum bo'lim"):
        FE.parse_lesson(path)                                      # «while» — Python bo'limi
    path.write_text(GOOD, encoding="utf-8")
    with pytest.raises(content.LessonFormatError, match="noma'lum bo'lim"):
        content.parse_lesson(path)                                 # «css-asoslari» — Frontend bo'limi


def test_frontend_quiz_code_is_marked_as_html():
    body = next(x.body for x in LESSONS if 'class="quiz-code"' in x.body)
    assert '<pre class="quiz-code"><code class="language-htm">' in body


def test_long_inline_code_may_wrap_on_phones():
    # qisqa `kod` bo'linmaydi; uzun parcha «long» bo'ladi (CSS'da qatorga bo'linadi), kod bloklariga tegilmaydi
    out = content.mark_long_code(
        '<p><code>&lt;h1&gt;</code> va <code>&lt;img src="rasm.jpg" alt="Mushuk"&gt;</code></p>'
        '<pre><code>juda uzun kod bloki, unga klass berilmaydi, chunki u aylantiriladi</code></pre>')
    assert '<code>&lt;h1&gt;</code>' in out
    assert '<code class="long">&lt;img src="rasm.jpg" alt="Mushuk"&gt;</code>' in out
    assert '<pre><code>juda uzun' in out
    body = FE.get("rasmlar-va-media").body
    assert '<code class="long">&lt;img src=' in body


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


def test_frontend_urls():
    assert reverse("lessons:frontend_index") == "/frontend/"
    assert reverse("lessons:frontend_detail", args=[FIRST]) == f"/frontend/{FIRST}/"
    assert reverse("lessons:frontend_complete", args=[FIRST]) == f"/frontend/{FIRST}/tugatdim/"
    assert reverse("lessons:frontend_panel") == "/panel/frontend/"


@pytest.mark.django_db
@pytest.mark.parametrize("url", ["/frontend/", f"/frontend/{FIRST}/"])
def test_anonymous_visitor_is_sent_to_student_login(client, url):
    resp = client.get(url)
    assert resp.status_code == 302 and resp.url == f"/hisob/kirish/?next={url}"


@pytest.mark.django_db
def test_anonymous_complete_goes_to_login_and_saves_nothing(client):
    resp = client.post(reverse("lessons:frontend_complete", args=[FIRST]))
    assert resp.status_code == 302 and resp.url == "/hisob/kirish/?next=/frontend/"
    assert not LessonProgress.objects.exists()


def test_student_sees_frontend_course_map(student_client):
    resp = student_client.get("/frontend/")
    assert resp.status_code == 200 and "student/base.html" in _templates(resp)
    assert resp.context["course"] is FE
    assert (resp.context["total"], resp.context["done"], resp.context["next"].slug) == (len(LESSONS), 0, FIRST)
    assert resp.context["tasks"] == 5 * len(LESSONS)
    html = resp.content.decode()
    for lesson in LESSONS:
        assert f'href="{reverse("lessons:frontend_detail", args=[lesson.slug])}"' in html
    for _, title, _ in content.FRONTEND_PARTS:
        assert escape(title) in html
    assert "developer.mozilla.org" in html and "w3schools.com/css" in html
    # kurslar almashtirgichi: Python va Frontend
    assert 'href="/darslar/"' in html and 'href="/frontend/" class="on" aria-current="page"' in html


def test_python_course_map_links_to_frontend(student_client):
    html = student_client.get("/darslar/").content.decode()
    assert 'href="/frontend/"' in html and 'href="/darslar/" class="on" aria-current="page"' in html


def test_opening_a_lesson_shows_examples_tasks_and_records_progress(student_client, student):
    lesson = FE.get(SECOND)
    url = reverse("lessons:frontend_detail", args=[SECOND])
    resp = student_client.get(url)
    assert resp.status_code == 200 and "student/base.html" in _templates(resp)
    html = resp.content.decode()
    assert escape(lesson.title) in html
    assert '<code class="language-html">' in html and "data-quiz>" in html
    assert html.count('class="task-level ') == 5 and "5 ta topshiriq" in html
    assert f'action="{reverse("lessons:frontend_complete", args=[SECOND])}"' in html
    assert f'href="{reverse("lessons:frontend_index")}"' in html
    assert "/static/js/lessons.js" in html
    student_client.get(url)
    progress = LessonProgress.objects.get(student=student)
    assert (progress.course, progress.lesson, progress.completed_at) == ("frontend", SECOND, None)


def test_completing_a_lesson_saves_score_and_opens_next(student_client, student):
    lesson = FE.get(FIRST)
    resp = student_client.post(reverse("lessons:frontend_complete", args=[FIRST]), {"quiz_correct": "4"})
    assert resp.status_code == 302 and resp.url == reverse("lessons:frontend_detail", args=[SECOND])
    progress = LessonProgress.objects.get(student=student, course="frontend", lesson=FIRST)
    assert progress.completed_at is not None
    assert (progress.quiz_correct, progress.quiz_total) == (4, lesson.quiz_count)
    html = student_client.get(resp.url).content.decode()
    assert "Barakalla!" in html and escape(lesson.title) in html


def test_last_lesson_returns_to_frontend_map(student_client):
    resp = student_client.post(reverse("lessons:frontend_complete", args=[LAST]))
    assert resp.status_code == 302 and resp.url == "/frontend/"


def test_courses_keep_separate_progress(student_client, student):
    student_client.post(reverse("lessons:frontend_complete", args=[FIRST]))
    assert summary_for(student, "frontend")["done"] == 1
    assert summary_for(student)["done"] == 0 and summary_for(student)["next"].slug == content.all_lessons()[0].slug
    student_client.post(reverse("lessons:complete", args=[content.all_lessons()[0].slug]))
    assert (summary_for(student)["done"], summary_for(student, "frontend")["done"]) == (1, 1)
    resp = student_client.get("/frontend/")
    assert resp.context["done"] == 1 and resp.context["next"].slug == SECOND
    # Python sahifasidagi «jami tugatilgan» faqat Python darslarini sanaydi
    resp = student_client.get(reverse("lessons:detail", args=[content.all_lessons()[1].slug]))
    assert resp.context["done_count"] == 1


def test_unknown_or_python_slug_is_404_in_frontend(student_client):
    assert student_client.get("/frontend/bunday-dars-yoq/").status_code == 404
    python_slug = content.all_lessons()[0].slug
    assert student_client.get(f"/frontend/{python_slug}/").status_code == 404
    assert student_client.post(f"/frontend/{python_slug}/tugatdim/").status_code == 404
    assert student_client.get(f"/darslar/{FIRST}/").status_code == 404
    assert not LessonProgress.objects.exists()


def test_complete_accepts_only_post(student_client):
    assert student_client.get(reverse("lessons:frontend_complete", args=[FIRST])).status_code == 405


def test_student_home_has_frontend_card(student_client, student):
    html = student_client.get("/").content.decode()
    assert "Frontend darslari" in html and "Python darslari" in html
    assert f'href="{reverse("lessons:frontend_detail", args=[FIRST])}"' in html
    student_client.get(reverse("lessons:frontend_detail", args=[SECOND]))
    html = student_client.get("/").content.decode()
    assert f'href="{reverse("lessons:frontend_detail", args=[SECOND])}"' in html   # davom ettirish


# ============================================================================ o'qituvchi
def test_teacher_previews_frontend_without_progress(teacher_client):
    resp = teacher_client.get("/frontend/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    assert 'href="/panel/frontend/"' in resp.content.decode()
    resp = teacher_client.get(reverse("lessons:frontend_detail", args=[FIRST]))
    assert resp.status_code == 200 and 'name="quiz_correct"' not in resp.content.decode()
    resp = teacher_client.post(reverse("lessons:frontend_complete", args=[FIRST]))
    assert resp.url == reverse("lessons:frontend_detail", args=[FIRST])
    assert not LessonProgress.objects.exists()


def test_frontend_panel_counts_only_frontend_progress(teacher_client, klass):
    aziza, bobur = make_student(klass, "Aziza", "Karimova"), make_student(klass, "Bobur", "Aliyev")
    total = FE.get(FIRST).quiz_count
    LessonProgress.objects.create(student=aziza, course="frontend", lesson=FIRST, quiz_correct=total, quiz_total=total,
                                  completed_at="2026-12-01T10:00:00Z")
    LessonProgress.objects.create(student=bobur, course="python", lesson=content.all_lessons()[0].slug,
                                  completed_at="2026-12-01T10:00:00Z")
    resp = teacher_client.get("/panel/frontend/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    rows = {r["s"].first_name: r for r in resp.context["table"]}
    assert set(rows) == {"Aziza"}
    assert (rows["Aziza"]["done"], rows["Aziza"]["quiz"], rows["Aziza"]["last"].slug) == (1, 100, FIRST)
    assert resp.context["tiles"]["lessons"] == len(LESSONS)
    html = resp.content.decode()
    assert 'href="/panel/darslar/"' in html and "Frontend darslari" in html
    # Python paneli Frontend jarayonini sanamaydi
    resp = teacher_client.get("/panel/darslar/")
    assert {r["s"].first_name for r in resp.context["table"]} == {"Bobur"}
