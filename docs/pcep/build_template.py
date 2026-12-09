"""Excel shablonini qayta yaratadi: docs/pcep/pcep_savollar_shablon.xlsx

    python docs/pcep/build_template.py

Shablon kodda quriladi (pcep/excel_io.py: template_workbook; matn: pcep/guide.py; namunalar: pcep/template_samples.py).
O'qituvchi uni /panel/pcep/savollar/shablon/ sahifasidan ham yuklab oladi — ikkalasi bir xil.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()
from pcep.excel_io import template_workbook  # noqa: E402

out = Path(__file__).with_name("pcep_savollar_shablon.xlsx")
template_workbook().save(out)
print(f"Yozildi: {out} ({out.stat().st_size} bayt)")
