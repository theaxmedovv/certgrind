"""PCEP darsliklari: imtihon bo'limlari (1.1 … 4.3) bo'yicha o'zbekcha va inglizcha darsliklar.

Har bir darslik ikki fayldan iborat, nomi bir xil: ``pcep/darsliklar/uz/NN-slug.md`` va
``pcep/darsliklar/en/NN-slug.md``. Fayl boshidagi sarlavha bloki::

    ---
    title: Arifmetik operatorlar
    section: 1.4
    summary: Bir qatorli qisqa tavsif
    minutes: 15
    ---

``section`` — ``kirish`` (imtihon haqida umumiy darslik) yoki PCEP bo'limi (``services.SECTION_NAMES``).
Matn formati Python darslari bilan bir xil (``lessons/content.py``): ```` ```python ```` — brauzerda ishlaydigan kod,
```` ```output ```` — uning natijasi, ```` ```quiz ```` — imtihon uslubidagi savollar, ```` ```solution ```` — yechim.
Kod misollari va savollar javobi testlarda haqiqiy Python'da tekshiriladi (``pcep/test_lessons.py``).

O'quvchilar faqat o'qituvchi ochgan darsliklarni ko'radi (``PcepLessonOpen``); qaysilarini ochishni o'qituvchi tanlaydi.
"""
import re
from dataclasses import dataclass
from pathlib import Path
from threading import Lock

from django.utils.safestring import mark_safe

from lessons.content import LessonFormatError, front_matter, render_body

from .modules import MODULE_DEFS
from .services import SECTION_NAMES

CONTENT_DIR = Path(__file__).resolve().parent / "darsliklar"
LANGS = ("uz", "en")
LANG_NAMES = {"uz": "O'zbekcha", "en": "English"}
INTRO = "kirish"
FILE_RE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
LABELS = {
    "uz": {"quiz": "Imtihon uslubidagi savollar", "count": "{n} ta savol", "solution": "Yechimni ko'rish"},
    "en": {"quiz": "Exam-style questions", "count": "{n} questions", "solution": "Show solution"},
}
SECTION_EN = {
    "1.1": "Basic concepts", "1.2": "Python logic and structure", "1.3": "Literals and variables",
    "1.4": "Operators and data types", "1.5": "Input and output", "2.1": "Conditional statements", "2.2": "Loops",
    "3.1": "Lists", "3.2": "Tuples", "3.3": "Dictionaries", "3.4": "Strings", "4.1": "Functions",
    "4.2": "Arguments and scopes", "4.3": "Exceptions and recursion",
}
GROUPS = [(INTRO, "Kirish", "PCEP-30-02 imtihoni va savol turlari")] + [
    (str(n), f"{n}-modul", title) for n, title, _ in MODULE_DEFS]


@dataclass(frozen=True)
class Version:
    """Darslikning bitta tildagi matni."""
    title: str
    summary: str
    body: str
    toc: tuple
    quiz_count: int

    @property
    def html(self):
        return mark_safe(self.body)


@dataclass(frozen=True)
class Lesson:
    number: int
    slug: str
    section: str
    minutes: int
    uz: Version
    en: Version

    def text(self, lang):
        return self.en if lang == "en" else self.uz

    @property
    def title(self):
        return self.uz.title

    @property
    def module(self):
        return None if self.section == INTRO else int(self.section.split(".")[0])

    @property
    def group(self):
        return INTRO if self.section == INTRO else str(self.module)

    @property
    def section_name(self):
        return SECTION_NAMES.get(self.section, "Imtihon haqida")


def _parse(path, lang):
    name = f"{lang}/{path.name}"
    m = FILE_RE.match(path.name)
    if not m:
        raise LessonFormatError(f"{name}: fayl nomi «NN-slug.md» ko'rinishida bo'lishi kerak (masalan, 05-arifmetik-operatorlar.md)")
    meta, body = front_matter(path.read_text(encoding="utf-8").replace("\r\n", "\n"), name)
    for key in ("title", "section", "summary"):
        if not meta.get(key):
            raise LessonFormatError(f"{name}: sarlavha blokida «{key}» yo'q")
    if meta["section"] != INTRO and meta["section"] not in SECTION_NAMES:
        raise LessonFormatError(f"{name}: noma'lum bo'lim «{meta['section']}» (mumkin: {INTRO}, {', '.join(SECTION_NAMES)})")
    try:
        meta["minutes"] = int(meta.get("minutes") or 10)
    except ValueError:
        raise LessonFormatError(f"{name}: «minutes» butun son bo'lishi kerak") from None
    out, toc, quiz_count = render_body(body, name, LABELS[lang])
    return int(m.group(1)), m.group(2), meta, Version(meta["title"], meta["summary"], out, toc, quiz_count)


def _load():
    files = {lang: {p.name: p for p in (CONTENT_DIR / lang).glob("*.md")} for lang in LANGS}
    lonely = sorted(set(files["uz"]) ^ set(files["en"]))
    if lonely:
        raise LessonFormatError(f"Har bir darslikning o'zbekcha va inglizcha fayli bo'lishi kerak: {', '.join(lonely)}")
    lessons = []
    for name in sorted(files["uz"]):
        number, slug, meta, uz = _parse(files["uz"][name], "uz")
        _, _, meta_en, en = _parse(files["en"][name], "en")
        if (meta["section"], meta["minutes"]) != (meta_en["section"], meta_en["minutes"]):
            raise LessonFormatError(f"{name}: o'zbekcha va inglizcha faylda «section» va «minutes» bir xil bo'lsin")
        if uz.quiz_count != en.quiz_count:
            raise LessonFormatError(f"{name}: savollar soni tillarda har xil ({uz.quiz_count} va {en.quiz_count})")
        lessons.append(Lesson(number, slug, meta["section"], meta["minutes"], uz, en))
    numbers = [x.number for x in lessons]
    if numbers != list(range(1, len(lessons) + 1)):
        raise LessonFormatError(f"Darsliklar raqami 1 dan ketma-ket bo'lishi kerak: {numbers}")
    return tuple(lessons)


# ----------------------------------------------------------------------------- ro'yxat (fayl o'zgarsa qayta o'qiladi)
_cache = {"sig": None, "lessons": (), "by_slug": {}}
_lock = Lock()


def _signature():
    return tuple(sorted((f"{p.parent.name}/{p.name}", p.stat().st_mtime_ns) for p in CONTENT_DIR.glob("*/*.md")))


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


def groups(lessons):
    """[{key, title, subtitle, lessons}] — Kirish, keyin 1–4-modullar tartibida; bo'sh guruhlarsiz."""
    return [{"key": key, "title": title, "subtitle": subtitle, "lessons": items}
            for key, title, subtitle in GROUPS
            if (items := [x for x in lessons if x.group == key])]
