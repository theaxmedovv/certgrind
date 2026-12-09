"""1-bosqich: fingerprint, importer tuzatishlari, sandbox, eval/exec yo'qligi."""
import ast
import io
import json
import time
from pathlib import Path

import pytest
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError

from pcep.fingerprint import fingerprint, question_fingerprint
from pcep.management.commands.import_pcep import parse_item
from pcep.models import PcepModule, PcepQuestion
from pcep.sandbox import run_python

PCEP_DIR = Path(__file__).resolve().parent
pytestmark = pytest.mark.django_db


def run(*a, **k):
    buf = io.StringIO()
    call_command(*a, stdout=buf, **k)
    return buf.getvalue()


def item(**kw):
    base = {"bank": "module", "module": 1, "num": 1, "section": "1.1", "text": "Savol?", "code": "", "type": "single",
            "options": [{"text": "a", "correct": True}, {"text": "b", "correct": False}]}
    base.update(kw)
    return base


def NOIX(tmp_path):
    """Bo'sh interaktiv fayl (import oxirida repodagi interactive.json qo'llanmasligi uchun)."""
    d = tmp_path / "_ix"
    d.mkdir(exist_ok=True)
    return str(write(d, [], "ix.json"))


def write(tmp_path, items, name="q.json"):
    f = tmp_path / name
    f.write_text(json.dumps(items), encoding="utf-8")
    return f


# ---------- fingerprint ----------
def test_save_fills_empty_fingerprint_with_import_formula():
    q = PcepQuestion.objects.create(bank="module", text="Savol  matni", code="x = 1\n")
    assert q.fingerprint == fingerprint("module", "Savol matni", "x = 1")


def test_two_questions_in_a_row_without_fingerprint():
    a = PcepQuestion.objects.create(bank="module", text="A")
    b = PcepQuestion.objects.create(bank="module", text="B")
    assert a.fingerprint and b.fingerprint and a.fingerprint != b.fingerprint


def test_interactive_fingerprint_uses_interaction_json():
    ix = {"items": [{"id": "i1", "text": "a"}, {"id": "i2", "text": "b"}], "answer": ["i1", "i2"]}
    q = PcepQuestion.objects.create(bank="module", text="T", question_type="order", interaction=ix)
    assert q.fingerprint == question_fingerprint("module", "T", "", "order", ix)
    assert q.fingerprint != fingerprint("module", "T", "")


@pytest.fixture
def staff_client(client):
    u = get_user_model().objects.create_superuser("adm", "a@a.uz", "pw12345!")
    client.force_login(u)
    return client


def _admin_post(client, text, **extra):
    data = {"bank": "module", "section": "", "text": text, "code": "", "question_type": "single", "interaction": "{}",
            "explanation_uz": "{}", "source_file": "", "source_ref": "", "converted_from": "", "explanation_en": "",
            "review_note": "", "options-TOTAL_FORMS": "0", "options-INITIAL_FORMS": "0",
            "options-MIN_NUM_FORMS": "0", "options-MAX_NUM_FORMS": "1000"}
    data.update(extra)
    return client.post("/admin/pcep/pcepquestion/add/", data)


def test_admin_adds_two_questions_in_a_row(staff_client):
    r1 = _admin_post(staff_client, "Birinchi savol")
    r2 = _admin_post(staff_client, "Ikkinchi savol")
    assert r1.status_code == 302 and r2.status_code == 302        # IntegrityError emas
    assert PcepQuestion.objects.count() == 2
    assert all(PcepQuestion.objects.values_list("fingerprint", flat=True))


def test_admin_duplicate_gives_clear_error_with_link(staff_client):
    first = PcepQuestion.objects.create(bank="module", text="Takror savol")
    r = _admin_post(staff_client, "Takror   savol")                 # bo'shliq farqi — baribir takror
    assert r.status_code == 200
    html = r.content.decode()
    assert "allaqachon bor" in html and f"/admin/pcep/pcepquestion/{first.pk}/change/" in html
    assert PcepQuestion.objects.count() == 1


def test_data_migration_fills_only_empty_fingerprints():
    import importlib
    mig = importlib.import_module("pcep.migrations.0004_fill_empty_fingerprints")
    keep = PcepQuestion.objects.create(bank="module", text="Bor", fingerprint="eski-qiymat")
    PcepQuestion.objects.bulk_create([PcepQuestion(bank="module", text="Bo'sh 1", fingerprint=""),])
    PcepQuestion.objects.filter(text="Bo'sh 1").update(fingerprint="")
    mig.fill(__import__("django.apps", fromlist=["apps"]).apps, None)
    keep.refresh_from_db()
    assert keep.fingerprint == "eski-qiymat"
    assert PcepQuestion.objects.get(text="Bo'sh 1").fingerprint == fingerprint("module", "Bo'sh 1", "")


def test_data_migration_handles_collision():
    import importlib
    from django.apps import apps
    mig = importlib.import_module("pcep.migrations.0004_fill_empty_fingerprints")
    PcepQuestion.objects.create(bank="module", text="Bir xil")
    PcepQuestion.objects.bulk_create([PcepQuestion(bank="module", text="Bir xil", fingerprint="")])
    mig.fill(apps, None)
    fps = list(PcepQuestion.objects.values_list("fingerprint", flat=True))
    assert len(fps) == len(set(fps)) == 2 and all(fps)


# ---------- import_pcep ----------
def test_import_reads_explanation_uz_and_verified(tmp_path):
    uz = {"javob": "A", "nega": "Chunki", "xato": "Boshqalar xato", "eslab": "Eslang"}
    f = write(tmp_path, [item(explanation_uz=uz, verified=True)])
    out = run("import_pcep", str(f), interactive_path=NOIX(tmp_path))
    assert "xato: 0" in out
    q = PcepQuestion.objects.get()
    assert q.explanation_uz == uz and q.verified is True


def test_import_default_verified_false_and_uz_empty(tmp_path):
    run("import_pcep", str(write(tmp_path, [item()])), interactive_path=NOIX(tmp_path))
    q = PcepQuestion.objects.get()
    assert q.verified is False and q.explanation_uz == {}


@pytest.mark.parametrize("bad,msg", [
    ({"explanation_uz": "matn"}, "explanation_uz obyekt"),
    ({"explanation_uz": {"foo": "x"}}, "noma'lum kalit: foo"),
    ({"explanation_uz": {"javob": 5}}, "qiymatlari matn"),
    ({"verified": "ha"}, "verified true yoki false"),
])
def test_parse_item_rejects_bad_uz_and_verified(bad, msg):
    with pytest.raises(ValueError, match=msg):
        parse_item(item(**bad))


def test_taken_number_with_different_text_is_error_not_silent_skip(tmp_path):
    run("import_pcep", str(write(tmp_path, [item(text="Birinchi")])), interactive_path=NOIX(tmp_path))
    other = tmp_path / "other"
    other.mkdir()
    out = run("import_pcep", str(write(other, [item(text="Butunlay boshqa matn")])), interactive_path=NOIX(tmp_path))
    assert "xato: 1" in out and "band" in out and "QO'SHILMADI" in out and "takror: 0" in out
    assert PcepQuestion.objects.count() == 1


def test_same_fingerprint_is_still_plain_duplicate(tmp_path):
    f = write(tmp_path, [item()])
    run("import_pcep", str(f), interactive_path=NOIX(tmp_path))
    out = run("import_pcep", str(f), interactive_path=NOIX(tmp_path))
    assert "takror: 1" in out and "xato: 0" in out


def test_conflict_inside_one_file_detected_in_dry_run(tmp_path):
    f = write(tmp_path, [item(text="Bir"), item(text="Ikki")])      # bir xil № ikki xil matn
    out = run("import_pcep", str(f), "--dry-run")
    assert "xato: 1" in out and "ikki marta" in out
    assert PcepQuestion.objects.count() == 0


def test_dry_run_does_not_touch_database_including_modules(tmp_path):
    assert PcepModule.objects.count() == 0
    out = run("import_pcep", str(PCEP_DIR / "data"), "--dry-run")
    assert "yozilmadi" in out and "xato: 0" in out
    assert PcepModule.objects.count() == 0 and PcepQuestion.objects.count() == 0


def test_dry_run_leaves_existing_modules_unchanged(tmp_path):
    PcepModule.objects.create(number=1, title="Mening nomim", exam_weight=99)
    run("import_pcep", str(PCEP_DIR / "data"), "--dry-run")
    m = PcepModule.objects.get(number=1)
    assert (m.title, m.exam_weight) == ("Mening nomim", 99) and PcepModule.objects.count() == 1


def test_import_path_option_and_missing_path_error(tmp_path):
    f = write(tmp_path, [item()])
    assert "xato: 0" in run("import_pcep", path_opt=str(f), interactive_path=NOIX(tmp_path))
    with pytest.raises(CommandError):
        run("import_pcep")


# ---------- convert_interactive --path ----------
def test_convert_interactive_accepts_path(tmp_path):
    run("import_pcep", str(PCEP_DIR / "data"))
    q = PcepQuestion.objects.filter(question_type="match").first()
    defs = [{"bank": q.bank, "module": q.module.number if q.module_id else None, "ref": q.source_ref, "type": "match", "text": "Yangi matn",
             "interaction": q.interaction, "explanation_uz": {"javob": "Sinov"}, "verify": {}}]
    f = write(tmp_path, defs, "my.json")
    out = run("convert_interactive", path=str(f))
    assert "1 noyob savol" in out
    q.refresh_from_db()
    assert q.text == "Yangi matn" and q.explanation_uz == {"javob": "Sinov"}


def test_convert_interactive_explicit_missing_path_is_error(tmp_path):
    with pytest.raises(CommandError):
        run("convert_interactive", path=str(tmp_path / "yoq.json"))


def test_match_verification_is_literal_only_no_code_execution(tmp_path):
    from pcep.management.commands.convert_interactive import verify_item
    marker = tmp_path / "hacked.txt"
    evil = f"__import__('pathlib').Path(r'{marker}').write_text('x')"
    item_ = {"type": "match", "verify": {}, "interaction": {
        "items": [{"id": "b1", "text": "Integer"}], "targets": [{"id": "t1", "text": evil}], "answer": {"t1": "b1"}}}
    ok, _ = verify_item(item_)
    assert ok is False and not marker.exists()


# ---------- sandbox ----------
def test_sandbox_runs_simple_code():
    rc, out, err = run_python("print(2 + 3)")
    assert (rc, out) == (0, "5")


def test_sandbox_timeout_stops_infinite_loop():
    t = time.time()
    rc, out, err = run_python("while True:\n    pass", timeout=1)
    assert rc != 0 and "vaqt tugadi" in err and time.time() - t < 10


def test_sandbox_blocks_network_and_hides_environment(monkeypatch):
    monkeypatch.setenv("SECRET_TEST_VALUE", "parol123")
    rc, out, err = run_python("import os, socket\nprint(os.environ.get('SECRET_TEST_VALUE'))\n"
                              "try:\n    socket.create_connection(('127.0.0.1', 9), 1)\nexcept OSError as e:\n    print('blocked', e)")
    assert rc == 0 and out.splitlines()[0] == "None" and "blocked" in out


def test_sandbox_stdin_is_empty():
    rc, out, err = run_python("input()")
    assert rc != 0 and "EOFError" in err


# ---------- eval/exec yo'qligi ----------
def test_no_eval_or_exec_calls_in_pcep_package():
    offenders = []
    for path in PCEP_DIR.rglob("*.py"):
        if path.name.startswith("test"):
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("eval", "exec"):
                offenders.append(f"{path.name}:{node.lineno}")
    assert not offenders, offenders
