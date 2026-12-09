"""Bazadagi hamma PCEP savollarini (variantlar, explanation_uz, verified, needs_review bilan) JSON'ga eksport qiladi.

Faqat O'QIYDI, bazaga hech narsa yozmaydi.

    python docs/pcep/backup_export.py            ->  docs/pcep/backup/pcep_questions_<sana>.json
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from pcep.models import PcepModule, PcepQuestion  # noqa: E402


def main():
    out_dir = ROOT / "docs" / "pcep" / "backup"
    out_dir.mkdir(parents=True, exist_ok=True)
    modules = [{"number": m.number, "title": m.title, "exam_weight": m.exam_weight} for m in PcepModule.objects.order_by("number")]
    questions = []
    for q in PcepQuestion.objects.select_related("module").prefetch_related("options").order_by("id"):
        questions.append({
            "id": q.id,
            "bank": q.bank,
            "module": q.module.number if q.module_id else None,
            "section": q.section,
            "text": q.text,
            "code": q.code,
            "image": q.image.name if q.image else "",
            "question_type": q.question_type,
            "interaction": q.interaction,
            "source_file": q.source_file,
            "source_ref": q.source_ref,
            "converted_from": q.converted_from,
            "explanation_uz": q.explanation_uz,
            "explanation_en": q.explanation_en,
            "fingerprint": q.fingerprint,
            "verified": q.verified,
            "needs_review": q.needs_review,
            "review_note": q.review_note,
            "options": [{"id": o.id, "text": o.text, "is_correct": o.is_correct, "order": o.order} for o in q.options.all()],
        })
    data = {"exported_at": datetime.now().isoformat(timespec="seconds"), "modules": modules, "count": len(questions), "questions": questions}
    path = out_dir / f"pcep_questions_{datetime.now():%Y%m%d_%H%M%S}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(questions)} ta savol -> {path} ({path.stat().st_size} bayt)")


if __name__ == "__main__":
    main()
