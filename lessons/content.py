"""Python darslari matni.

Har bir dars — ``lessons/content/NN-slug.md`` fayli: boshida «---» bilan o'ralgan sarlavha bloki, keyin Markdown::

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
FILE_RE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
BLOCK_RE = re.compile(r"^```(quiz|solution)(?:[ \t]+([\w+-]+))?[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
PLACEHOLDER = "LESSONBLOCK{}END"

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
LETTERS = "ABCDEFGH"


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

    @property
    def html(self):
        return mark_safe(self.body)

    @property
    def part_title(self):
        return PART_INFO[self.part][0]

    @property
    def part_emoji(self):
        return PART_INFO[self.part][1]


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


def _front_matter(text, name):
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


def render_quiz(questions):
    items = []
    for n, q in enumerate(questions, 1):
        code = ""
        if q["code"]:
            code = f'<pre class="quiz-code"><code class="language-py">{html.escape(chr(10).join(q["code"]))}</code></pre>'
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
        f'<div class="min-w-0"><div class="quiz-title">Mini test</div><div class="quiz-score" data-quiz-score>{len(questions)} ta savol</div></div>'
        f'</div><ol class="quiz-list">{"".join(items)}</ol></div>'
    )


def render_solution(code, lang="python"):
    return (
        '<details class="solution"><summary><i data-lucide="lightbulb"></i> Yechimni ko\'rish</summary>'
        f'<pre><code class="language-{lang}">{html.escape(code.rstrip())}</code></pre></details>'
    )


# ----------------------------------------------------------------------------- dars fayli
def parse_lesson(path):
    path = Path(path)
    m = FILE_RE.match(path.name)
    if not m:
        raise LessonFormatError(f"{path.name}: fayl nomi «NN-slug.md» ko'rinishida bo'lishi kerak (masalan, 04-ozgaruvchilar.md)")
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    meta, body = _front_matter(text, path.name)
    for key in ("title", "part", "summary"):
        if not meta.get(key):
            raise LessonFormatError(f"{path.name}: sarlavha blokida «{key}» yo'q")
    if meta["part"] not in PART_INFO:
        raise LessonFormatError(f"{path.name}: noma'lum bo'lim «{meta['part']}» (mumkin: {', '.join(PART_INFO)})")

    blocks, quiz_count = [], 0

    def stash(match):
        nonlocal quiz_count
        kind, lang, src = match.group(1), match.group(2), match.group(3)
        if kind == "quiz":
            questions = parse_quiz(src, f"{path.name}, test")
            quiz_count += len(questions)
            blocks.append(render_quiz(questions))
        else:
            blocks.append(render_solution(src, lang or "python"))
        return f"\n\n{PLACEHOLDER.format(len(blocks) - 1)}\n\n"

    body = BLOCK_RE.sub(stash, body)
    md = _markdown()
    out = md.convert(body)
    for i, block in enumerate(blocks):
        mark = f"<p>{PLACEHOLDER.format(i)}</p>"
        if mark not in out:
            raise LessonFormatError(f"{path.name}: maxsus blok joylashmadi (blok ro'yxat yoki boshqa blok ichida bo'lmasin)")
        out = out.replace(mark, block)
    toc = tuple({"id": t["id"], "name": html.unescape(t["name"])} for t in md.toc_tokens)
    try:
        minutes = int(meta.get("minutes") or 10)
    except ValueError:
        raise LessonFormatError(f"{path.name}: «minutes» butun son bo'lishi kerak") from None
    return Lesson(number=int(m.group(1)), slug=m.group(2), title=meta["title"], part=meta["part"],
                  summary=meta["summary"], minutes=minutes, body=out, toc=toc, quiz_count=quiz_count)


# ----------------------------------------------------------------------------- ro'yxat (fayl o'zgarsa qayta o'qiladi)
_cache = {"sig": None, "lessons": (), "by_slug": {}}
_lock = Lock()


def _signature():
    return tuple(sorted((p.name, p.stat().st_mtime_ns) for p in CONTENT_DIR.glob("*.md")))


def _load():
    lessons = sorted((parse_lesson(p) for p in CONTENT_DIR.glob("*.md")), key=lambda x: x.number)
    numbers = [x.number for x in lessons]
    if numbers != list(range(1, len(lessons) + 1)):
        raise LessonFormatError(f"Dars raqamlari 1 dan ketma-ket bo'lishi kerak: {numbers}")
    slugs = [x.slug for x in lessons]
    if len(set(slugs)) != len(slugs):
        raise LessonFormatError("Darslar nomi (slug) takrorlanmasligi kerak")
    return tuple(lessons)


def all_lessons():
    sig = _signature()
    if _cache["sig"] != sig:
        with _lock:
            if _cache["sig"] != sig:
                lessons = _load()
                _cache.update(sig=sig, lessons=lessons, by_slug={x.slug: x for x in lessons})
    return _cache["lessons"]


def get(slug):
    all_lessons()
    return _cache["by_slug"].get(slug)


def neighbors(lesson):
    lessons = all_lessons()
    i = lessons.index(lesson)
    return (lessons[i - 1] if i > 0 else None), (lessons[i + 1] if i + 1 < len(lessons) else None)


def grouped(lessons=None):
    """[(kalit, nomi, emoji, [darslar]), ...] — PARTS tartibida, bo'sh bo'limlarsiz."""
    lessons = all_lessons() if lessons is None else lessons
    return [(key, title, emoji, [x for x in lessons if x.part == key]) for key, title, emoji in PARTS
            if any(x.part == key for x in lessons)]
