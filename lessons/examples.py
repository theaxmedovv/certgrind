"""Darslardagi kod misollarini tekshirish.

Har bir ```` ```python ```` bloki (va Python'dagi ```` ```solution ```` yechimlari) haqiqiy Python'da, sahifadagi
kabi sharoitda ishga tushiriladi: ``input()`` qiymatlari ```` ```stdin ```` blokidan olinadi va natijaga
qo'shib yoziladi. Blokdan keyin ```` ```output ```` bo'lsa, natija u bilan solishtiriladi; bo'lmasa, kod
xatosiz ishlashi kifoya. Testlar (``lessons/tests.py``) va darslarni tahrirlaganda ishlatiladi.
"""
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

FENCE_RE = re.compile(r"^```([\w-]+)(?:[ \t]+([\w+-]+))?[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
EXC_LINE = re.compile(r"^[A-Za-z_][\w.]*(Error|Exception|Interrupt|Exit)\b")
TRACE_START = ("Traceback (most recent call last)", '  File "<kod>"')

# Sahifadagi ishga tushiruvchi (static/js/py-worker.js) bilan bir xil: input() aks-sadosi, «<kod>» fayli,
# ichki qatorsiz traceback.
RUNNER = r'''
import builtins, io, json, linecache, sys, traceback
items = json.loads(sys.stdin.read())
results = []
real_out, real_err = sys.stdout, sys.stderr
for item in items:
    src, feed = item["code"], list(item["stdin"])
    out, err = io.StringIO(), io.StringIO()
    def _input(prompt=""):
        out.write(str(prompt))
        if not feed:
            raise EOFError("input() uchun qiymat qolmadi")
        value = feed.pop(0)
        out.write(value + "\n")
        return value
    builtins.input = _input
    linecache.cache["<kod>"] = (len(src), None, src.splitlines(True), "<kod>")
    sys.stdout, sys.stderr = out, err
    try:
        exec(compile(src, "<kod>", "exec"), {"__name__": "__main__", "__builtins__": builtins})
    except SystemExit:
        pass
    except BaseException as e:
        tb = e.__traceback__.tb_next if e.__traceback__ else None
        err.write("".join(traceback.format_exception(type(e), e, tb)))
    finally:
        sys.stdout, sys.stderr = real_out, real_err
    results.append({"out": out.getvalue(), "err": err.getvalue()})
real_out.write(json.dumps(results))
'''


@dataclass
class Example:
    file: str
    line: int
    code: str
    stdin: list = field(default_factory=list)
    expected: str | None = None
    out: str = ""
    err: str = ""

    @property
    def where(self):
        return f"{self.file}:{self.line}"


def extract(path):
    """Fayldagi ishga tushiriladigan misollar — sahifadagi tartibda (lessons.js dagi kabi bog'lanadi)."""
    path = Path(path)
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    examples, last, end = [], None, 0
    for m in FENCE_RE.finditer(text):
        lang, sub, src = m.group(1), m.group(2), m.group(3)
        line = text.count("\n", 0, m.start()) + 1
        adjacent = not text[end:m.start()].strip()   # oraliqda matn yo'q — blok bevosita koddan keyin
        end = m.end()
        if lang == "python" or (lang == "solution" and (sub or "python") == "python"):
            last = Example(path.name, line, src.rstrip("\n"))
            examples.append(last)
        elif lang == "stdin" and last is not None:
            last.stdin = src.rstrip("\n").split("\n")
        elif lang == "output" and last is not None and adjacent:
            last.expected = src.rstrip("\n")
            last = None
        else:
            last = None
    return examples


def run(examples, timeout=30):
    """Misollarni bitta alohida Python jarayonida ketma-ket bajaradi (har biri o'z nomlar fazosida)."""
    if not examples:
        return examples
    payload = json.dumps([{"code": e.code, "stdin": e.stdin} for e in examples])
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    proc = subprocess.run([sys.executable, "-I", "-c", RUNNER], input=payload, capture_output=True,
                          text=True, encoding="utf-8", timeout=timeout, env=env)
    if proc.returncode:
        raise RuntimeError(f"Misollarni ishga tushirib bo'lmadi:\n{proc.stderr}")
    for example, result in zip(examples, json.loads(proc.stdout)):
        example.out, example.err = result["out"], result["err"]
    return examples


def _lines(text):
    lines = [x.rstrip() for x in text.replace("\r\n", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def problem(example):
    """Misol kutilganidek ishlamasa — tushuntirish matni, aks holda ``None``."""
    out, err = _lines(example.out), _lines(example.err)
    if example.expected is None:
        return f"{example.where}: kod xato bilan tugadi:\n{example.err}" if err else None
    expected = _lines(example.expected)
    if expected and EXC_LINE.match(expected[-1]):
        # Xato ko'rsatilgan misol: xatogacha chiqqan natija va xatoning oxirgi qatori solishtiriladi
        cut = next((i for i, x in enumerate(expected) if x.startswith(TRACE_START)), len(expected) - 1)
        if out != expected[:cut]:
            return f"{example.where}: natija mos emas.\nKutilgan:\n{chr(10).join(expected[:cut])}\nChiqdi:\n{example.out}"
        if not err or err[-1] != expected[-1]:
            return f"{example.where}: xato mos emas.\nKutilgan: {expected[-1]}\nChiqdi:\n{example.err or '(xato chiqmadi)'}"
        return None
    if err:
        return f"{example.where}: kod xato bilan tugadi:\n{example.err}"
    if out != expected:
        return f"{example.where}: natija mos emas.\nKutilgan:\n{example.expected}\nChiqdi:\n{example.out}"
    return None
