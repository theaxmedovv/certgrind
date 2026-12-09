"""Savol "barmoq izi" (takror aniqlash). Django'ga bog'liq emas — migratsiyalar ham ishlata oladi.

Formula (bazadagi barcha mavjud savollar bilan tekshirilgan, 122/122 mos):
  oddiy savol:    sha256(bank | matn \\n kod)
  interaktiv:     sha256(bank | matn \\n json(interaction, sort_keys))
"""
import hashlib
import json
import re

INTERACTIVE_TYPES = ("match", "order", "categorize", "code_gap")


def normalize(s):
    return re.sub(r"\s+", " ", (s or "").strip())


def fingerprint(bank, text, code):
    """Takror tekshiruvi bank ichida: Practice Test modul savollarini qayta ishlatishi mumkin."""
    body = "\n".join(line.rstrip() for line in (code or "").strip().splitlines())
    return hashlib.sha256((bank + "|" + normalize(text) + "\n" + body).encode()).hexdigest()


def interaction_key(interaction):
    return json.dumps(interaction, sort_keys=True, ensure_ascii=False)


def question_fingerprint(bank, text, code, question_type, interaction):
    if question_type in INTERACTIVE_TYPES and interaction:
        code = interaction_key(interaction)
    return fingerprint(bank, text, code)
