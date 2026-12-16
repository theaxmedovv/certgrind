"""O'quvchi hisobi: ro'yxatdan o'tish, kirish, kodni o'zgartirish."""
import re

from django.db import IntegrityError, transaction

from questions.models import SchoolClass

from . import codes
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


def code_taken(raw, exclude_id=None):
    qs = Student.objects.filter(code_hash=codes.hash_code(raw))
    if exclude_id:
        qs = qs.exclude(pk=exclude_id)
    return qs.exists()


def validated_new_code(code, code2, exclude_id=None):
    try:
        normalized = codes.validate(code)
    except codes.CodeError as e:
        raise AccountError("code", str(e))
    if codes.normalize(code) != codes.normalize(code2):
        raise AccountError("code2", "Ikki kod bir xil emas")
    if code_taken(normalized, exclude_id):
        raise AccountError("code", "Bu kod band, boshqasini tanla")
    return normalized


def register(class_code, first_name, last_name, code, code2):
    """Yangi o'quvchi yaratadi. Tasdiqlash yoqilgan sinfda status PENDING bo'ladi."""
    school_class = find_class(class_code)
    if not school_class:
        raise AccountError("class", "Sinf kodi topilmadi. O'qituvchingdan so'ra 🙂")
    first_name, last_name = clean_name(first_name), clean_name(last_name)
    if not first_name or not last_name:
        raise AccountError("name", "Ism va familiyani yoz 🙂")
    if len(first_name) > 60 or len(last_name) > 60:
        raise AccountError("name", "Ism yoki familiya juda uzun")
    normalized = validated_new_code(code, code2)
    status = Student.Status.PENDING if school_class.requires_approval else Student.Status.ACTIVE
    try:
        with transaction.atomic():
            return Student.objects.create(
                first_name=first_name,
                last_name=last_name,
                school_class=school_class,
                code_hash=codes.hash_code(normalized),
                status=status,
            )
    except IntegrityError:  # bir vaqtda band qilib qo'yilgan
        raise AccountError("code", "Bu kod band, boshqasini tanla")


def find_by_code(raw):
    if not raw or not str(raw).strip():
        return None
    return Student.objects.select_related("school_class").filter(code_hash=codes.hash_code(raw)).first()


def change_code(student, current, new, new2):
    if not student.code_hash == codes.hash_code(current):
        raise AccountError("current", "Hozirgi kod noto'g'ri")
    set_code(student, new, new2)


def set_code(student, new, new2):
    """Yangi kodni o'rnatadi. O'qituvchi buni hozirgi kodni bilmasdan ham qila oladi (o'quvchi kodini unutsa)."""
    normalized = validated_new_code(new, new2, exclude_id=student.id)
    student.code_hash = codes.hash_code(normalized)
    try:
        student.save(update_fields=["code_hash"])
    except IntegrityError:
        raise AccountError("code", "Bu kod band, boshqasini tanla")
