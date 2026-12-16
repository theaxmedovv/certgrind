"""Testlar uchun yordamchi: o'quvchi hisobini tez yaratish."""
import itertools

from . import codes, logins
from .models import Student

_counter = itertools.count(1)


def make_student(school_class, first_name="Ali", last_name="Valiyev", code=None, status=Student.Status.ACTIVE,
                 username=None):
    code = code or f"kod{next(_counter):05d}x"
    username = logins.normalize(username) or logins.suggest(
        first_name, lambda u: Student.objects.filter(username=u).exists())
    return Student.objects.create(
        first_name=first_name, last_name=last_name, school_class=school_class, username=username,
        code_hash=codes.hash_code(code), status=status,
    )
