"""PCEP modullari: rasmiy 1–4 (imtihon tuzilmasi) va o'qituvchi qo'shadigan qo'shimcha modullar.

Qo'shimcha modul (5, 6, ...) — o'z modul testi bor savollar to'plami. U imtihonga kirmaydi (exam_weight=0),
shuning uchun aralash test va imtihon rejimi faqat rasmiy 1–4 modullardan savol oladi.
Qo'shimcha modulda «Bo'lim» ixtiyoriy; berilsa, istalgan PCEP bo'limi (1.1 … 4.3) bo'lishi mumkin.
"""
import re

from django.db import IntegrityError, transaction
from django.db.models import Count

from .models import PcepAttempt, PcepModule, PcepQuestion

MODULE_DEFS = [
    (1, "Computer Programming and Python Fundamentals", 18),
    (2, "Control Flow: Conditional Blocks and Loops", 29),
    (3, "Data Collections: Tuples, Dictionaries, Lists, and Strings", 25),
    (4, "Functions and Exceptions", 28),
]
TITLE_MAX = 200
_NUMBER = re.compile(r"[0-9]{1,5}")      # faqat ASCII raqamlar («²» kabi belgilar int() da yiqiladi)


class ModuleError(ValueError):
    """Modulni qo'shib / o'zgartirib / o'chirib bo'lmaydi: sababi xabarda."""


def all_modules():
    """Barcha modullar raqam tartibida. Rasmiy 1–4 bazada hali bo'lmasa ham ro'yxatda (saqlanmagan nusxa sifatida):
    ular birinchi savol qo'shilganda avtomatik yaratiladi."""
    have = {m.number: m for m in PcepModule.objects.all()}
    for n, title, weight in MODULE_DEFS:
        have.setdefault(n, PcepModule(number=n, title=title, exam_weight=weight))
    return [have[n] for n in sorted(have)]


def to_number(value):
    """URL yoki forma qiymatidan modul raqami (musbat butun son) yoki None."""
    v = str(value or "").strip()
    return int(v) if _NUMBER.fullmatch(v) and int(v) > 0 else None


def module_numbers():
    return sorted(set(PcepModule.OFFICIAL) | set(PcepModule.objects.values_list("number", flat=True)))


def module_exists(number):
    return number in PcepModule.OFFICIAL or PcepModule.objects.filter(number=number).exists()


def module_title(number):
    m = PcepModule.objects.filter(number=number).first()
    return m.title if m else {n: t for n, t, _ in MODULE_DEFS}.get(number, "")


def _clean_title(title, exclude_pk=None):
    title = " ".join(str(title or "").split())
    if not title:
        raise ModuleError("Modul nomini yozing")
    if len(title) > TITLE_MAX:
        raise ModuleError(f"Modul nomi {TITLE_MAX} belgidan oshmasin")
    taken = {t.lower() for n, t, _ in MODULE_DEFS} | {
        t.lower() for t in PcepModule.objects.exclude(pk=exclude_pk).values_list("title", flat=True)}
    if title.lower() in taken:
        raise ModuleError(f"«{title}» nomli modul allaqachon bor")
    return title


def create_extra(title):
    """Yangi qo'shimcha modul: raqami — mavjudlarining eng kattasidan keyingisi (kamida 5)."""
    title = _clean_title(title)
    for _ in range(3):
        try:
            with transaction.atomic():
                return PcepModule.objects.create(number=max(module_numbers()) + 1, title=title, exam_weight=0)
        except IntegrityError:
            continue        # shu lahzada boshqa o'qituvchi ham modul qo'shdi: keyingi raqam bilan qayta urinamiz
    raise ModuleError("Modul qo'shilmadi, qayta urinib ko'ring")


def rename_extra(module, title):
    if not module.is_extra:
        raise ModuleError("Rasmiy PCEP modullarining nomi o'zgartirilmaydi")
    module.title = _clean_title(title, exclude_pk=module.pk)
    module.save(update_fields=["title"])
    return module


def delete_extra(module):
    """Faqat bo'sh qo'shimcha modul o'chadi: savollari yoki o'quvchi urinishlari bo'lsa, natijalar buzilmasligi uchun yo'q."""
    if not module.is_extra:
        raise ModuleError("Rasmiy PCEP modullarini o'chirib bo'lmaydi")
    n = module.questions.count()
    if n:
        raise ModuleError(f"{module.number}-modulda {n} ta savol bor. Avval ularni o'chiring yoki boshqa modulga o'tkazing")
    n = PcepAttempt.objects.filter(module=module, student__isnull=False).count()
    if n:
        raise ModuleError(f"{module.number}-modul bo'yicha {n} ta urinish bor: o'quvchilar natijalari buzilmasligi uchun o'chirilmaydi")
    # O'qituvchi (yoki mehmon)ning sinov urinishlari hisobga olinmaydi: modul bilan birga o'chadi
    with transaction.atomic():
        PcepAttempt.objects.filter(module=module, student__isnull=True).delete()
        module.delete()


def module_rows():
    """Modullar sahifasi va «qayerga qo'shamiz?» tanlovlari uchun: modul, modul testidagi savollar soni,
    boshqa banklardagi (practice/final) savollari va modul testi urinishlari soni."""
    own = dict(PcepQuestion.objects.filter(bank="module").values_list("module__number").annotate(n=Count("id")))
    other = dict(PcepQuestion.objects.exclude(bank="module").values_list("module__number").annotate(n=Count("id")))
    tries = dict(PcepAttempt.objects.filter(mode="module", student__isnull=False)  # faqat o'quvchilar urinishlari
                 .values_list("module__number").annotate(n=Count("id")))
    return [{"m": m, "n": own.get(m.number, 0), "other": other.get(m.number, 0), "tries": tries.get(m.number, 0)}
            for m in all_modules()]
