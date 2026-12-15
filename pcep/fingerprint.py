"""Savol "barmoq izi" (takror aniqlash). Django'ga bog'liq emas — migratsiyalar ham ishlata oladi.

Formula (bazadagi barcha mavjud savollar bilan tekshirilgan, 122/122 mos):
  oddiy savol:    sha256(to'plam | matn \\n kod)
  interaktiv:     sha256(to'plam | matn \\n json(interaction, sort_keys))
To'plam (scope) — bank nomi; faqat qo'shimcha modul (5, 6, …) savolida «module#5» kabi. Rasmiy 1–4 modul,
Practice va Final savollari uchun u bank nomining o'zi, shuning uchun ularning barmoq izi avvalgidek qoladi.
"""
import hashlib
import json
import re

INTERACTIVE_TYPES = ("match", "order", "categorize", "code_gap")
OFFICIAL_MODULES = (1, 2, 3, 4)      # PCEP imtihonining rasmiy modullari (PcepModule.OFFICIAL shu yerdan)


def normalize(s):
    return re.sub(r"\s+", " ", (s or "").strip())


def scope(bank, module=None):
    """Takror qaysi to'plam ichida tekshiriladi. Rasmiy 1–4 modul savollari bitta to'plam: aralash test va imtihon
    ularni birga oladi. Practice, Final va har bir qo'shimcha modul alohida test, shuning uchun boshqa to'plamdagi
    savolni qayta ishlatishi mumkin (masalan takrorlash moduliga 2-modul savoli)."""
    if bank == "module" and module and module not in OFFICIAL_MODULES:
        return f"module#{module}"
    return bank


def fingerprint(bank, text, code, module=None):
    """Takror tekshiruvi to'plam ichida (scope): Practice Test modul savollarini qayta ishlatishi mumkin."""
    body = "\n".join(line.rstrip() for line in (code or "").strip().splitlines())
    return hashlib.sha256((scope(bank, module) + "|" + normalize(text) + "\n" + body).encode()).hexdigest()


def interaction_key(interaction):
    return json.dumps(interaction, sort_keys=True, ensure_ascii=False)


def question_fingerprint(bank, text, code, question_type, interaction, module=None):
    """module — modul raqami (int) yoki None."""
    if question_type in INTERACTIVE_TYPES and interaction:
        code = interaction_key(interaction)
    return fingerprint(bank, text, code, module)
