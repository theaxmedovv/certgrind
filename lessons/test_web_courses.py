"""HTML va CSS kurslari: dars fayllari, W3Schools mavzulari qamrovi, misollar to'g'riligi, sahifalar, o'quvchi jarayoni
va o'qituvchi paneli."""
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

HTML, CSS = content.HTML, content.CSS
WEB = (HTML, CSS)
ids = lambda c: c.key  # noqa: E731

# W3Schools darsliklaridagi mavzu sahifalari (chap menyu tartibida; mashq, «Code Challenge» va loyiha sahifalarisiz).
# HTML'dan JavaScript talab qiladigan «Web APIs», «HTML Advanced» bo'limlari kirmaydi — ular JavaScript kursiga tegishli.
W3S_PAGES = {
    "html": """
        html_intro html_editors html_basic html_elements html_attributes html_headings html_paragraphs html_styles
        html_formatting html_quotation_elements html_comments html_colors html_colors_rgb html_colors_hex html_colors_hsl
        html_css html_links html_links_colors html_links_bookmarks html_images html_images_imagemap
        html_images_background html_images_picture html_favicon html_page_title html_tables html_table_borders
        html_table_sizes html_table_headers html_table_padding_spacing html_table_colspan_rowspan html_table_styling
        html_table_colgroup html_lists html_lists_unordered html_lists_ordered html_lists_other html_blocks html_div
        html_classes html_id html_global_attributes html_buttons html_iframe html_scripts html_filepaths html_head
        html_layout html_layout_float html_layout_flexbox html_layout_grid html_responsive html_computercode_elements
        html5_semantic_elements html5_dialog html_details html5_syntax html_entities html_symbols html_emojis
        html_charset html_languages html_urlencode html_performance html_seo_meta html_forms html_forms_attributes
        html_form_elements html_form_input_types html_form_attributes html_form_attributes_form html_form_validation
        html_progress_meter html5_canvas html5_svg html_media html5_video html5_video_captions html5_audio html_youtube
        html_accessibility html_accessibility_aria html_accessibility_keyboard html_accessibility_landmarks
        html_accessibility_skip_links html_accessibility_color_contrast""".split(),
    "css": """
        css_intro css_syntax css_selectors css_selectors_grouping css_howto css_howto_internal css_howto_inline
        css_howto_multiple_cascade css_comments css_errors css_colors css_colors_rgb css_colors_hex css_colors_hsl
        css_background css_background_image css_background_repeat css_background_attachment css_background_shorthand
        css_border css_border_width css_border_color css_border_sides css_border_shorthand css_border_rounded
        css_margin css_margin_collapse css_padding css_padding_box-sizing css_height_width css_height_width_min_max
        css_boxmodel css_outline css_outline_width css_outline_color css_outline_shorthand css_outline_offset css_text
        css_text_align css_text_decoration css_text_decoration_styles css_text_transformation css_text_spacing
        css_text_shadow css_font css_font_websafe css_font_fallbacks css_font_style css_font_size css_font_google
        css_font_pairings css_font_shorthand css_icons css_icons_bootstrap css_icons_google css_link css_link_buttons
        css_list css_table css_table_size css_table_align css_table_style css_table_responsive css_display
        css_display_hide css_max-width css_position css_positioning_fixed_absolute css_positioning_sticky
        css_position_offset css_z-index css_overflow css_overflow_xy css_float css_float_clear css_float_examples
        css_inline-block css_align css_align_horizontal css_align_vertical css_combinators css_pseudo_classes
        css_pseudo_classes_interactive css_pseudo_classes_structural css_pseudo_elements css_pseudo_elements_text
        css_pseudo_elements_content css_image_transparency css_navbar css_navbar_vertical css_navbar_horizontal
        css_dropdowns css_dropdowns_advanced css_image_gallery css_image_sprites css_attribute_selectors
        css_attribute_selectors_advanced css_forms css_form_inputs css_form_focus css_form_elements css_counters
        css_counters_nested css_units css_units_absolute css_units_relative css_inheritance css_specificity
        css_specificity_hierarchy css_important css_math_functions css_performance css_accessibility css_website_layout
        css3_borders css3_border_images css3_backgrounds css3_background_size css3_background_origin
        css3_background_clip css3_colors css_colors_keywords css3_gradients css3_gradients_radial css3_gradients_conic
        css3_shadows css3_shadows_box css3_text_effects css3_fonts css3_2dtransforms css3_2dtransforms_scale
        css3_2dtransforms_skew css3_3dtransforms css3_3dtransforms_perspective css3_3dtransforms_cardflip
        css3_3dtransforms_cube css3_3dtransforms_carousel css3_transitions css3_transitions_timing css3_animations
        css3_animations_timing css3_animations_properties css_tooltip css_tooltip_arrows css3_images
        css3_images_effects css3_images_hover css3_images_modal css3_image_center css3_image_filters css3_image_shapes
        css3_object-fit css3_object-position css3_masking css3_masking_gradients css3_masking_svg css3_buttons
        css3_buttons_hover css3_buttons_groups css3_pagination css3_pagination_styles css3_multiple_columns
        css3_multiple_columns_rules css3_user_interface css3_variables css3_variables_overriding
        css3_variables_javascript css3_variables_mediaqueries css3_property css3_box-sizing css_functions
        css3_mediaqueries css3_mediaqueries_ex css3_flexbox css3_flexbox_container css3_flexbox_container_justify
        css3_flexbox_container_align css3_flexbox_items css3_flexbox_responsive css_grid css_grid_container
        css_grid_tracks css_grid_gap css_grid_align css_grid_item css_grid_item_name css_grid_item_align
        css_grid_item_order css_grid_12column css_supports_rule css_rwd_intro css_rwd_viewport css_rwd_grid
        css_rwd_mediaqueries css_rwd_images css_rwd_videos css_rwd_frameworks css_rwd_templates""".split(),
}
TOPICS = {   # kurs sarlavhalarida albatta bo'lishi kerak bo'lgan mavzular
    "html": ("element", "atribut", "sarlavha", "rang", "havola", "rasm", "jadval", "ro'yxat", "div", "class",
             "head", "semantik", "forma", "input", "video", "svg"),
    "css": ("selektor", "rang", "fon", "chegara", "margin", "box model", "matn", "shrift", "jadval", "display",
            "position", "float", "psevdo", "birlik", "gradient", "transform", "animatsiya", "o'zgaruvchi",
            "media query", "flexbox", "grid", "moslashuvchan"),
}
ALL_LESSONS = [x for c in WEB for x in c.all_lessons()]
ALL_FILES = [p for c in WEB for p in sorted(c.files())]


def first(course, i=0):
    return course.all_lessons()[i].slug


# ============================================================================ dars fayllari
@pytest.mark.parametrize("course", WEB, ids=ids)
def test_course_lessons_are_numbered_and_follow_parts_order(course):
    lessons = course.all_lessons()
    assert [x.number for x in lessons] == list(range(1, len(lessons) + 1))
    assert len(lessons) >= {"html": 24, "css": 30}[course.key]
    order = [p[0] for p in course.parts]
    assert [g[0] for g in course.grouped()] == order                 # har bir bo'limda dars bor
    assert [x.part for x in lessons] == sorted((x.part for x in lessons), key=order.index)
    titles = " ".join(x.title.lower() for x in lessons)
    for topic in TOPICS[course.key]:
        assert topic in titles, topic


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_every_w3schools_topic_is_covered_once_in_menu_order(course):
    lessons = course.all_lessons()
    assert all(x.sources for x in lessons), [x.slug for x in lessons if not x.sources]
    pages = [page for x in lessons for page in x.sources]
    expected = W3S_PAGES[course.key]
    assert len(pages) == len(set(pages)), "bitta sahifa ikki darsda"
    assert not set(pages) - set(expected), f"W3Schools'da bunday sahifa yo'q: {set(pages) - set(expected)}"
    assert not set(expected) - set(pages), f"qamrab olinmagan: {sorted(set(expected) - set(pages))}"


def _section(body, section_id):
    """Dars HTML'idagi bitta <h2> bo'limi (keyingi <h2> gacha)."""
    m = re.search(rf'<h2 id="{section_id}">.*?</h2>(.*?)(?=<h2 |\Z)', body, re.S)
    assert m, f"«{section_id}» bo'limi yo'q"
    return m.group(1)


@pytest.mark.parametrize("lesson", ALL_LESSONS, ids=lambda x: f"{x.course}/{x.slug}")
def test_every_lesson_has_rules_examples_steps_quiz_and_graded_tasks(lesson):
    assert lesson.title and lesson.summary and lesson.minutes > 0
    sections = [t["name"] for t in lesson.toc]
    assert sections[0] == "Qoidalar" and sections[-1] == "Topshiriqlar"
    assert sections[-3:-1] == ["Nima qilish kerak", "O'zingizni tekshiring"]
    assert len(sections) >= 6                                       # qoidalardan keyin kamida 2 ta mavzu bo'limi
    assert _section(lesson.body, "qoidalar").count("<li>") >= 5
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
        if tag == "img" and "alt" not in attrs:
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


@pytest.mark.parametrize("path", ALL_FILES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_html_examples_and_solutions_are_well_formed(path):
    """Har bir ```html misoli va HTML yechim: teglar yopilgan, rasmlarda alt bor, skript yo'q, CSS qavslari juft.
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
    problems = html_problems("<h1>Salom<p>Matn</p><img src='a.png'><br></br><style>p { color: red; </style>"
                             "<button onclick='x()'>B</button>")
    assert any("alt yo'q" in p for p in problems)
    assert any("</br>" in p for p in problems)
    assert any("<h1>" in p and "yopilmagan" in p for p in problems)
    assert any("{ va }" in p for p in problems)
    assert any("JavaScript" in p for p in problems)
    assert MARKED_BROKEN.search("<!-- Bu kodda xato bor -->") and not MARKED_BROKEN.search("<!-- izoh --> xato")


# ============================================================================ dars formati
TASKS_OK = "".join(f"\n### {i}. Topshiriq · {w}\n\nMatn.\n\n```solution html\n<p>{i}</p>\n```\n"
                   for i, w in enumerate(["Oson", "Oson", "O'rtacha", "O'rtacha", "Qiyin"], 1))
GOOD = ("---\ntitle: Sinov\npart: formalar\nsummary: Qisqa\nminutes: 5\nw3s: html_forms html_form_elements\n---\n\n"
        "## Qoidalar\n\n1. Bitta\n\n## Topshiriqlar\n")


def test_task_headings_get_level_badges_and_sources_become_links(tmp_path):
    path = tmp_path / "03-sinov.md"
    path.write_text(GOOD + TASKS_OK, encoding="utf-8")
    lesson = HTML.parse_lesson(path)
    assert (lesson.course, lesson.number, lesson.slug, lesson.part_title) == ("html", 3, "sinov", "Formalar")
    assert lesson.tasks == tuple((lvl, "Topshiriq") for lvl in content.TASK_PLAN)
    assert '1. Topshiriq <span class="task-level oson">Oson</span></h3>' in lesson.body
    assert '5. Topshiriq <span class="task-level qiyin">Qiyin</span></h3>' in lesson.body
    assert lesson.body.count('<code class="language-html">') == 5
    assert lesson.sources == ("html_forms", "html_form_elements")
    assert lesson.source_links == [("forms", "https://www.w3schools.com/html/html_forms.asp"),
                                   ("form elements", "https://www.w3schools.com/html/html_form_elements.asp")]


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
        HTML.parse_lesson(path)


def test_each_course_has_its_own_parts_and_python_needs_no_tasks(tmp_path):
    path = tmp_path / "01-sinov.md"
    path.write_text(GOOD.replace("formalar", "while"), encoding="utf-8")
    assert content.parse_lesson(path).tasks == ()                  # Python darsida topshiriq talabi yo'q
    for course in WEB:
        with pytest.raises(content.LessonFormatError, match="noma'lum bo'lim"):
            course.parse_lesson(path)                              # «while» — Python bo'limi
    path.write_text((GOOD + TASKS_OK).replace("formalar", "flex-grid"), encoding="utf-8")
    assert CSS.parse_lesson(path).part_title == "Flexbox va Grid"
    with pytest.raises(content.LessonFormatError, match="noma'lum bo'lim"):
        HTML.parse_lesson(path)                                    # «flex-grid» — CSS bo'limi


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_quiz_code_is_marked_as_html(course):
    body = next(x.body for x in course.all_lessons() if 'class="quiz-code"' in x.body)
    assert '<pre class="quiz-code"><code class="language-htm">' in body


def test_long_inline_code_may_wrap_on_phones():
    # qisqa `kod` bo'linmaydi; uzun parcha «long» bo'ladi (CSS'da qatorga bo'linadi), kod bloklariga tegilmaydi
    out = content.mark_long_code(
        '<p><code>&lt;h1&gt;</code> va <code>&lt;img src="rasm.jpg" alt="Mushuk"&gt;</code></p>'
        '<pre><code>juda uzun kod bloki, unga klass berilmaydi, chunki u aylantiriladi</code></pre>')
    assert '<code>&lt;h1&gt;</code>' in out
    assert '<code class="long">&lt;img src="rasm.jpg" alt="Mushuk"&gt;</code>' in out
    assert '<pre><code>juda uzun' in out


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


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_course_urls(course):
    k, slug = course.key, first(course)
    assert reverse(course.index_url) == f"/{k}/"
    assert reverse(course.detail_url, args=[slug]) == f"/{k}/{slug}/"
    assert reverse(course.complete_url, args=[slug]) == f"/{k}/{slug}/tugatdim/"
    assert reverse(course.panel_url) == f"/panel/{k}/"


@pytest.mark.django_db
def test_old_frontend_address_is_gone(client):
    assert client.get("/frontend/").status_code == 404


@pytest.mark.django_db
@pytest.mark.parametrize("course", WEB, ids=ids)
def test_anonymous_visitor_is_sent_to_student_login(client, course):
    for url in (f"/{course.key}/", f"/{course.key}/{first(course)}/"):
        resp = client.get(url)
        assert resp.status_code == 302 and resp.url == f"/hisob/kirish/?next={url}"
    resp = client.post(reverse(course.complete_url, args=[first(course)]))
    assert resp.status_code == 302 and resp.url == f"/hisob/kirish/?next=/{course.key}/"
    assert not LessonProgress.objects.exists()


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_student_sees_course_map(student_client, course):
    lessons = course.all_lessons()
    resp = student_client.get(f"/{course.key}/")
    assert resp.status_code == 200 and "student/base.html" in _templates(resp)
    assert resp.context["course"] is course
    assert (resp.context["total"], resp.context["done"], resp.context["next"].slug) == (len(lessons), 0, first(course))
    assert resp.context["tasks"] == 5 * len(lessons)
    html = resp.content.decode()
    assert course.title in html
    for lesson in lessons:
        assert f'href="{reverse(course.detail_url, args=[lesson.slug])}"' in html
    for _, title, _ in course.parts:
        assert escape(title) in html
    assert f"w3schools.com/{course.key}" in html and "developer.mozilla.org" in html
    # kurslar almashtirgichi: Python, HTML, CSS
    assert 'href="/darslar/"' in html and 'href="/html/"' in html and 'href="/css/"' in html
    assert f'href="/{course.key}/" class="on" aria-current="page"' in html


def test_python_course_map_links_to_html_and_css(student_client):
    html = student_client.get("/darslar/").content.decode()
    assert 'href="/html/"' in html and 'href="/css/"' in html
    assert 'href="/darslar/" class="on" aria-current="page"' in html


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_opening_a_lesson_shows_examples_tasks_sources_and_records_progress(student_client, student, course):
    slug = first(course, 1)
    lesson = course.get(slug)
    url = reverse(course.detail_url, args=[slug])
    resp = student_client.get(url)
    assert resp.status_code == 200 and "student/base.html" in _templates(resp)
    html = resp.content.decode()
    assert escape(lesson.title) in html
    assert '<code class="language-html">' in html and "data-quiz>" in html
    assert html.count('class="task-level ') == 5 and "5 ta topshiriq" in html
    assert f'action="{reverse(course.complete_url, args=[slug])}"' in html
    assert f'href="{reverse(course.index_url)}"' in html
    assert "/static/js/lessons.js" in html
    for _, link in lesson.source_links:                             # W3Schools'dagi asl sahifalar
        assert f'href="{link}"' in html
    progress = LessonProgress.objects.get(student=student)
    assert (progress.course, progress.lesson, progress.completed_at) == (course.key, slug, None)


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_completing_a_lesson_saves_score_and_opens_next(student_client, student, course):
    lesson = course.get(first(course))
    resp = student_client.post(reverse(course.complete_url, args=[lesson.slug]), {"quiz_correct": "4"})
    assert resp.status_code == 302 and resp.url == reverse(course.detail_url, args=[first(course, 1)])
    progress = LessonProgress.objects.get(student=student, course=course.key, lesson=lesson.slug)
    assert progress.completed_at is not None
    assert (progress.quiz_correct, progress.quiz_total) == (4, lesson.quiz_count)
    html = student_client.get(resp.url).content.decode()
    assert "Barakalla!" in html and escape(lesson.title) in html
    last = course.all_lessons()[-1].slug
    resp = student_client.post(reverse(course.complete_url, args=[last]))
    assert resp.status_code == 302 and resp.url == f"/{course.key}/"


def test_finished_html_course_suggests_css(student_client, student):
    for lesson in HTML.all_lessons():
        LessonProgress.objects.create(student=student, course="html", lesson=lesson.slug,
                                      completed_at="2026-12-01T10:00:00Z")
    resp = student_client.get("/html/")
    assert resp.context["next"] is None and 'href="/css/"' in resp.content.decode()


def test_courses_keep_separate_progress(student_client, student):
    student_client.post(reverse(HTML.complete_url, args=[first(HTML)]))
    assert summary_for(student, "html")["done"] == 1
    assert summary_for(student, "css")["done"] == 0 and summary_for(student, "css")["next"].slug == first(CSS)
    assert summary_for(student)["done"] == 0
    student_client.post(reverse(CSS.complete_url, args=[first(CSS)]))
    student_client.post(reverse("lessons:complete", args=[content.all_lessons()[0].slug]))
    assert [summary_for(student, k)["done"] for k in ("python", "html", "css")] == [1, 1, 1]
    resp = student_client.get("/html/")
    assert resp.context["done"] == 1 and resp.context["next"].slug == first(HTML, 1)
    # dars sahifasidagi «jami tugatilgan» faqat shu kurs darslarini sanaydi
    resp = student_client.get(reverse(CSS.detail_url, args=[first(CSS, 1)]))
    assert resp.context["done_count"] == 1


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_unknown_or_python_slug_is_404(student_client, course):
    assert student_client.get(f"/{course.key}/bunday-dars-yoq/").status_code == 404
    python_only = next(x.slug for x in content.all_lessons() if not course.get(x.slug))
    assert student_client.get(f"/{course.key}/{python_only}/").status_code == 404
    assert student_client.post(f"/{course.key}/{python_only}/tugatdim/").status_code == 404
    assert student_client.get(reverse(course.complete_url, args=[first(course)])).status_code == 405
    assert not LessonProgress.objects.exists()


def test_student_home_has_html_and_css_cards(student_client, student):
    html = student_client.get("/").content.decode()
    assert "Python darslari" in html and "HTML darslari" in html and "CSS darslari" in html
    assert f'href="{reverse(HTML.detail_url, args=[first(HTML)])}"' in html
    assert f'href="{reverse(CSS.detail_url, args=[first(CSS)])}"' in html
    student_client.get(reverse(CSS.detail_url, args=[first(CSS, 1)]))
    html = student_client.get("/").content.decode()
    assert f'href="{reverse(CSS.detail_url, args=[first(CSS, 1)])}"' in html     # davom ettirish
    assert f'href="{reverse(HTML.detail_url, args=[first(HTML)])}"' in html


# ============================================================================ o'qituvchi
@pytest.mark.parametrize("course", WEB, ids=ids)
def test_teacher_previews_course_without_progress(teacher_client, course):
    resp = teacher_client.get(f"/{course.key}/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    html = resp.content.decode()
    assert f'href="/panel/{course.key}/"' in html
    assert 'href="/panel/html/"' in html and 'href="/panel/css/"' in html       # yon menyuda ikkala kurs
    resp = teacher_client.get(reverse(course.detail_url, args=[first(course)]))
    assert resp.status_code == 200 and 'name="quiz_correct"' not in resp.content.decode()
    resp = teacher_client.post(reverse(course.complete_url, args=[first(course)]))
    assert resp.url == reverse(course.detail_url, args=[first(course)])
    assert not LessonProgress.objects.exists()


@pytest.mark.parametrize("course", WEB, ids=ids)
def test_panel_counts_only_its_course_progress(teacher_client, klass, course):
    other = CSS if course is HTML else HTML
    aziza, bobur = make_student(klass, "Aziza", "Karimova"), make_student(klass, "Bobur", "Aliyev")
    total = course.get(first(course)).quiz_count
    LessonProgress.objects.create(student=aziza, course=course.key, lesson=first(course), quiz_correct=total,
                                  quiz_total=total, completed_at="2026-12-01T10:00:00Z")
    LessonProgress.objects.create(student=bobur, course=other.key, lesson=first(other),
                                  completed_at="2026-12-01T10:00:00Z")
    resp = teacher_client.get(f"/panel/{course.key}/")
    assert resp.status_code == 200 and "teacher/base.html" in _templates(resp)
    rows = {r["s"].first_name: r for r in resp.context["table"]}
    assert set(rows) == {"Aziza"}
    assert (rows["Aziza"]["done"], rows["Aziza"]["quiz"], rows["Aziza"]["last"].slug) == (1, 100, first(course))
    assert resp.context["tiles"]["lessons"] == len(course.all_lessons())
    assert course.title in resp.content.decode()
    resp = teacher_client.get(f"/panel/{other.key}/")
    assert {r["s"].first_name for r in resp.context["table"]} == {"Bobur"}
