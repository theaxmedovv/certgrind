"""O'quvchi hisobi: ro'yxatdan o'tish, login va parol bilan kirish, login/parolni o'zgartirish."""
import hmac
import re

from django.db import IntegrityError, transaction

from questions.models import SchoolClass

from . import codes, logins
from .models import Student


class AccountError(Exception):
    def __init__(self, field, message):
        super().__init__(message)
        self.field = field
        self.message = message


def clean_name(raw):
    return re.sub(r"\s+", " ", (raw or "").strip())


def find_class(raw):
    code = (raw or "").strip().upper()
    return SchoolClass.objects.filter(code=code).first() if code else None


def duplicate_name_exists(school_class, first_name, last_name):
    return Student.objects.filter(
        school_class=school_class, first_name__iexact=clean_name(first_name), last_name__iexact=clean_name(last_name)
    ).exists()


# ---------------------------------------------------------------- login
def username_taken(raw, exclude_id=None):
    qs = Student.objects.filter(username=logins.normalize(raw))
    if exclude_id:
        qs = qs.exclude(pk=exclude_id)
    return qs.exists()


def suggest_username(first_name):
    """Ro'yxatdan o'tishda taklif qilinadigan bo'sh login (ismdan)."""
    return logins.suggest(first_name, username_taken)


def validated_new_username(raw, exclude_id=None):
    try:
        login = logins.validate(raw)
    except logins.LoginError as e:
        raise AccountError("username", str(e))
    if username_taken(login, exclude_id):
        raise AccountError("username", "Bu login band, boshqasini tanla")
    return login


def set_username(student, raw):
    """Loginni o'zgartiradi (o'quvchi profilida yoki o'qituvchi panelida)."""
    login = validated_new_username(raw, exclude_id=student.id)
    student.username = login
    try:
        with transaction.atomic():
            student.save(update_fields=["username"])
    except IntegrityError:  # bir vaqtda band qilib qo'yilgan
        raise AccountError("username", "Bu login band, boshqasini tanla")


# ---------------------------------------------------------------- parol (shaxsiy kod)
def validated_new_code(code, code2):
    try:
        normalized = codes.validate(code)
    except codes.CodeError as e:
        raise AccountError("code", str(e))
    if codes.normalize(code) != codes.normalize(code2):
        raise AccountError("code2", "Ikki parol bir xil emas")
    return normalized


def code_matches(student, raw):
    return bool(raw) and hmac.compare_digest(student.code_hash, codes.hash_code(raw))


def change_code(student, current, new, new2):
    if not code_matches(student, current):
        raise AccountError("current", "Hozirgi parol noto'g'ri")
    set_code(student, new, new2)


def set_code(student, new, new2):
    """Yangi parolni o'rnatadi. O'qituvchi buni hozirgi parolni bilmasdan ham qila oladi (o'quvchi unutsa)."""
    student.code_hash = codes.hash_code(validated_new_code(new, new2))
    student.save(update_fields=["code_hash"])


# ---------------------------------------------------------------- ro'yxatdan o'tish va kirish
def register(class_code, first_name, last_name, username, code, code2):
    """Yangi o'quvchi yaratadi. Tasdiqlash yoqilgan sinfda status PENDING bo'ladi."""
    school_class = find_class(class_code)
    if not school_class:
        raise AccountError("class", "Sinf kodi topilmadi. O'qituvchingdan so'ra 🙂")
    first_name, last_name = clean_name(first_name), clean_name(last_name)
    if not first_name or not last_name:
        raise AccountError("name", "Ism va familiyani yoz 🙂")
    if len(first_name) > 60 or len(last_name) > 60:
        raise AccountError("name", "Ism yoki familiya juda uzun")
    login = validated_new_username(username)
    normalized = validated_new_code(code, code2)
    status = Student.Status.PENDING if school_class.requires_approval else Student.Status.ACTIVE
    try:
        with transaction.atomic():
            return Student.objects.create(
                first_name=first_name,
                last_name=last_name,
                school_class=school_class,
                username=login,
                code_hash=codes.hash_code(normalized),
                status=status,
            )
    except IntegrityError:  # bir vaqtda band qilib qo'yilgan
        raise AccountError("username", "Bu login band, boshqasini tanla")


def authenticate(username, code):
    """Login va parol to'g'ri bo'lsa o'quvchi, aks holda None."""
    login = logins.normalize(username)
    if not login or not code:
        return None
    student = Student.objects.select_related("school_class").filter(username=login).first()
    return student if student and code_matches(student, code) else None
