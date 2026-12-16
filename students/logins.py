"""O'quvchi logini: tekshirish va ismdan login tuzish.

Login katta-kichik harfga sezgir emas: bazada kichik harfda saqlanadi va butun tizimda unikal.
"""
import re
import unicodedata

MIN_LEN, MAX_LEN = 3, 30
_FORMAT = re.compile(r"^[a-z][a-z0-9_.]*$")
_APOSTROPHES = "'`ʻʼ‘’"
_CYRILLIC = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "j", "з": "z", "и": "i",
    "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": "", "ы": "i", "ь": "",
    "э": "e", "ю": "yu", "я": "ya", "ў": "o", "қ": "q", "ғ": "g", "ҳ": "h",
}


class LoginError(ValueError):
    """Foydalanuvchiga ko'rsatiladigan xabar bilan."""


def normalize(raw):
    return (raw or "").strip().lower()


def validate(raw):
    """Tekshiradi va normallashgan (kichik harfli) loginni qaytaradi; xato bo'lsa LoginError."""
    login = normalize(raw)
    if not (MIN_LEN <= len(login) <= MAX_LEN):
        raise LoginError(f"Login {MIN_LEN}–{MAX_LEN} ta belgidan iborat bo'lsin")
    if not _FORMAT.match(login):
        raise LoginError("Login lotin harfi bilan boshlansin; faqat lotin harflari, raqamlar, «_» va «.» bo'lishi mumkin")
    return login


def from_name(name):
    """Ismdan login asosi: «O'g'iloy» -> «ogiloy», «Азиз» -> «aziz», bezakli «𝕸𝖎𝖗𝖐𝖔𝖒𝖎𝖑» -> «mirkomil».
    Bo'sh qolsa «oquvchi»."""
    s = normalize(name)
    s = "".join(_CYRILLIC.get(ch, ch) for ch in s if ch not in _APOSTROPHES)
    s = unicodedata.normalize("NFKD", s).lower()   # bezakli harflar -> oddiy lotin, «é» -> «e»
    s = re.sub(r"[^a-z0-9]", "", s).lstrip("0123456789")
    return (s or "oquvchi")[: MAX_LEN - 4]


def suggest(name, taken):
    """Ismdan bo'sh login: ali, ali2, ali3... taken(login) -> bool."""
    base = from_name(name)
    n = 1 if len(base) < MIN_LEN else 0   # «bo» -> «bo1»
    while True:
        login = base + (str(n) if n else "")
        if len(login) >= MIN_LEN and not taken(login):
            return login
        n = n + 1 if n else 2
