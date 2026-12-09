"""Tashqaridan kelgan Python kodini AJRATILGAN jarayonda ishga tushirish.

Bu jarayonda eval/exec ishlatilmaydi: kod vaqtinchalik faylga yoziladi va alohida
`python -I` jarayonida `runpy` orqali bajariladi.

Himoya (eng yaxshi urinish, to'liq "qum qutisi" emas):
  - alohida jarayon, `-I` (izolyatsiya rejimi), bo'sh muhit o'zgaruvchilari, vaqtinchalik papka
  - vaqt chegarasi TIMEOUT soniya (oshsa jarayon o'ldiriladi)
  - stdin bo'sh; chiqish hajmi cheklangan
  - `socket` moduli o'chirib qo'yiladi (oddiy tarmoq chaqiruvlari xato beradi).
    ESLATMA: bu faqat oddiy holatlarni to'xtatadi; ataylab aylanib o'tishga uringan kodni to'xtata olmaydi.
    Shuning uchun ishonchsiz kodni ishga tushirishdan oldin baribir odam ko'rib chiqishi kerak.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

TIMEOUT = 3
MAX_OUTPUT = 20_000

_RUNNER = """\
import runpy, socket, sys
def _blocked(*a, **k):
    raise OSError("tarmoq o'chirilgan (sandbox)")
for _n in ("socket", "create_connection", "getaddrinfo", "gethostbyname"):
    setattr(socket, _n, _blocked)
runpy.run_path(sys.argv[1], run_name="__main__")
"""


def run_python(code, timeout=TIMEOUT):
    """(returncode, stdout, stderr). Vaqt tugasa: (-1, "", "vaqt tugadi ...")."""
    env = {k: os.environ[k] for k in ("SYSTEMROOT", "TEMP", "TMP") if k in os.environ}  # boshqa hech narsa (kalitlar, parollar) o'tmaydi
    with tempfile.TemporaryDirectory(prefix="pcep_sbx_") as tmp:
        tmp = Path(tmp)
        (tmp / "runner.py").write_text(_RUNNER, encoding="utf-8")
        (tmp / "snippet.py").write_text(code, encoding="utf-8")
        try:
            r = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", str(tmp / "runner.py"), str(tmp / "snippet.py")],
                capture_output=True, timeout=timeout, env=env, input=b"", cwd=tmp,
            )
        except subprocess.TimeoutExpired:
            return -1, "", f"vaqt tugadi ({timeout} soniya)"
    out = r.stdout[:MAX_OUTPUT].decode("utf-8", "replace").replace("\r\n", "\n").strip()
    err = r.stderr[:MAX_OUTPUT].decode("utf-8", "replace").strip()
    return r.returncode, out, err
