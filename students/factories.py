"""Testlar uchun yordamchi: o'quvchi hisobini tez yaratish."""
import itertools

from . import codes
from .models import Student

_counter = itertools.count(1)


def make_student(school_class, first_name="Ali", last_name="Valiyev", code=None, status=Student.Status.ACTIVE):
    code = code or f"kod{next(_counter):05d}x"
    return Student.objects.create(
        first_name=first_name, last_name=last_name, school_class=school_class,
        code_hash=codes.hash_code(code), status=status,
    )
