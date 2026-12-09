"""Savolni o'qituvchiga ko'rsatish uchun tavsif (javob kaliti bilan). O'quvchi sahifalariga HECH QACHON berilmaydi."""
from .models import PcepQuestion
from .question_service import DEFAULT_BOTTOM, DEFAULT_TOP, UZ_KEYS, assemble_code

TYPE_LABELS = dict(PcepQuestion.TYPES)
UZ_LABELS = {"javob": "Javob", "nega": "Nega shunday", "xato": "Nega boshqalari xato", "eslab": "Eslab qoling"}


def describe(t, text, code="", options=None, interaction=None, explanation_uz=None, explanation_en="",
             verified=False, needs_review=False, section="", note=""):
    d = {"type": t, "type_label": TYPE_LABELS.get(t, t), "text": text, "code": code, "section": section,
         "verified": verified, "needs_review": needs_review, "note": note,
         "explanation": [(UZ_LABELS[k], (explanation_uz or {}).get(k, "")) for k in UZ_KEYS if (explanation_uz or {}).get(k)],
         "explanation_en": explanation_en, "kind": "choice" if t in ("single", "multiple") else t}
    ix = interaction or {}
    try:
        if t in ("single", "multiple"):
            d["options"] = list(options or [])
        elif t == "match":
            names = {i["id"]: i["text"] for i in ix["items"]}
            d["pairs"] = [{"target": x["text"], "block": names[ix["answer"][x["id"]]], "is_code": bool(x.get("is_code"))} for x in ix["targets"]]
            used = set(ix["answer"].values())
            d["extra"] = [i["text"] for i in ix["items"] if i["id"] not in used]
        elif t == "order":
            names = {i["id"]: i["text"] for i in ix["items"]}
            d["order"] = [names[i] for i in ix["answer"]]
            d["top"], d["bottom"] = ix.get("top_label") or DEFAULT_TOP, ix.get("bottom_label") or DEFAULT_BOTTOM
        elif t == "categorize":
            pre = ix.get("prefilled") or {}
            d["groups"] = [{"label": c["label"], "items": [
                {"text": i["text"], "prefilled": i["id"] in pre, "is_code": bool(i.get("is_code"))}
                for i in ix["items"] if ix["answer"][i["id"]] == c["id"]]} for c in ix["categories"]]
        elif t == "code_gap":
            used = set(ix["answer"].values())
            d["code_filled"] = assemble_code(ix["template"], ix["answer"], ix["blocks"])
            d["template"] = ix["template"]
            d["blocks"] = [{"text": b["text"], "used": b["id"] in used} for b in ix["blocks"]]
            d["solution"], d["result"] = ix.get("solution", ""), ix.get("result", "")
    except (KeyError, TypeError):
        d["broken"] = True
    return d


def describe_data(data):
    """compile_question natijasi (saqlanmagan) uchun."""
    opts = [{"text": o["text"], "correct": o["correct"]} for o in data.get("options", [])]
    return describe(data["type"], data["text"], data["code"], opts, data.get("interaction"), data.get("explanation_uz"),
                    data.get("explanation_en", ""), data.get("verified", False), data.get("needs_review", False),
                    data.get("section", ""), data.get("review_note", ""))


def describe_question(q):
    opts = [{"text": o.text, "correct": o.is_correct} for o in q.options.all()]
    return describe(q.question_type, q.text, q.code, opts, q.interaction, q.explanation_uz, q.explanation_en,
                    q.verified, q.needs_review, q.section, q.review_note)
