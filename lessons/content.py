"""Darslar matni: Python (``lessons/content``), HTML (``lessons/html``) va CSS (``lessons/css``) kurslari.

Uchala kurs bitta tizimda ishlaydi (:class:`Course`): fayl formati, test savollari, yechimlar va sahifalar bir xil.
Modul darajasidagi ``all_lessons()``, ``get()``, ``neighbors()``, ``grouped()``, ``parse_lesson()`` — Python kursi uchun.

Har bir dars — ``<kurs papkasi>/NN-slug.md`` fayli: boshida «---» bilan o'ralgan sarlavha bloki, keyin Markdown::

    ---
    title: O'zgaruvchilar
    part: ozgaruvchilar
    summary: Ma'lumotni nom bilan saqlash va undan foydalanish
    minutes: 15
    ---

Oddiy Markdown'dan tashqari maxsus kod bloklari:

* ```` ```python ```` — o'quvchi o'zgartirib, brauzerda ishga tushira oladigan kod (Pyodide, serverda bajarilmaydi);
* ```` ```py ```` — faqat ko'rsatiladigan kod (ishga tushirish tugmasi yo'q);
* ```` ```output ```` — kod natijasi (terminal ko'rinishida);
* ```` ```stdin ```` — oldingi ``python`` blokidagi ``input()`` uchun tayyor qiymatlar (har qatorda bittadan);
* ```` ```quiz ```` — «O'zingizni tekshiring» savollari (formati: :func:`parse_quiz`);
* ```` ```solution ```` — mashq yechimi (yashirin, «Yechimni ko'rish» bosilganda ochiladi); yechim Python
  bo'lmasa, tilini yozing: ```` ```solution text ```` yoki ```` ```solution md ````.

HTML va CSS kurslarida esa:

* ```` ```html ```` — o'quvchi o'zgartira oladigan HTML (CSS ``<style>`` ichida), natijasi yonida darhol ko'rinadi
  (sandbox ``iframe``, skriptlarsiz);
* ```` ```htm ```` va ```` ```css ```` — faqat ko'rsatiladigan HTML va CSS (natija oynasisiz);
* ```` ```solution html ```` — topshiriq yechimi, ochilganda natijasi bilan ko'rinadi;
* topshiriqlar: ``### 1. Nomi · Oson`` — har darsda aniq 2 ta «Oson», 2 ta «O'rtacha», 1 ta «Qiyin» (shu tartibda).

Eslatmalar: ``!!! tip "Sarlavha"`` (note, tip, info, warning, danger) — Markdown «admonition» kengaytmasi.
"""
import html
import re
from dataclasses import dataclass
from pathlib import Path
from threading import Lock

import markdown
from django.utils.safestring import mark_safe

CONTENT_DIR = Path(__file__).resolve().parent / "content"
HTML_DIR = Path(__file__).resolve().parent / "html"
CSS_DIR = Path(__file__).resolve().parent / "css"
FILE_RE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
BLOCK_RE = re.compile(r"^```(quiz|solution)(?:[ \t]+([\w+-]+))?[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
PLACEHOLDER = "LESSONBLOCK{}END"
# Topshiriq sarlavhasi: «### 1. Nomi · Oson» (kod bloklari ichidagi qatorlar hisobga olinmaydi — ular «###» bilan boshlanmaydi)
TASK_RE = re.compile(r"^###[ \t]+(.+?)[ \t]+·[ \t]+(Oson|O'rtacha|Qiyin)[ \t]*$", re.M)
LEVELS = {"Oson": "oson", "O'rtacha": "ortacha", "Qiyin": "qiyin"}
TASK_PLAN = ("oson", "oson", "ortacha", "ortacha", "qiyin")

# Bo'limlar (python.sariq.dev «Dasturlash asoslari» kursi tartibida)
PARTS = (
    ("ilk-qadamlar", "Ilk qadamlar", "🏁"),
    ("ozgaruvchilar", "O'zgaruvchilar va ma'lumot turlari", "🗂️"),
    ("shartlar", "Shartlar va tarmoqlanish", "🚦"),
    ("chekinish", "Lirik chekinish", "☕"),
    ("lugat", "Lug'at (dictionary)", "📔"),
    ("while", "While tsikli", "🔁"),
    ("funksiyalar", "Funksiyalar", "📜"),
)
PART_INFO = {key: (title, emoji) for key, title, emoji in PARTS}
# HTML va CSS kurslari bo'limlari (mavzular tartibi w3schools.com/html va w3schools.com/css darsliklariga mos)
HTML_PARTS = (
    ("asoslar", "HTML asoslari", "🧱"),
    ("kontent", "Havola, rasm, jadval va ro'yxat", "🖼️"),
    ("tuzilma", "Sahifa tuzilishi", "📐"),
    ("sifat", "Yozish qoidalari va belgilar", "📏"),
    ("formalar", "Formalar", "📝"),
    ("media", "Media, grafika va qulaylik", "🎬"),
)
CSS_PARTS = (
    ("asoslar", "CSS asoslari", "🎨"),
    ("matn", "Matn, havola, ro'yxat va jadval", "✍️"),
    ("joylashuv", "Joylashuv", "📐"),
    ("komponentlar", "Selektorlar va komponentlar", "🧩"),
    ("qiymatlar", "Qiymatlar va qoidalar", "⚖️"),
    ("advanced", "CSS Advanced", "✨"),
    ("flex-grid", "Flexbox va Grid", "🧱"),
    ("responsive", "Moslashuvchan dizayn", "📱"),
)
LETTERS = "ABCDEFGH"
# Maxsus bloklardagi yozuvlar (PCEP darsliklarining inglizcha matni o'z yozuvlarini beradi)
UZ_LABELS = {"quiz": "Mini test", "count": "{n} ta savol", "solution": "Yechimni ko'rish"}


class LessonFormatError(ValueError):
    """Dars faylida xato (fayl nomi, sarlavha bloki yoki maxsus blok)."""


@dataclass(frozen=True)
class Lesson:
    number: int
    slug: str
    title: str
    part: str
    summary: str
    minutes: int
    body: str
    toc: tuple
    quiz_count: int
    course: str = "python"
    tasks: tuple = ()       # ((daraja, nomi), ...) — «### 1. Nomi · Oson» sarlavhali topshiriqlar
    sources: tuple = ()     # darsda o'tilgan W3Schools sahifalari (sarlavha blokidagi «w3s: html_intro html_basic»)

    @property
    def html(self):
        return mark_safe(self.body)

    @property
    def part_title(self):
        return COURSES[self.course].part_info[self.part][0]

    @property
    def part_emoji(self):
        return COURSES[self.course].part_info[self.part][1]

    @property
    def source_links(self):
        """[(nomi, manzil), ...]: «html_table_borders» -> («table borders», «https://www.w3schools.com/html/html_table_borders.asp»)."""
        base = COURSES[self.course].source_base
        return [(re.sub(r"^(html5?|css3?)_", "", page).replace("_", " "), f"{base}{page}.asp") for page in self.sources]


# ----------------------------------------------------------------------------- Markdown
def _markdown():
    return markdown.Markdown(
        extensions=["fenced_code", "tables", "toc", "admonition", "sane_lists", "attr_list"],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )


def inline(text):
    """Bir qatorli Markdown (`kod`, **qalin**) -> HTML, <p> o'ramisiz."""
    out = markdown.markdown(text.strip())
    if out.startswith("<p>") and out.endswith("</p>"):
        out = out[3:-4]
    return out


def front_matter(text, name):
    if not text.startswith("---\n"):
        raise LessonFormatError(f"{name}: fayl «---» sarlavha bloki bilan boshlanishi kerak")
    head, sep, body = text[4:].partition("\n---\n")
    if not sep:
        raise LessonFormatError(f"{name}: sarlavha bloki «---» bilan yopilmagan")
    meta = {}
    for line in head.splitlines():
        if line.strip():
            key, colon, value = line.partition(":")
            if not colon:
                raise LessonFormatError(f"{name}: sarlavha blokidagi qator tushunarsiz: {line!r}")
            meta[key.strip()] = value.strip()
    return meta, body


# ----------------------------------------------------------------------------- test savollari
def parse_quiz(src, where="quiz"):
    """Savollar bo'sh qator bilan ajratiladi. Har bir savol:

        ? Savol matni (Markdown: `kod`, **qalin**)
        | ixtiyoriy kod qatori (bo'sh qator uchun yolg'iz «|»)
        - noto'g'ri variant
        + to'g'ri variant (aniq bitta)
        > ixtiyoriy izoh — javobdan keyin ko'rsatiladi
    """
    questions = []
    for chunk in re.split(r"\n[ \t]*\n", src.strip("\n")):
        q = {"text": "", "code": [], "options": [], "why": ""}
        for line in chunk.split("\n"):
            if line.startswith("? "):
                if q["text"]:
                    raise LessonFormatError(f"{where}: bitta savolda ikkita «?» qatori (savollar orasiga bo'sh qator qo'ying)")
                q["text"] = line[2:].strip()
            elif line == "|" or line.startswith("| "):
                q["code"].append(line[2:])
            elif line[:2] in ("+ ", "- "):
                q["options"].append((line[2:].strip(), line[0] == "+"))
            elif line.startswith("> "):
                q["why"] = line[2:].strip()
            elif line.strip():
                raise LessonFormatError(f"{where}: tushunarsiz qator: {line!r}")
        if not q["text"]:
            raise LessonFormatError(f"{where}: savol matni («? ...») yo'q")
        if not 2 <= len(q["options"]) <= len(LETTERS):
            raise LessonFormatError(f"{where}: «{q['text']}» — 2 tadan {len(LETTERS)} tagacha variant bo'lishi kerak")
        if sum(ok for _, ok in q["options"]) != 1:
            raise LessonFormatError(f"{where}: «{q['text']}» — aniq bitta to'g'ri («+») variant bo'lishi kerak")
        questions.append(q)
    return questions


def render_quiz(questions, labels=UZ_LABELS):
    items = []
    for n, q in enumerate(questions, 1):
        code = ""
        if q["code"]:
            lang = labels.get("code", "py")
            code = f'<pre class="quiz-code"><code class="language-{lang}">{html.escape(chr(10).join(q["code"]))}</code></pre>'
        options = "".join(
            f'<button type="button" class="quiz-opt" data-ok="{int(ok)}"><span class="quiz-key">{LETTERS[i]}</span>'
            f'<span class="quiz-label">{inline(text)}</span></button>'
            for i, (text, ok) in enumerate(q["options"])
        )
        why = f'<div class="quiz-why-text">{inline(q["why"])}</div>' if q["why"] else ""
        items.append(
            f'<li class="quiz-q"><div class="quiz-text"><span class="quiz-n">{n}</span><div>{inline(q["text"])}</div></div>'
            f'{code}<div class="quiz-opts">{options}</div><div class="quiz-why" hidden>{why}</div></li>'
        )
    return (
        '<div class="quiz" data-quiz><div class="quiz-head">'
        '<span class="icon-chip sm ic-brand"><i data-lucide="circle-help"></i></span>'
        f'<div class="min-w-0"><div class="quiz-title">{labels["quiz"]}</div>'
        f'<div class="quiz-score" data-quiz-score>{labels["count"].format(n=len(questions))}</div></div>'
        f'</div><ol class="quiz-list">{"".join(items)}</ol></div>'
    )


def render_solution(code, lang="python", labels=UZ_LABELS):
    return (
        f'<details class="solution"><summary><i data-lucide="lightbulb"></i> {labels["solution"]}</summary>'
        f'<pre><code class="language-{lang}">{html.escape(code.rstrip())}</code></pre></details>'
    )


# ----------------------------------------------------------------------------- dars fayli
def render_body(body, name, labels=UZ_LABELS):
    """Dars matni (Markdown + maxsus bloklar) -> (html, mundarija, test savollari soni). PCEP darsliklari ham ishlatadi."""
    blocks, quiz_count = [], 0

    def stash(match):
        nonlocal quiz_count
        kind, lang, src = match.group(1), match.group(2), match.group(3)
        if kind == "quiz":
            questions = parse_quiz(src, f"{name}, test")
            quiz_count += len(questions)
            blocks.append(render_quiz(questions, labels))
        else:
            blocks.append(render_solution(src, lang or "python", labels))
        return f"\n\n{PLACEHOLDER.format(len(blocks) - 1)}\n\n"

    body = BLOCK_RE.sub(stash, body)
    md = _markdown()
    out = md.convert(body)
    for i, block in enumerate(blocks):
        mark = f"<p>{PLACEHOLDER.format(i)}</p>"
        if mark not in out:
            raise LessonFormatError(f"{name}: maxsus blok joylashmadi (blok ro'yxat yoki boshqa blok ichida bo'lmasin)")
        out = out.replace(mark, block)
    toc = tuple({"id": t["id"], "name": html.unescape(t["name"])} for t in md.toc_tokens)
    return out, toc, quiz_count


LONG_CODE = 24
INLINE_CODE_RE = re.compile(r"(?<!<pre>)<code>([^<]+)</code>")


def mark_long_code(out):
    """Qator ichidagi `kod` bo'linmaydi (nowrap). LONG_CODE belgidan uzuniga «long» klassi beriladi — u telefonda
    qatorga bo'linadi, aks holda `<img src="..." alt="...">` kabi parchalar sahifani yon tomonga chiqarib yuborardi."""
    def mark(m):
        return f'<code class="long">{m.group(1)}</code>' if len(html.unescape(m.group(1))) > LONG_CODE else m.group(0)
    return INLINE_CODE_RE.sub(mark, out)


def graded_tasks(body, name):
    """«### 1. Nomi · Oson» sarlavhalarini daraja belgisiga aylantiradi -> (yangi matn, ((daraja, nomi), ...))."""
    tasks = []

    def badge(m):
        title, word = m.group(1), m.group(2)
        tasks.append((LEVELS[word], re.sub(r"^\d+\.\s*", "", title)))
        return f'### {title} <span class="task-level {LEVELS[word]}">{word}</span>'

    body = TASK_RE.sub(badge, body)
    if tuple(level for level, _ in tasks) != TASK_PLAN:
        found = ", ".join(level for level, _ in tasks) or "yo'q"
        raise LessonFormatError(f"{name}: topshiriqlar 2 ta «Oson», 2 ta «O'rtacha» va 1 ta «Qiyin» bo'lishi kerak "
                                f"(shu tartibda), hozir: {found}")
    return body, tuple(tasks)


class Course:
    """Darslar kursi: fayllar papkasi, bo'limlari va sahifa manzillari (``lessons:<prefiks><sahifa>``).

    Fayllar o'zgarsa darslar qayta o'qiladi (keshi fayllar nomi va o'zgarish vaqtiga bog'langan).
    """

    def __init__(self, key, content_dir, parts, *, title, short, emoji, url_prefix="", code_lang="py", graded=False,
                 eyebrow="", intro="", icon="book-open", color="var(--c-brand)", refs=(), source_base=""):
        self.key, self.content_dir, self.parts = key, Path(content_dir), parts
        self.title, self.short, self.emoji = title, short, emoji     # «Python darslari», «Python», «🐍»
        # sahifa matnlari: kurs xaritasidagi kichik sarlavha, kirish gapi (HTML), bosh sahifa kartasi rangi va belgisi
        self.eyebrow, self.intro, self.icon, self.color = eyebrow, mark_safe(intro), icon, color
        self.refs = tuple(refs)         # ((nomi, manzil), ...) — qo'shimcha o'qish uchun
        self.next_course = None         # hamma darslar tugagach tavsiya qilinadigan kurs
        self.source_base = source_base  # darslarning «w3s» sahifalari shu manzilda (W3Schools)
        self.part_info = {k: (t, e) for k, t, e in parts}
        self.url_prefix = url_prefix
        self.labels = {**UZ_LABELS, "code": code_lang}
        self.graded = graded            # har darsda 2 oson, 2 o'rtacha, 1 qiyin topshiriq shart
        self._cache = {"sig": None, "lessons": (), "by_slug": {}}
        self._lock = Lock()

    def __repr__(self):
        return f"<Course {self.key}>"

    # ---- sahifa manzillari nomi (shablonlarda: {% url course.detail_url slug %})
    def url(self, page):
        return f"lessons:{self.url_prefix}{page}"

    @property
    def index_url(self):
        return self.url("index")

    @property
    def detail_url(self):
        return self.url("detail")

    @property
    def complete_url(self):
        return self.url("complete")

    @property
    def panel_url(self):
        return self.url("panel")

    # ---- dars fayli
    def parse_lesson(self, path):
        path = Path(path)
        m = FILE_RE.match(path.name)
        if not m:
            raise LessonFormatError(f"{path.name}: fayl nomi «NN-slug.md» ko'rinishida bo'lishi kerak (masalan, 04-ozgaruvchilar.md)")
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        meta, body = front_matter(text, path.name)
        for key in ("title", "part", "summary"):
            if not meta.get(key):
                raise LessonFormatError(f"{path.name}: sarlavha blokida «{key}» yo'q")
        if meta["part"] not in self.part_info:
            raise LessonFormatError(f"{path.name}: noma'lum bo'lim «{meta['part']}» (mumkin: {', '.join(self.part_info)})")

        tasks = ()
        if self.graded:
            body, tasks = graded_tasks(body, path.name)
        out, toc, quiz_count = render_body(body, path.name, self.labels)
        out = mark_long_code(out)
        try:
            minutes = int(meta.get("minutes") or 10)
        except ValueError:
            raise LessonFormatError(f"{path.name}: «minutes» butun son bo'lishi kerak") from None
        return Lesson(number=int(m.group(1)), slug=m.group(2), title=meta["title"], part=meta["part"],
                      summary=meta["summary"], minutes=minutes, body=out, toc=toc, quiz_count=quiz_count,
                      course=self.key, tasks=tasks, sources=tuple(meta.get("w3s", "").split()))

    # ---- ro'yxat
    def files(self):
        return list(self.content_dir.glob("*.md"))

    def _signature(self):
        return tuple(sorted((p.name, p.stat().st_mtime_ns) for p in self.files()))

    def _load(self):
        lessons = sorted((self.parse_lesson(p) for p in self.files()), key=lambda x: x.number)
        numbers = [x.number for x in lessons]
        if numbers != list(range(1, len(lessons) + 1)):
            raise LessonFormatError(f"Dars raqamlari 1 dan ketma-ket bo'lishi kerak: {numbers}")
        slugs = [x.slug for x in lessons]
        if len(set(slugs)) != len(slugs):
            raise LessonFormatError("Darslar nomi (slug) takrorlanmasligi kerak")
        return tuple(lessons)

    def all_lessons(self):
        sig = self._signature()
        if self._cache["sig"] != sig:
            with self._lock:
                if self._cache["sig"] != sig:
                    lessons = self._load()
                    self._cache.update(sig=sig, lessons=lessons, by_slug={x.slug: x for x in lessons})
        return self._cache["lessons"]

    def get(self, slug):
        self.all_lessons()
        return self._cache["by_slug"].get(slug)

    def neighbors(self, lesson):
        lessons = self.all_lessons()
        i = lessons.index(lesson)
        return (lessons[i - 1] if i > 0 else None), (lessons[i + 1] if i + 1 < len(lessons) else None)

    def grouped(self, lessons=None):
        """[(kalit, nomi, emoji, [darslar]), ...] — bo'limlar tartibida, bo'sh bo'limlarsiz."""
        lessons = self.all_lessons() if lessons is None else lessons
        return [(key, title, emoji, [x for x in lessons if x.part == key]) for key, title, emoji in self.parts
                if any(x.part == key for x in lessons)]


PYTHON = Course("python", CONTENT_DIR, PARTS, title="Python darslari", short="Python", emoji="🐍")
HTML = Course(
    "html", HTML_DIR, HTML_PARTS, title="HTML darslari", short="HTML", emoji="🧱", url_prefix="html_", code_lang="htm",
    graded=True, eyebrow="HTML · sahifa tuzilishi", icon="file-code", color="249 115 22",
    intro="birinchi <code class=\"icode\">&lt;h1&gt;</code> dan formalar, media va semantik teglargacha. Har bir darsda "
          "qoidalar, misollar, kichik test va 5 ta topshiriq bor — kodni shu yerda o'zgartirasiz, natija darhol ko'rinadi.",
    refs=(("w3schools.com/html", "https://www.w3schools.com/html/"),
          ("MDN: HTML", "https://developer.mozilla.org/en-US/docs/Web/HTML")),
    source_base="https://www.w3schools.com/html/")
CSS = Course(
    "css", CSS_DIR, CSS_PARTS, title="CSS darslari", short="CSS", emoji="🎨", url_prefix="css_", code_lang="htm",
    graded=True, eyebrow="CSS · sahifa ko'rinishi", icon="palette", color="59 130 246",
    intro="ranglar va shriftlardan Flexbox, Grid, animatsiya va moslashuvchan dizayngacha. Har bir darsda qoidalar, "
          "misollar, kichik test va 5 ta topshiriq bor — kodni shu yerda o'zgartirasiz, natija darhol ko'rinadi.",
    refs=(("w3schools.com/css", "https://www.w3schools.com/css/"),
          ("MDN: CSS", "https://developer.mozilla.org/en-US/docs/Web/CSS")),
    source_base="https://www.w3schools.com/css/")
HTML.next_course = CSS
COURSES = {c.key: c for c in (PYTHON, HTML, CSS)}
WEB_COURSES = (HTML, CSS)

# Python kursi — avvalgidek modul darajasida (PCEP darsliklari va testlar shularni ishlatadi)
parse_lesson = PYTHON.parse_lesson
all_lessons = PYTHON.all_lessons
get = PYTHON.get
neighbors = PYTHON.neighbors
grouped = PYTHON.grouped
