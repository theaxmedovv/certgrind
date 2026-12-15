"""docs/pcep/qoshimcha_savollar_18.xlsx — har bir modulni 35 ta savolga yetkazgan 18 ta qo'shimcha savol
(1-modulga 7, 2-ga 2, 3-ga 7, 4-ga 2).

Serverga yuklash: panel «PCEP savollari → Excel import» yoki `python manage.py import_pcep_excel <fayl>`.
Testlar: fayl xatosiz tekshiruvdan o'tadi, qayta yuklansa savollar ikki marta qo'shilmaydi, har bir savolning
to'g'ri javobi esa haqiqiy Python'da (pcep.sandbox — ajratilgan jarayon) tasdiqlanadi.
"""
import io
import json
import keyword
import re
from collections import Counter
from pathlib import Path

import pytest
from django.core.management import call_command

from pcep import excel_io
from pcep import question_service as qs
from pcep.models import PcepQuestion
from pcep.sandbox import run_python

pytestmark = pytest.mark.django_db
FILE = Path(__file__).resolve().parents[1] / "docs" / "pcep" / "qoshimcha_savollar_18.xlsx"
PER_MODULE = {1: 7, 2: 2, 3: 7, 4: 2}
ROWS = [r.fields for r in excel_io.read_questions(FILE).rows]


def _lines(v):
    return [ln.strip() for ln in str(v or "").splitlines() if ln.strip()]


def _text(f):
    return " ".join(str(f["text"]).split())


def _options(f):
    return {c: str(f[k]).strip() for c in qs.LETTERS if (f.get(k := f"option_{c.lower()}") or "") != ""}


def _values(setup, exprs):
    """Ifodalarni ajratilgan jarayonda hisoblaydi: har biri uchun str(natija)."""
    body = ", ".join(f"str({e})" for e in exprs)
    rc, out, err = run_python(f"{setup}\nimport json\nprint(json.dumps([{body}]))")
    assert rc == 0, err
    return json.loads(out)


def actual_answer(f):
    """Savolning to'g'ri javobi — kodni ishga tushirib yoki Python'ning o'zidan so'rab topiladi."""
    t, text, code = f["type"], _text(f), str(f.get("code") or "")
    if t in ("single", "multiple"):
        opts = _options(f)
        if "expected output" in text:
            m = re.search(r"user enters (\S+?)\??$", text)
            if m:   # input() uchun qiymat (sandbox'da stdin bo'sh)
                code = f"import io, sys\nsys.stdin = io.StringIO({m.group(1) + chr(10)!r})\n{code}"
            rc, out, err = run_python(code)
            if rc == 0:
                return {c for c, o in opts.items() if o == out}
            exc = err.splitlines()[-1].split(":")[0]
            return {c for c, o in opts.items() if exc in o and (out == "" or "prints nothing" not in o)}
        if "evaluate to True" in text:
            return {c for c, v in zip(opts, _values(code, [f"bool({o})" for o in opts.values()])) if v == "True"}
        if "keywords" in text:
            return {c for c, o in opts.items() if keyword.iskeyword(o)}
        if "PEP 8" in text:   # o'zgaruvchi nomi: snake_case
            return {c for c, o in opts.items() if re.fullmatch(r"[a-z][a-z0-9]*(_[a-z0-9]+)*", o)}
    if t == "match" and "value" in text:
        blocks = _lines(f["blocks"])
        return [str(blocks.index(v) + 1) if v in blocks else f"?{v}" for v in _values("", _lines(f["targets"]))]
    if t == "categorize" and "string literals" in text:
        got = []
        for lit in _lines(f["blocks"]):
            rc, out, err = run_python(f"x = {lit}\nprint(type(x).__name__)")
            got.append("1" if rc == 0 and out == "str" else "2" if "SyntaxError" in err else f"?{lit}")
        return got
    raise AssertionError(f"Bu savol uchun tekshiruvchi yo'q: {text[:80]}")


def declared_answer(f):
    if f["type"] in ("single", "multiple"):
        return set(re.findall(r"[A-F]", str(f["correct"]).upper()))
    return _lines(f["answer"])


def test_file_has_18_valid_questions_7_2_7_2():
    assert len(ROWS) == 18
    batch = qs.BatchContext()
    for f in ROWS:
        data, errs, warns = qs.compile_question(f, batch=batch, run_code=False)
        assert not errs and not warns, (_text(f), [str(x) for x in errs + warns])
        assert data["action"] == "create" and data["bank"] == "module" and data["verified"], _text(f)
        assert set(data["explanation_uz"]) == set(qs.UZ_KEYS), _text(f)
    assert Counter(int(f["module"]) for f in ROWS) == PER_MODULE


def test_import_command_adds_them_once():
    call_command("import_pcep_excel", str(FILE), stdout=io.StringIO())
    assert Counter(PcepQuestion.objects.values_list("module__number", flat=True)) == PER_MODULE
    assert PcepQuestion.objects.filter(verified=True, needs_review=False).count() == 18
    call_command("import_pcep_excel", str(FILE), stdout=io.StringIO())   # qayta yuklash: hammasi takror
    assert PcepQuestion.objects.count() == 18


@pytest.mark.parametrize("f", ROWS, ids=[f"{f['section']}-{i}" for i, f in enumerate(ROWS, start=2)])
def test_answer_is_confirmed_by_real_python(f):
    assert actual_answer(f) == declared_answer(f), _text(f)
