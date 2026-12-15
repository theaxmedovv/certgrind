"""2-bosqich: servis qatlami (compile_question / create_or_update / decompile_question)."""
import json
from pathlib import Path

import pytest
from django.core.management import call_command
from django.utils import timezone

from pcep import question_service as qs
from pcep import services
from pcep.models import PcepAttempt, PcepAttemptAnswer, PcepOption, PcepQuestion

pytestmark = pytest.mark.django_db
DATA_DIR = Path(__file__).resolve().parent / "data"

BASE = {"bank": "module", "module": 1, "section": "1.3", "text": "Savol matni?"}
UZ = {"uz_javob": "Javob matni", "uz_nega": "Chunki shunday", "uz_xato": "Boshqalari xato", "uz_eslab": "Eslab qoling"}

SINGLE = {**BASE, "type": "single", "option_a": "a", "option_b": "b", "option_c": "c", "correct": "B", **UZ}
MULTIPLE = {**BASE, "type": "multiple", "text": "Ikkita javobni tanlang (Select two answers.)",
            "option_a": "a", "option_b": "b", "option_c": "c", "option_d": "d", "correct": "A, C", **UZ}
MATCH = {**BASE, "type": "match", "text": "Moslashtiring", "blocks": "Integer\nString\nBoolean\nFloat",
         "targets": "-1_999\n\"x\"\nFalse\n-1.999", "answer": "1\n2\n3\n4", **UZ}
ORDER = {**BASE, "type": "order", "text": "Tartiblang", "blocks": "EXPONENTIATION\nDIVISION\nADDITION", **UZ}
CATEGORIZE = {**BASE, "type": "categorize", "text": "Guruhlang", "blocks": "i_am\nfor\n2nd\n_fun\nFor\nsample\n@home",
              "targets": "Legal ✓\nIllegal ✗", "answer": "1\n2\n2\n1\n1\n1\n2", "prefilled": "6=1\n7=2", **UZ}
CODE_GAP = {**BASE, "type": "code_gap", "text": "Joylang", "blocks": "=\nint(\ninput(\n\"Enter:\" )\n)\n==\nfloat(",
            "template": "version {{1}}{{2}}{{3}}{{4}}{{5}}", "answer": "1\n2\n3\n4\n5", "expected": "", **UZ}
ALL = {"single": SINGLE, "multiple": MULTIPLE, "match": MATCH, "order": ORDER, "categorize": CATEGORIZE, "code_gap": CODE_GAP}


def make(fields, mode="create", **kw):
    data, errs, warns = qs.compile_question(fields, mode=mode, run_code=False, **kw)
    assert not errs, [str(e) for e in errs]
    action, q = qs.create_or_update(data, mode)
    return action, q, warns


def errors_of(fields, **kw):
    return [str(e) for e in qs.compile_question(fields, run_code=False, **kw)[1]]


def warnings_of(fields, **kw):
    return [str(w) for w in qs.compile_question(fields, run_code=False, **kw)[2]]


# ================= har bir tur: Excel qatori -> savol -> baholash -> review =================
RESPONSES = {  # (to'g'ri, xato, qisman, javobsiz) — interaktivlar uchun response; oddiylar alohida
    "match": ({"slots": {"t1": "b1", "t2": "b2", "t3": "b3", "t4": "b4"}}, {"slots": {"t1": "b4", "t2": "b3", "t3": "b2", "t4": "b1"}},
              {"slots": {"t1": "b1", "t2": "b2", "t3": "b4", "t4": "b3"}}, {}),
    "order": ({"order": ["i1", "i2", "i3"]}, {"order": ["i3", "i2", "i1"]}, {"order": ["i1", "i3", "i2"]}, {}),
    "categorize": ({"slots": {"i1": "c1", "i2": "c2", "i3": "c2", "i4": "c1", "i5": "c1"}},
                   {"slots": {"i1": "c2", "i2": "c1", "i3": "c1", "i4": "c2", "i5": "c2"}},
                   {"slots": {"i1": "c1", "i2": "c2", "i3": "c1", "i4": "c1", "i5": "c1"}}, {}),
    "code_gap": ({"slots": {"g1": "b1", "g2": "b2", "g3": "b3", "g4": "b4", "g5": "b5"}},
                 {"slots": {"g1": "b6", "g2": "b7", "g3": "b3", "g4": "b4", "g5": "b5"}},
                 {"slots": {"g1": "b1", "g2": "b2", "g3": "b3", "g4": "b5", "g5": "b4"}}, {}),
}


def _graded(q, response=None, picked=None):
    att = PcepAttempt.objects.create(mode="module", module=q.module, total=1)
    ans = PcepAttemptAnswer.objects.create(attempt=att, question=q, option_order=[o.id for o in q.options.all()] or [],
                                           response=response or {}, selected_option_ids=picked or [])
    services.finish_attempt(att)
    ans.refresh_from_db()
    return att, ans


@pytest.mark.parametrize("t", list(ALL))
def test_type_excel_row_to_question_to_grading_to_review(t, client):
    action, q, warns = make(ALL[t])
    assert action == "create" and q.question_type == t and q.fingerprint
    assert q.explanation_uz == {"javob": "Javob matni", "nega": "Chunki shunday", "xato": "Boshqalari xato", "eslab": "Eslab qoling"}
    assert q.verified is False                                     # standart: tekshirilmagan
    if t in ("single", "multiple"):
        opts = list(q.options.order_by("order"))
        right = [o.id for o in opts if o.is_correct]
        wrong = [o.id for o in opts if not o.is_correct][:len(right)]
        cases = {"right": (right, True), "wrong": (wrong, False), "partial": (right[:1] + wrong[:1], False), "none": ([], False)}
        if t == "single":
            cases["partial"] = (right + wrong[:1], False)           # ortiqcha tanlov ham xato
        for name, (picked, expect) in cases.items():
            _, ans = _graded(q, picked=picked)
            assert ans.is_correct is expect, name
    else:
        right, wrong, partial, none = RESPONSES[t]
        for name, resp, expect in (("right", right, True), ("wrong", wrong, False), ("partial", partial, False), ("none", none, False)):
            _, ans = _graded(q, response=resp)
            assert ans.is_correct is expect, name
        rep = services.slot_report(q, partial)
        assert 0 < rep["ok"] < rep["total"] if t != "categorize" else rep["ok"] <= rep["total"]   # qisman natija ko'rsatiladi, ball yo'q
    # review sahifasi
    att, _ = _graded(q, **({"picked": [o.id for o in q.options.all() if o.is_correct]} if t in ("single", "multiple") else {"response": RESPONSES[t][0]}))
    s = client.session
    s["pcep_attempts"] = [att.id]
    s.save()
    r = client.get(f"/pcep/attempt/{att.id}/review/")
    assert r.status_code == 200
    html = r.content.decode()
    assert "Javob matni" in html and "Chunki shunday" in html and "Eslab qoling" in html


def test_interactive_ids_and_shapes_match_existing_format():
    _, m, _ = make(MATCH)
    assert m.interaction == {"items": [{"id": f"b{i}", "text": x} for i, x in enumerate(["Integer", "String", "Boolean", "Float"], 1)],
                             "targets": [{"id": f"t{i}", "text": x, "is_code": True} for i, x in enumerate(["-1_999", '"x"', "False", "-1.999"], 1)],
                             "answer": {"t1": "b1", "t2": "b2", "t3": "b3", "t4": "b4"}}
    _, o, _ = make({**ORDER, "num": 5})
    assert o.interaction["answer"] == ["i1", "i2", "i3"]
    assert (o.interaction["top_label"], o.interaction["bottom_label"]) == ("Eng yuqori", "Eng past")
    _, c, _ = make(CATEGORIZE)
    assert c.interaction["prefilled"] == {"i6": "c1", "i7": "c2"} and c.interaction["items"][0]["is_code"] is True
    _, g, _ = make(CODE_GAP)
    assert g.interaction["template"] == "version {{g1}}{{g2}}{{g3}}{{g4}}{{g5}}" and g.interaction["alternatives"] == []
    assert g.interaction["solution"] == 'version = int(input("Enter:" ))'       # tushunarli bo'shliqlar bilan
    assert qs.validate_interaction("code_gap", g.interaction) == []


def test_code_gap_multiline_template_with_indent_and_manual_solution():
    f = {**CODE_GAP, "blocks": "for i in range(\n3\n):\nprint(\ni\n)", "template": "{{1}}{{2}}{{3}}\n    {{4}}{{5}}{{6}}",
         "answer": "1\n2\n3\n4\n5\n6", "solution": "for i in range(3):\n    print(i)"}
    _, g, warns = make(f)
    assert g.interaction["template"] == "{{g1}}{{g2}}{{g3}}\n    {{g4}}{{g5}}{{g6}}"
    assert g.interaction["solution"] == "for i in range(3):\n    print(i)" and not warns


def test_mono_and_labels_columns():
    _, m, _ = make({**MATCH, "mono": "yo'q"})
    assert all(not t["is_code"] for t in m.interaction["targets"])
    _, o, _ = make({**ORDER, "num": 7, "top_label": "Katta", "bottom_label": "Kichik"})
    assert (o.interaction["top_label"], o.interaction["bottom_label"]) == ("Katta", "Kichik")


def test_answer_may_be_text_instead_of_number():
    f = {**MATCH, "answer": "Integer\nString\nBoolean\nFloat"}
    _, m, _ = make(f)
    assert m.interaction["answer"] == {"t1": "b1", "t2": "b2", "t3": "b3", "t4": "b4"}


def test_advanced_json_overrides_columns():
    ix = {"items": [{"id": "x1", "text": "A"}, {"id": "x2", "text": "B"}], "answer": ["x2", "x1"]}
    f = {**BASE, "type": "order", "text": "JSON orqali", "blocks": "Ustunlar\nE'tiborsiz", "ix_json": json.dumps(ix)}
    _, q, warns = make(f)
    assert q.interaction == ix
    assert any("e'tiborga olinmadi" in str(w) for w in warns)


# ================= tekshiruv qoidalari: har biri aniq xabar va ustun bilan =================
def mod(base, **kw):
    out = {**base, **kw}
    return {k: v for k, v in out.items() if v is not None}


RULES = [
    # (maydonlar, xabar bo'lagi, ustun)
    (mod(SINGLE, type="matrix"), "noto'g'ri tur", "Tur"),
    (mod(SINGLE, type=""), "Tur ko'rsatilmagan", "Tur"),
    (mod(SINGLE, text="  "), "Savol matni bo'sh", "Savol matni"),
    (mod(SINGLE, bank="bank"), "noto'g'ri", "Bank"),
    (mod(SINGLE, module=7), "7-modul yo'q", "Modul"),      # qo'shimcha modul avval «Modullar» sahifasida qo'shiladi
    (mod(SINGLE, module=0), "1 dan boshlanadi", "Modul"),
    (mod(SINGLE, module="x"), "noto'g'ri", "Modul"),
    (mod(SINGLE, module=2), "1-modulga tegishli", "Modul"),
    (mod(SINGLE, section="9.9"), "noto'g'ri bo'lim", "Bo'lim"),
    (mod(SINGLE, section=""), "Bo'lim ko'rsatilmagan", "Bo'lim"),
    (mod(SINGLE, num="abc"), "№ butun son", "№"),
    (mod(SINGLE, num=0), "1 dan kichik", "№"),
    (mod(SINGLE, needs_review="balki"), "ha yoki yo'q", "Tekshirish kerak"),
    (mod(SINGLE, verified="?"), "ha yoki yo'q", "Tekshirilgan"),
    # single / multiple
    (mod(SINGLE, option_b=None, option_c=None), "Kamida 2 ta variant", "Variant A"),
    (mod(SINGLE, correct=""), "To'g'ri javob ko'rsatilmagan", "To'g'ri javob(lar)"),
    (mod(SINGLE, correct="A, B"), "aynan bitta", "To'g'ri javob(lar)"),
    (mod(SINGLE, correct="Z"), "variant harfi emas", "To'g'ri javob(lar)"),
    (mod(SINGLE, correct="D"), "Variant D bo'sh", "To'g'ri javob(lar)"),
    (mod(MULTIPLE, correct="A"), "kamida 2 ta bo'lishi kerak", "To'g'ri javob(lar)"),
    # match
    (mod(MATCH, blocks="Integer"), "Kamida 2 ta blok", "Bloklar"),
    (mod(MATCH, targets="1"), "Kamida 2 ta katakcha", "Katakchalar / Toifalar"),
    (mod(MATCH, answer=""), "Javob bo'sh", "Javob"),
    (mod(MATCH, answer="1\n2\n3"), "Javoblar soni (3) katakchalar soniga (4)", "Javob"),
    (mod(MATCH, answer="1\n2\n3\n9"), "topilmadi", "Javob"),
    (mod(MATCH, answer="1\n1\n3\n4"), "ikki katakchaga berilgan", "Javob"),
    # order
    (mod(ORDER, blocks="A"), "Kamida 2 ta element", "Bloklar"),
    (mod(ORDER, blocks="A\nB\nA"), "takrorlanmasligi", "Bloklar"),
    # categorize
    (mod(CATEGORIZE, targets="Faqat bitta"), "Kamida 2 ta toifa", "Katakchalar / Toifalar"),
    (mod(CATEGORIZE, targets="A\nA"), "takrorlanmasligi", "Katakchalar / Toifalar"),
    (mod(CATEGORIZE, answer="1\n2"), "Javoblar soni (2) elementlar soniga (7)", "Javob"),
    (mod(CATEGORIZE, answer="1\n2\n2\n1\n1\n1\n5"), "topilmadi", "Javob"),
    (mod(CATEGORIZE, prefilled="6=2"), "Javob qatorida", "Oldindan joylangan"),
    (mod(CATEGORIZE, prefilled="hammasi"), "Format: element_raqami=toifa_raqami", "Oldindan joylangan"),
    (mod(CATEGORIZE, prefilled="9=1"), "elementlar 1 dan 7 gacha", "Oldindan joylangan"),
    (mod(CATEGORIZE, prefilled="6=1\n6=1"), "ikki marta", "Oldindan joylangan"),
    # code_gap
    (mod(CODE_GAP, blocks=""), "bo'laklari (bloklar) kiritilmagan", "Bloklar"),
    (mod(CODE_GAP, template=""), "Kod shabloni bo'sh", "Kod shabloni"),
    (mod(CODE_GAP, template="x = 1"), "birorta ham katak", "Kod shabloni"),
    (mod(CODE_GAP, template="{{1}}{{3}}", answer="1\n2"), "1 dan ketma-ket", "Kod shabloni"),
    (mod(CODE_GAP, template="{{1}}{{1}}", answer="1\n2"), "bir necha marta", "Kod shabloni"),
    (mod(CODE_GAP, template="{{a}}"), "faqat raqam", "Kod shabloni"),
    (mod(CODE_GAP, answer="1\n2\n3"), "Javoblar soni (3) kataklar soniga (5)", "Javob"),
    (mod(CODE_GAP, answer="1\n2\n3\n4\n4"), "ikki katakka berilgan", "Javob"),
    (mod(CODE_GAP, answer="1\n2\n3\n4\nyo'q-blok"), "topilmadi", "Javob"),
    (mod(CODE_GAP, mono="balki", type="match", blocks="A\nB", targets="1\n2", answer="1\n2"), "ha yoki yo'q", "Kod shriftida (ha/yo'q)"),
    (mod(MATCH, ix_json="{buzuq"), "JSON o'qilmadi", "Interaktiv JSON (ilg'or)"),
    (mod(ORDER, ix_json='{"items": [], "answer": []}'), "kamida 2 ta element", "Interaktiv JSON (ilg'or)"),
]


@pytest.mark.parametrize("fields,msg,column", RULES, ids=[f"{i}-{r[1][:28]}" for i, r in enumerate(RULES)])
def test_validation_rule(fields, msg, column):
    data, errs, _ = qs.compile_question(fields, run_code=False)
    assert errs, "xato kutilgan edi"
    assert any(msg in e.message for e in errs), [str(e) for e in errs]
    assert any(e.column == column for e in errs if msg in e.message), [(e.column, e.message) for e in errs]
    assert data["action"] is None
    assert PcepQuestion.objects.count() == 0


def test_valid_samples_have_no_errors_or_warnings():
    for t, f in ALL.items():
        data, errs, warns = qs.compile_question(f, run_code=False)
        assert not errs and not warns, (t, [str(x) for x in errs + warns])


def test_select_two_hint_mismatch_warns():
    w = warnings_of(mod(MULTIPLE, correct="A, B, C"))
    assert any("Select two" in x and "3 ta to'g'ri" in x for x in w)
    assert not warnings_of(MULTIPLE)                                   # mos bo'lsa jim
    assert any("Select two" in x for x in warnings_of(mod(SINGLE, text="Pick (Select two answers.)")))


def test_wrong_type_columns_are_warned_not_silently_used():
    w = warnings_of(mod(SINGLE, blocks="X\nY"))
    assert any("Bloklar" in x and "ishlatilmaydi" in x for x in w)


def test_duplicate_option_texts_warn():
    assert any("bir xil matn" in x for x in warnings_of(mod(SINGLE, option_c="a")))


def test_internal_error_blocks_unsafe_interaction():
    # tur interaktiv, JSON esa boshqa tur tuzilmasi: baribir xato
    errs = errors_of({**BASE, "type": "match", "ix_json": json.dumps({"items": [{"id": "a", "text": "x"}], "answer": ["a"]})})
    assert errs


def test_letters_may_be_glued_or_separated_by_semicolon_and_numbers_from_excel_are_ok():
    _, q, _ = make({**MULTIPLE, "correct": "AC", "module": 1.0, "num": 3.0})
    assert [o.is_correct for o in q.options.order_by("order")] == [True, False, True, False] and q.source_ref == "3"
    _, q2, _ = make({**MULTIPLE, "text": "Boshqa; (Select two answers.)", "correct": "B;D"})
    assert [o.is_correct for o in q2.options.order_by("order")] == [False, True, False, True]


# ================= № avtomatik va band; takror =================
def test_auto_number_next_free_in_bank_and_module():
    make({**SINGLE, "num": 5, "text": "A"})
    make({**SINGLE, "module": 2, "section": "2.1", "num": 9, "text": "B"})
    _, q, _ = make({**SINGLE, "text": "C"})
    assert q.source_ref == "6"                                         # 1-modul: keyingi bo'sh
    data, errs, _ = qs.compile_question({**SINGLE, "module": 2, "section": "2.1", "text": "D"}, run_code=False)
    assert data["num"] == 10 and data["num_auto"] is True and not errs
    # practice banki modulga bog'liq emas
    make({**SINGLE, "bank": "practice", "num": 4, "text": "E"})
    assert qs.compile_question({**SINGLE, "bank": "practice", "module": 2, "section": "2.1", "text": "F"}, run_code=False)[0]["num"] == 5


def test_taken_number_with_other_text_is_error_with_message():
    make({**SINGLE, "num": 5, "text": "Birinchi"})
    errs = errors_of({**SINGLE, "num": 5, "text": "Butunlay boshqa"})
    assert any("№ 5 band" in e and "matni boshqa" in e for e in errs)
    assert any(e.startswith("№:") for e in errs)                      # ustun ko'rsatilgan


def test_same_number_in_other_module_or_bank_is_free():
    make({**SINGLE, "num": 5, "text": "A"})
    assert not errors_of({**SINGLE, "module": 2, "section": "2.1", "num": 5, "text": "B"})
    assert not errors_of({**SINGLE, "bank": "final", "num": 5, "text": "C"})


def test_fingerprint_duplicate_is_reported_with_existing_id_and_not_created():
    _, first, _ = make({**SINGLE, "num": 1})
    data, errs, warns = qs.compile_question({**SINGLE, "num": 2, "text": "Savol   matni?"}, run_code=False)   # bo'shliq farqi
    assert not errs and data["action"] == "duplicate" and data["existing_id"] == first.id
    assert any("Takror" in str(w) and f"#{first.id}" in str(w) for w in warns)
    action, q = qs.create_or_update(data, "create")
    assert action == "duplicate" and q.id == first.id and PcepQuestion.objects.count() == 1


def test_batch_detects_in_file_duplicates_and_number_clashes():
    b = qs.BatchContext()
    d1, e1, _ = qs.compile_question({**SINGLE, "num": 1}, run_code=False, batch=b)
    d2, e2, w2 = qs.compile_question({**SINGLE, "num": 2}, run_code=False, batch=b)       # xuddi shu savol
    d3, e3, _ = qs.compile_question({**SINGLE, "num": 1, "text": "Boshqa savol"}, run_code=False, batch=b)
    assert d1["action"] == "create" and d2["action"] == "duplicate" and any("shu faylda" in str(w) for w in w2)
    assert e3 and "shu faylda boshqa qatorda" in str(e3[0])
    # ikki avto-raqam bir-birini bosmaydi
    b = qs.BatchContext()
    n1 = qs.compile_question({**SINGLE, "text": "X1"}, run_code=False, batch=b)[0]["num"]
    n2 = qs.compile_question({**SINGLE, "text": "X2"}, run_code=False, batch=b)[0]["num"]
    assert (n1, n2) == (1, 2)


def test_create_or_update_rechecks_database_before_writing():
    data, errs, _ = qs.compile_question({**SINGLE, "num": 3}, run_code=False)
    make({**SINGLE, "num": 3, "text": "Oradan kirdi"})                # kompilyatsiyadan keyin band qilindi
    with pytest.raises(qs.QuestionError, match="band"):
        qs.create_or_update(data, "create")


# ================= tekshirilganlik =================
def test_verified_default_false_and_author_flag():
    assert make(SINGLE)[1].verified is False
    assert make({**MATCH, "verified": "ha"})[1].verified is True
    assert make({**ORDER, "num": 4, "verified": "yo'q"})[1].verified is False


def test_code_gap_expected_result_verified_by_running_in_sandbox():
    f = {**CODE_GAP, "blocks": "print(\n\"salom\"\n)", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3", "expected": "salom"}
    data, errs, warns = qs.compile_question(f)                          # run_code=True (standart)
    assert not errs and data["verified"] is True and not warns


def test_code_gap_wrong_expected_result_warns_and_stays_unverified():
    f = {**CODE_GAP, "blocks": "print(\n\"salom\"\n)", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3", "expected": "xayr"}
    data, errs, warns = qs.compile_question(f)
    assert not errs and data["verified"] is False
    assert any("natija boshqacha" in str(w) and "salom" in str(w) for w in warns)


def test_code_gap_crashing_code_warns_and_never_hangs():
    f = {**CODE_GAP, "blocks": "1/0", "template": "{{1}}", "answer": "1", "expected": "x"}
    data, _, warns = qs.compile_question(f)
    assert data["verified"] is False and any("xato bilan to'xtadi" in str(w) for w in warns)
    f2 = {**CODE_GAP, "blocks": "while True: pass", "template": "{{1}}", "answer": "1", "expected": "x"}
    data, _, warns = qs.compile_question(f2)
    assert data["verified"] is False and any("xato bilan to'xtadi" in str(w) and "vaqt tugadi" in str(w) for w in warns)


def test_code_gap_without_expected_is_not_auto_verified_and_not_run():
    data, _, _ = qs.compile_question(CODE_GAP)
    assert data["verified"] is False


def test_other_types_never_auto_verified():
    for t in ("match", "order", "categorize", "single", "multiple"):
        assert qs.compile_question(ALL[t], run_code=True)[0]["verified"] is False


# ================= yangilash (--update) mantiqi =================
def test_update_mode_unchanged_update_and_keeps_option_ids():
    _, q, _ = make({**SINGLE, "num": 1})
    ids = list(q.options.order_by("order").values_list("id", flat=True))
    data, errs, _ = qs.compile_question({**SINGLE, "num": 1}, mode="update", run_code=False)
    assert data["action"] == "unchanged"
    f = {**SINGLE, "num": 1, "option_a": "a (tuzatildi)", "correct": "C"}
    data, errs, _ = qs.compile_question(f, mode="update", run_code=False)
    assert not errs and data["action"] == "update" and data["existing_id"] == q.id
    action, q2 = qs.create_or_update(data, "update")
    assert action == "update" and q2.id == q.id
    assert list(q2.options.order_by("order").values_list("id", flat=True))[:3] == ids         # variant id lari saqlandi
    assert [o.is_correct for o in q2.options.order_by("order")] == [False, False, True]
    assert PcepQuestion.objects.count() == 1 and PcepOption.objects.filter(question=q2).count() == 3


def test_update_without_uz_columns_keeps_existing_explanations():
    _, q, _ = make({**SINGLE, "num": 1})
    f = {k: v for k, v in SINGLE.items() if not k.startswith("uz_")}
    f.update(num=1, text=SINGLE["text"], explanation_en="Yangi EN")
    data, _, _ = qs.compile_question(f, mode="update", run_code=False)
    qs.create_or_update(data, "update")
    q.refresh_from_db()
    assert q.explanation_uz["javob"] == "Javob matni" and q.explanation_en == "Yangi EN"
    # ustun BOR-u bo'sh bo'lsa — tozalash
    f2 = {**f, "uz_eslab": ""}
    data, _, _ = qs.compile_question(f2, mode="update", run_code=False)
    qs.create_or_update(data, "update")
    q.refresh_from_db()
    assert "eslab" not in q.explanation_uz and q.explanation_uz["javob"] == "Javob matni"


def test_update_keeps_interaction_ids_when_content_same_and_changes_when_different():
    _, q, _ = make(MATCH)
    PcepQuestion.objects.filter(pk=q.pk).update(interaction={**q.interaction, "items": [{**i, "id": "z" + i["id"]} for i in q.interaction["items"]],
                                                              "answer": {k: "z" + v for k, v in q.interaction["answer"].items()}})
    data, _, _ = qs.compile_question({**MATCH, "num": q.source_ref}, mode="update", run_code=False)
    assert data["action"] == "unchanged"                                 # id lar boshqa, mazmun bir xil
    data, _, _ = qs.compile_question({**MATCH, "num": q.source_ref, "answer": "2\n1\n3\n4"}, mode="update", run_code=False)
    assert data["action"] == "update"
    qs.create_or_update(data, "update")
    q.refresh_from_db()
    assert q.interaction["answer"]["t1"] == "b2"


def test_update_can_change_type_and_drops_old_data():
    _, q, _ = make({**SINGLE, "num": 1})
    f = {**BASE, "type": "order", "num": 1, "blocks": "A\nB", "text": "Savol matni?"}
    data, errs, _ = qs.compile_question(f, mode="update", run_code=False)
    assert not errs
    qs.create_or_update(data, "update")
    q.refresh_from_db()
    assert q.question_type == "order" and q.options.count() == 0 and q.interaction["answer"] == ["i1", "i2"]


def test_update_number_taken_by_other_question_with_same_text_is_error():
    make({**SINGLE, "num": 1, "text": "Bir"})
    make({**SINGLE, "num": 2, "text": "Ikki"})
    errs = errors_of({**SINGLE, "num": 2, "text": "Bir"}, mode="update")
    assert errs and "Bu matn" in str(errs[0])


def test_editing_existing_question_by_pk():
    _, q, _ = make({**SINGLE, "num": 1})
    data, errs, _ = qs.compile_question({**SINGLE, "num": 1, "text": "Tahrirlangan matn"}, mode="update", editing=q.pk, run_code=False)
    assert not errs and data["action"] == "update"
    # boshqa savolning matnini berish — takror xatosi
    _, other, _ = make({**SINGLE, "num": 2, "text": "Boshqa savol"})
    data, errs, _ = qs.compile_question({**SINGLE, "num": 2, "text": SINGLE["text"]}, mode="update", editing=other.pk, run_code=False)
    assert any("allaqachon bor" in str(e) for e in errs)


# ================= decompile =================
def test_decompile_choice_question():
    _, q, _ = make({**MULTIPLE, "verified": "ha", "needs_review": "ha", "note": "Izoh"})
    f = qs.decompile_question(q)
    assert (f["option_a"], f["option_c"], f["correct"], f["verified"], f["needs_review"], f["note"]) == ("a", "c", "A, C", "ha", "ha", "Izoh")
    assert f["uz_javob"] == "Javob matni" and f["module"] == 1 and f["num"] == 1


@pytest.mark.parametrize("t", ["match", "order", "categorize", "code_gap"])
def test_decompile_interactive_uses_plain_columns_and_roundtrips(t):
    _, q, _ = make(ALL[t])
    f = qs.decompile_question(q)
    assert "ix_json" not in f, f"{t} oddiy ustunlarga o'girilishi kerak"
    data, errs, warns = qs.compile_question(f, mode="update", run_code=False)
    assert not errs and data["action"] == "unchanged", (t, [str(e) for e in errs], data["action"])


def test_decompile_falls_back_to_json_when_columns_cannot_express():
    _, q, _ = make(CODE_GAP)
    ix = dict(q.interaction, alternatives=[{"g1": "b6", "g2": "b2", "g3": "b3", "g4": "b4", "g5": "b5"}])
    PcepQuestion.objects.filter(pk=q.pk).update(interaction=ix)
    q.refresh_from_db()
    f = qs.decompile_question(q)
    assert json.loads(f["ix_json"]) == ix
    data, errs, _ = qs.compile_question(f, mode="update", run_code=False)
    assert not errs and data["action"] == "unchanged"


def test_decompile_mixed_is_code_falls_back_to_json():
    _, q, _ = make(MATCH)
    ix = json.loads(json.dumps(q.interaction))
    ix["targets"][0]["is_code"] = False
    PcepQuestion.objects.filter(pk=q.pk).update(interaction=ix)
    q.refresh_from_db()
    assert "ix_json" in qs.decompile_question(q)


# ================= haqiqiy ma'lumotlarda aylanib o'tish =================
def test_roundtrip_over_real_repo_data_changes_nothing():
    call_command("import_pcep", str(DATA_DIR))
    before = {q.id: (q.interaction, q.text, q.fingerprint, q.explanation_uz, q.verified,
                     [(o.id, o.text, o.is_correct) for o in q.options.all()]) for q in PcepQuestion.objects.all()}
    assert len(before) > 100
    fallbacks, actions = [], {}
    batch = qs.BatchContext()
    for q in PcepQuestion.objects.select_related("module").order_by("id"):
        f = qs.decompile_question(q)
        if "ix_json" in f:
            fallbacks.append(q.id)
        data, errs, warns = qs.compile_question(f, mode="update", run_code=False, batch=batch)
        assert not errs, (q.id, q.question_type, [str(e) for e in errs])
        actions[data["action"]] = actions.get(data["action"], 0) + 1
        qs.create_or_update(data, "update")
    assert actions == {"unchanged": len(before)}, actions
    after = {q.id: (q.interaction, q.text, q.fingerprint, q.explanation_uz, q.verified,
                    [(o.id, o.text, o.is_correct) for o in q.options.all()]) for q in PcepQuestion.objects.all()}
    assert after == before
    assert not fallbacks, f"ustunlarga o'tmagan interaktivlar: {fallbacks}"


# ================= interaktivni to'g'ridan-to'g'ri yaratish =================
def test_create_from_interaction_creates_directly_without_placeholder_and_is_idempotent():
    items = json.loads((DATA_DIR / "interactive.json").read_text(encoding="utf-8"))
    it = next(i for i in items if i["type"] == "match" and i["bank"] == "module")
    action, q = qs.create_from_interaction(it)
    assert action == "create" and q.question_type == "match" and q.options.count() == 0
    assert q.source_ref == it["ref"] and q.module.number == it["module"] and q.explanation_uz == it["explanation_uz"]
    assert qs.create_from_interaction(it)[0] == "duplicate" and PcepQuestion.objects.count() == 1


def test_convert_interactive_creates_missing_questions_directly(tmp_path):
    items = json.loads((DATA_DIR / "interactive.json").read_text(encoding="utf-8"))
    f = tmp_path / "ix.json"
    f.write_text(json.dumps(items[:3]), encoding="utf-8")
    call_command("convert_interactive", path=str(f))          # bazada hech narsa yo'q
    assert PcepQuestion.objects.count() == 3
    assert not PcepOption.objects.exists()                    # placeholder variantlar yo'q
    assert all(q.question_type in PcepQuestion.INTERACTIVE for q in PcepQuestion.objects.all())


def test_header_matching_tolerates_apostrophes_and_case():
    assert qs.header_key("TO’G'RI JAVOB(LAR)") == "correct" and qs.header_key("  Bo`lim ") == "section"
    assert qs.header_key("Kod shriftida (ha/yo‘q)") == "mono"
    assert qs.header_key("№") == "num" and qs.header_key("Noma'lum") is None


def test_interactive_duplicate_detected_by_content_even_if_ids_and_order_differ():
    """Bazadagi order savol items ni boshqa tartibda/id bilan saqlagan (haqiqiy JSON shunday), lekin mazmuni bir xil."""
    _, q, _ = make({**ORDER, "num": 1})
    PcepQuestion.objects.filter(pk=q.pk).update(interaction={
        "items": [{"id": "i1", "text": "ADDITION"}, {"id": "i2", "text": "DIVISION"}, {"id": "i3", "text": "EXPONENTIATION"}],
        "answer": ["i3", "i2", "i1"], "top_label": "Eng yuqori", "bottom_label": "Eng past"})
    data, errs, _ = qs.compile_question({**ORDER, "num": 1}, run_code=False)
    assert not errs and data["action"] == "duplicate" and data["existing_id"] == q.id            # xato emas: takror
    data, errs, _ = qs.compile_question({**ORDER, "num": 9}, run_code=False)                      # boshqa raqam bilan ham
    assert not errs and data["action"] == "duplicate"
    data, errs, _ = qs.compile_question({**ORDER, "num": 9, "blocks": "ADDITION\nDIVISION\nEXPONENTIATION"}, run_code=False)
    assert not errs and data["action"] == "create"                                                # tartib boshqa = boshqa savol


def test_empty_explanation_values_in_database_count_as_absent():
    """Haqiqiy bazada 6 ta savolda explanation_uz={'xato': ''} turibdi: bu 'o'zgarish' emas."""
    _, q, _ = make({**SINGLE, "num": 1})
    PcepQuestion.objects.filter(pk=q.pk).update(explanation_uz={**q.explanation_uz, "xato": ""})
    q.refresh_from_db()
    data, errs, _ = qs.compile_question({**qs.decompile_question(q)}, mode="update", run_code=False)
    assert not errs and data["action"] == "unchanged"
