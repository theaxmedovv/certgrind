"""O'quvchi paroli (shaxsiy kod): tekshirish va xeshlash.

Parol katta-kichik harfga sezgir emas. U SECRET_KEY bilan HMAC qilingan xesh sifatida saqlanadi
(ochiq parol hech qayerda yo'q). Kirish login + parol bilan, shuning uchun parol unikal bo'lishi shart emas.
"""
import hashlib
import hmac
import re

from django.conf import settings

MIN_LEN, MAX_LEN = 6, 20
_FORMAT = re.compile(r"^[A-Za-z0-9]+$")

# Juda oddiy kodlar (kichik harfda)
COMMON = {
    "123456", "1234567", "12345678", "123456789", "1234567890", "654321", "7654321", "987654321",
    "111111", "000000", "222222", "333333", "444444", "555555", "666666", "777777", "888888", "999999",
    "123123", "123321", "112233", "121212", "123654", "159753", "147258369", "101010", "696969",
    "qwerty", "qwerty1", "qwerty12", "qwerty123", "qwertyui", "qwertyuiop", "asdfgh", "asdfghjk", "asdfghjkl",
    "zxcvbn", "zxcvbnm", "qazwsx", "qazwsxedc", "1q2w3e", "1q2w3e4r", "1qaz2wsx",
    "parol", "parol1", "parol12", "parol123", "parol1234", "parolparol", "paroli", "mening", "password",
    "password1", "password123", "passw0rd", "p4ssword", "admin123", "administrator", "letmein",
    "abc123", "abcabc", "abcdef", "abcdefg", "abcd1234", "iloveyou", "salom123", "salomsalom", "maktab",
    "student", "oquvchi", "bilimdon", "test123", "testtest",
}


class CodeError(ValueError):
    """Foydalanuvchiga ko'rsatiladigan xabar bilan."""


def normalize(raw):
    return (raw or "").strip().lower()


def _is_sequence(code):
    """Ketma-ket raqam/harflar: 234567, abcdefg, 987654."""
    if len(code) < 2:
        return False
    steps = {ord(b) - ord(a) for a, b in zip(code, code[1:])}
    return steps in ({1}, {-1})


def validate(raw):
    """Tekshiradi va normallashgan (kichik harfli) kodni qaytaradi; xato bo'lsa CodeError."""
    code = (raw or "").strip()
    if not (MIN_LEN <= len(code) <= MAX_LEN) or not _FORMAT.match(code):
        raise CodeError("Parol 6–20 ta belgidan iborat bo'lsin: faqat lotin harflari va raqamlar")
    low = code.lower()
    if len(set(low)) == 1 or low in COMMON or _is_sequence(low):
        raise CodeError("Bu parol juda oddiy, boshqasini o'ylab top")
    return low


def hash_code(raw):
    return hmac.new(settings.SECRET_KEY.encode(), normalize(raw).encode(), hashlib.sha256).hexdigest()
