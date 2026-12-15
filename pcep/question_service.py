"""PCEP savollari uchun YAGONA servis qatlami (Excel import, eksport va forma shu kodni ishlatadi).

    compile_question(fields, ...)  -> (data, errors, warnings)   # tekshiradi va tuzilmaga aylantiradi
    create_or_update(data, mode)   -> (action, question)          # bazaga yozadi
    decompile_question(question)   -> fields                      # bazadagi savol -> jadval maydonlari

`fields` — ustun kalitlari (quyidagi COLUMNS) bo'yicha lug'at. Excel'da ustun bo'lmasa kalit ham bo'lmaydi
("berilmagan"); ustun bor-u katak bo'sh bo'lsa kalit bor, qiymat "" ("tozalash"). `--update` rejimida faqat
berilgan ixtiyoriy maydonlar o'zgaradi.

Bu modulda eval/exec ishlatilmaydi. Kod faqat `pcep.sandbox.run_python` orqali ajratilgan jarayonda ishga tushadi.
"""
import json
import re
from dataclasses import dataclass

from django.db import transaction
from django.db.models import Q

from .fingerprint import question_fingerprint
from .models import PcepModule, PcepOption, PcepQuestion
from .sandbox import run_python
from .modules import MODULE_DEFS, module_numbers  # noqa: F401  (MODULE_DEFS shu yerdan ham import qilinadi)
from .services import SECTION_NAMES

BANKS = ("module", "practice", "final")
TYPES = ("single", "multiple", "match", "order", "categorize", "code_gap")
INTERACTIVE = PcepQuestion.INTERACTIVE
LETTERS = "ABCDEF"
DEFAULT_TOP, DEFAULT_BOTTOM = "Eng yuqori", "Eng past"

# (kalit, sarlavha) — Excel va forma uchun bir xil tartib va nomlar
COLUMNS = [
    ("mark", "Belgi"), ("bank", "Bank"), ("module", "Modul"), ("num", "№"), ("section", "Bo'lim"), ("type", "Tur"),
    ("text", "Savol matni"), ("code", "Kod"),
    *[(f"option_{c.lower()}", f"Variant {c}") for c in LETTERS], ("correct", "To'g'ri javob(lar)"),
    ("blocks", "Bloklar"), ("targets", "Katakchalar / Toifalar"), ("answer", "Javob"), ("template", "Kod shabloni"),
    ("prefilled", "Oldindan joylangan"), ("solution", "To'g'ri kod"), ("expected", "Kutiladigan natija"),
    ("top_label", "Yuqori yorliq"), ("bottom_label", "Pastki yorliq"), ("mono", "Kod shriftida (ha/yo'q)"),
    ("ix_json", "Interaktiv JSON (ilg'or)"),
    ("explanation_en", "Asl izoh (EN)"), ("source_file", "Manba fayli"), ("needs_review", "Tekshirish kerak"),
    ("verified", "Tekshirilgan"), ("note", "Izoh"),
    ("uz_javob", "UZ: Javob"), ("uz_nega", "UZ: Nega shunday"), ("uz_xato", "UZ: Nega boshqalari xato"),
    ("uz_eslab", "UZ: Eslab qoling"),
]
HEADERS = dict(COLUMNS)
UZ_KEYS = ("javob", "nega", "xato", "eslab")
OPTION_KEYS = [f"option_{c.lower()}" for c in LETTERS]
OPTIONAL_KEYS = ("explanation_en", "source_file", "note", "needs_review", "verified")
TYPE_COLUMNS = {
    "single": set(OPTION_KEYS) | {"correct"},
    "multiple": set(OPTION_KEYS) | {"correct"},
    "match": {"blocks", "targets", "answer", "mono", "ix_json"},
    "order": {"blocks", "top_label", "bottom_label", "ix_json"},
    "categorize": {"blocks", "targets", "answer", "prefilled", "mono", "ix_json"},
    "code_gap": {"blocks", "template", "answer", "solution", "expected", "ix_json"},
}
_ALL_TYPE_COLUMNS = set().union(*TYPE_COLUMNS.values())
_APOS = re.compile("[’ʻʼ‘`´]")
_ALIASES = {"no": "num", "n°": "num", "raqam": "num", "tartib raqami": "num"}


def _norm_header(h):
    return re.sub(r"\s+", " ", _APOS.sub("'", str(h or "")).strip().lower())


_HEADER_KEYS = {_norm_header(h): k for k, h in COLUMNS}
_HEADER_KEYS.update(_ALIASES)


def header_key(header):
    """Excel sarlavhasi -> ichki kalit (apostrof/registr farqlariga chidamli) yoki None."""
    return _HEADER_KEYS.get(_norm_header(header))


@dataclass(frozen=True)
class Issue:
    field: str  # ichki kalit ("" — umumiy)
    message: str

    @property
    def column(self):
        return HEADERS.get(self.field, "")

    def __str__(self):
        return f"{self.column}: {self.message}" if self.column else self.message


class QuestionError(ValueError):
    """create_or_update: yozishdan oldingi qayta tekshiruvda xato topildi."""


class BatchContext:
    """Bir partiya (Excel fayl) ichida № va takrorlarni kuzatadi."""

    def __init__(self):
        self.nums = {}   # (bank, modul|None, №) -> fingerprint
        self.fps = set()


# ---------------------------------------------------------------- yordamchilar
def _s(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).replace("\r\n", "\n").replace("\r", "\n")


def _text(v):
    return _s(v).strip()


def _code(v):
    return _s(v).strip("\n").rstrip()


def _lines(v):
    return [ln.strip() for ln in _s(v).split("\n") if ln.strip()]


def _int(v):
    s = _text(v)
    if not s:
        return None
    if re.fullmatch(r"\d+(\.0+)?", s):
        return int(float(s))
    raise ValueError(s)


def _tri(v):
    """ha/yo'q -> True/False, bo'sh -> None."""
    s = _text(v).lower()
    if not s:
        return None
    if s in ("ha", "yes", "1", "true", "x", "✓", "+"):
        return True
    if s in ("yo'q", "yoq", "yo`q", "no", "0", "false", "-", "yo‘q", "yoʻq"):
        return False
    raise ValueError(s)


def _present(fields, key):
    return key in fields


def _filled(fields, key):
    return bool(_text(fields.get(key)))


# ---------------------------------------------------------------- interaktiv tuzilmani tekshirish
def validate_interaction(t, ix):
    """Mavjud interaction JSON tuzilmasi uchun qoidalar. Xabarlar ro'yxati (bo'sh = to'g'ri)."""
    if not isinstance(ix, dict):
        return ["interaction obyekt ({...}) bo'lishi kerak"]
    out = []

    def items(key, minimum=1, need_text=True):
        v = ix.get(key)
        if not isinstance(v, list) or len(v) < minimum:
            out.append(f"'{key}' ro'yxati kamida {minimum} ta element bo'lishi kerak")
            return []
        ids = []
        for x in v:
            if not isinstance(x, dict) or not x.get("id") or (need_text and not _text(x.get("text", x.get("label")))):
                out.append(f"'{key}' elementi {{id, text}} ko'rinishida va bo'sh bo'lmasligi kerak")
                return []
            ids.append(x["id"])
        if len(set(ids)) != len(ids):
            out.append(f"'{key}' ichida id takrorlangan")
        return ids

    if t == "match":
        item_ids, target_ids = items("items", 2), items("targets", 2)
        ans = ix.get("answer")
        if not isinstance(ans, dict) or set(ans) != set(target_ids):
            out.append("answer kalitlari targets id larining aynan o'zi bo'lishi kerak")
        elif not set(ans.values()) <= set(item_ids):
            out.append("answer qiymatlari items id lariga ishora qilishi kerak")
        elif len(set(ans.values())) != len(ans):
            out.append("bitta blok ikki katakchaga berilgan (bunday savolga to'g'ri javob berib bo'lmaydi)")
    elif t == "order":
        ids = items("items", 2)
        ans = ix.get("answer")
        if not isinstance(ans, list) or sorted(map(str, ans)) != sorted(map(str, ids)):
            out.append("answer — items id larining to'liq, takrorsiz ro'yxati bo'lishi kerak")
        texts = [_text(x.get("text")) for x in ix.get("items", []) if isinstance(x, dict)]
        if len(set(texts)) != len(texts):
            out.append("items matnlari takrorlangan")
    elif t == "categorize":
        item_ids, cat_ids = items("items", 2), items("categories", 2)
        ans = ix.get("answer")
        if not isinstance(ans, dict) or set(ans) != set(item_ids):
            out.append("answer barcha items uchun bo'lishi kerak")
        elif not set(ans.values()) <= set(cat_ids):
            out.append("answer qiymatlari categories id lariga ishora qilishi kerak")
        pre = ix.get("prefilled", {})
        if not isinstance(pre, dict) or (isinstance(ans, dict) and any(ans.get(k) != v for k, v in pre.items())):
            out.append("prefilled answer bilan mos bo'lishi kerak")
    elif t == "code_gap":
        block_ids = items("blocks", 1)
        ans, tpl = ix.get("answer"), ix.get("template")
        if not isinstance(tpl, str) or not tpl.strip():
            out.append("template bo'sh")
            tpl = ""
        slots = re.findall(r"\{\{(g\d+)\}\}", tpl)
        if not isinstance(ans, dict) or set(ans) != set(slots) or len(slots) != len(set(slots)) or not slots:
            out.append("template dagi {{gN}} kataklari answer kalitlariga mos (takrorsiz) bo'lishi kerak")
        elif not set(ans.values()) <= set(block_ids):
            out.append("answer qiymatlari blocks id lariga ishora qilishi kerak")
        elif len(set(ans.values())) != len(ans):
            out.append("bitta blok ikki katakka berilgan")
        if not _text(ix.get("solution")):
            out.append("'solution' (to'g'ri kod) bo'sh bo'lmasligi kerak")
        for alt in ix.get("alternatives") or []:
            if not isinstance(alt, dict) or set(alt) != set(slots) or not set(alt.values()) <= set(block_ids):
                out.append("alternatives elementi answer bilan bir xil kataklar va mavjud bloklarga ega bo'lishi kerak")
                break
    else:
        out.append(f"'{t}' interaktiv tur emas")
    return out


def canonical(t, ix):
    """id'lardan xoli kanonik shakl: ikki interaktiv ma'lumot mazmunan bir xilmi, shuni solishtirish uchun."""
    def pos(lst):
        return {x["id"]: i for i, x in enumerate(lst)}

    if t == "match":
        ip = pos(ix["items"])
        return ("match", tuple((x["text"], bool(x.get("is_code"))) for x in ix["items"]),
                tuple((x["text"], bool(x.get("is_code"))) for x in ix["targets"]),
                tuple(ip[ix["answer"][x["id"]]] for x in ix["targets"]))
    if t == "order":
        txt = {x["id"]: x["text"] for x in ix["items"]}
        return ("order", tuple(txt[i] for i in ix["answer"]),
                ix.get("top_label") or DEFAULT_TOP, ix.get("bottom_label") or DEFAULT_BOTTOM)
    if t == "categorize":
        ip, cp = pos(ix["items"]), pos(ix["categories"])
        return ("categorize", tuple((x["text"], bool(x.get("is_code"))) for x in ix["items"]),
                tuple(c["label"] for c in ix["categories"]),
                tuple(cp[ix["answer"][x["id"]]] for x in ix["items"]),
                tuple(sorted((ip[k], cp[v]) for k, v in (ix.get("prefilled") or {}).items())))
    if t == "code_gap":
        bp = pos(ix["blocks"])
        tpl = re.sub(r"\{\{g(\d+)\}\}", r"{{\1}}", ix["template"])
        n = lambda k: int(k[1:])  # noqa: E731
        return ("code_gap", tuple(b["text"] for b in ix["blocks"]), tpl.strip("\n").rstrip(),
                tuple(sorted((n(k), bp[v]) for k, v in ix["answer"].items())),
                tuple(sorted(tuple(sorted((n(k), bp[v]) for k, v in a.items())) for a in ix.get("alternatives") or [])),
                _text(ix.get("solution")), _text(ix.get("result")))
    raise KeyError(t)


def _same_interaction(t, a, b):
    try:
        return canonical(t, a) == canonical(t, b)
    except (KeyError, TypeError, AttributeError, IndexError):
        return False


# ---------------------------------------------------------------- code_gap: kodni yig'ish
_WORD = re.compile(r"[A-Za-z0-9_]")
_OPS = re.compile(r"^[=<>!+\-*/%&|^~]+$")
_SLOT = re.compile(r"\{\{g(\d+)\}\}")


def _need_space(left, right):
    if not left or not right or left[-1].isspace() or right[0].isspace():
        return False
    le, rs = left[-1], right[0]
    if (_WORD.match(le) or le in "\"')]}") and (_WORD.match(rs) or rs in "\"'"):
        return True
    if _OPS.match(left.strip()) and not _OPS.match(rs):
        return True
    return bool(_OPS.match(right.strip()) and (_WORD.match(le) or le in "\"')]}"))


def assemble_code(template, answer, blocks):
    """Shablon + javoblardan tushunarli kod yig'adi (qo'shni bloklar orasiga kerak bo'lsa bo'shliq qo'yadi)."""
    by = {b["id"]: b["text"] for b in blocks}
    out, last = "", None
    for tok in re.split(r"(\{\{g\d+\}\})", template):
        m = _SLOT.fullmatch(tok)
        if m:
            piece = by.get(answer.get("g" + m.group(1)), "?")
            if last is not None and _need_space(last, piece):
                out += " "
            out += piece
            last = piece
        elif tok:
            out += tok
            last = None
    return out.strip("\n")


def _strip_ws(s):
    return re.sub(r"\s+", "", s or "")


# ---------------------------------------------------------------- javobni raqam yoki matn bo'yicha o'qish
def _resolve(value, labels, what, warns, field):
    """value: '2' (1 dan boshlab raqam) yoki aynan matn. Indeks qaytaradi, topilmasa ValueError."""
    v = value.strip()
    if re.fullmatch(r"\d+", v) and 1 <= int(v) <= len(labels):
        n = int(v) - 1
        if v in labels and labels.index(v) != n:
            warns.append(Issue(field, f"«{v}» raqam deb qabul qilindi (u {what} ichida matn sifatida ham bor)"))
        return n
    hits = [i for i, lab in enumerate(labels) if lab == v] or [i for i, lab in enumerate(labels) if lab.strip().lower() == v.lower()]
    if len(hits) == 1:
        return hits[0]
    if len(hits) > 1:
        raise ValueError(f"«{v}» {what} ichida bir necha marta bor — raqam bilan yozing")
    shown = ", ".join(f"{i + 1}) {lab}" for i, lab in enumerate(labels[:8])) + (" ..." if len(labels) > 8 else "")
    raise ValueError(f"«{v}» {what} ichida topilmadi. Mavjud: {shown}")


# ---------------------------------------------------------------- tur bo'yicha kompilyatorlar
def _build_choice(f, t, err, warn):
    opts, letters = [], {}
    for c, key in zip(LETTERS, OPTION_KEYS):
        tx = _text(f.get(key))
        if tx:
            letters[c] = len(opts)
            opts.append({"text": tx, "correct": False})
    raw = [x for x in re.split(r"[\s,;]+", _text(f.get("correct")).upper()) if x]
    toks = []
    for x in raw:
        toks += list(x) if len(x) > 1 and set(x) <= set(LETTERS) else [x]
    if len(opts) < 2:
        err("option_a", f"Kamida 2 ta variant kerak (hozir {len(opts)} ta)")
    if not toks:
        err("correct", "To'g'ri javob ko'rsatilmagan (masalan B yoki A, C)")
    else:
        for x in toks:
            if x not in LETTERS:
                err("correct", f"«{x}» variant harfi emas. Harflar A–F, vergul/probel bilan ajratiladi (masalan A, C)")
            elif x not in letters:
                err("correct", f"To'g'ri javob {x} deb belgilangan, lekin Variant {x} bo'sh")
            else:
                opts[letters[x]]["correct"] = True
    n_ok = sum(o["correct"] for o in opts)
    if opts and toks and n_ok == len(opts) and len(opts) > 1:
        warn("correct", "Hamma variant to'g'ri deb belgilangan")
    if t == "single" and toks and len(set(toks)) != 1:
        err("correct", f"single savolda to'g'ri javob aynan bitta bo'lishi kerak (hozir {len(set(toks))} ta)")
    if t == "multiple" and toks and len(set(toks)) < 2:
        err("correct", "multiple savolda to'g'ri javoblar kamida 2 ta bo'lishi kerak")
    texts = [o["text"] for o in opts]
    if len(set(texts)) != len(texts):
        warn("option_a", "Variantlar orasida bir xil matn bor")
    hint = re.search(r"(?:select|choose)\s+(two|three|four|five|2|3|4|5)\b", _text(f.get("text")), re.I)
    if hint and toks:
        want = {"two": 2, "three": 3, "four": 4, "five": 5}.get(hint.group(1).lower()) or int(hint.group(1))
        if want != n_ok:
            warn("correct", f"Savol matnida «{hint.group(0)}» deb yozilgan, lekin {n_ok} ta to'g'ri javob belgilangan")
    return {"options": opts}


def _is_code_default(f, err):
    try:
        v = _tri(f.get("mono"))
    except ValueError as e:
        err("mono", f"«{e}» noto'g'ri: ha yoki yo'q deb yozing")
        return True
    return True if v is None else v


def _build_match(f, err, warn):
    blocks, targets = _lines(f.get("blocks")), _lines(f.get("targets"))
    if len(blocks) < 2:
        err("blocks", f"Kamida 2 ta blok kerak (hozir {len(blocks)} ta; har bir blok yangi qatorda — Alt+Enter)")
    if len(targets) < 2:
        err("targets", f"Kamida 2 ta katakcha kerak (hozir {len(targets)} ta)")
    mono = _is_code_default(f, err)
    ans = _lines(f.get("answer"))
    if not ans:
        err("answer", "Javob bo'sh: har bir katakcha uchun bitta qator yozing")
    if blocks and targets and ans:
        if len(ans) != len(targets):
            err("answer", f"Javoblar soni ({len(ans)}) katakchalar soniga ({len(targets)}) teng emas")
            return None
        if len(set(blocks)) != len(blocks):
            warn("blocks", "Bloklar orasida bir xil matn bor (javobni raqam bilan yozing)")
        idx = []
        for i, a in enumerate(ans, 1):
            try:
                idx.append(_resolve(a, blocks, "Bloklar", [], "answer"))
            except ValueError as e:
                err("answer", f"{i}-qator: {e}")
        if len(idx) == len(ans):
            if len(set(idx)) != len(idx):
                dup = next(i for i in idx if idx.count(i) > 1)
                err("answer", f"Bitta blok («{blocks[dup]}») ikki katakchaga berilgan — to'g'ri javob bo'lib bo'lmaydi")
                return None
            return {"interaction": {
                "items": [{"id": f"b{i + 1}", "text": b} for i, b in enumerate(blocks)],
                "targets": [{"id": f"t{i + 1}", "text": t, "is_code": mono} for i, t in enumerate(targets)],
                "answer": {f"t{i + 1}": f"b{j + 1}" for i, j in enumerate(idx)}}}
    return None


def _build_order(f, err, warn):
    blocks = _lines(f.get("blocks"))
    if len(blocks) < 2:
        err("blocks", f"Kamida 2 ta element kerak (hozir {len(blocks)} ta; to'g'ri tartibda, yuqoridan pastga)")
    elif len(set(blocks)) != len(blocks):
        err("blocks", "Elementlar takrorlanmasligi kerak: «%s» bir necha marta yozilgan" % next(b for b in blocks if blocks.count(b) > 1))
    else:
        return {"interaction": {
            "items": [{"id": f"i{i + 1}", "text": b} for i, b in enumerate(blocks)],
            "answer": [f"i{i + 1}" for i in range(len(blocks))],
            "top_label": _text(f.get("top_label")) or DEFAULT_TOP, "bottom_label": _text(f.get("bottom_label")) or DEFAULT_BOTTOM}}
    return None


def _build_categorize(f, err, warn):
    items, cats = _lines(f.get("blocks")), _lines(f.get("targets"))
    if len(items) < 2:
        err("blocks", f"Kamida 2 ta element kerak (hozir {len(items)} ta)")
    if len(cats) < 2:
        err("targets", f"Kamida 2 ta toifa kerak (hozir {len(cats)} ta)")
    elif len(set(cats)) != len(cats):
        err("targets", "Toifa nomlari takrorlanmasligi kerak")
    mono = _is_code_default(f, err)
    ans = _lines(f.get("answer"))
    if not ans:
        err("answer", "Javob bo'sh: har bir element uchun uning toifasini yozing")
    if not (items and cats and ans) or len(cats) < 2 or len(set(cats)) != len(cats):
        return None
    if len(ans) != len(items):
        err("answer", f"Javoblar soni ({len(ans)}) elementlar soniga ({len(items)}) teng emas")
        return None
    idx, ok = [], True
    for i, a in enumerate(ans, 1):
        try:
            idx.append(_resolve(a, cats, "Toifalar", [], "answer"))
        except ValueError as e:
            err("answer", f"{i}-qator: {e}")
            ok = False
    pre = {}
    for ln in _lines(f.get("prefilled")):
        m = re.fullmatch(r"(\d+)\s*=\s*(.+)", ln)
        if not m:
            err("prefilled", f"«{ln}» noto'g'ri. Format: element_raqami=toifa_raqami (masalan 6=1)")
            ok = False
            continue
        n = int(m.group(1))
        if not 1 <= n <= len(items):
            err("prefilled", f"«{ln}»: elementlar 1 dan {len(items)} gacha")
            ok = False
            continue
        try:
            c = _resolve(m.group(2), cats, "Toifalar", [], "prefilled")
        except ValueError as e:
            err("prefilled", f"«{ln}»: {e}")
            ok = False
            continue
        if n in pre:
            err("prefilled", f"{n}-element ikki marta oldindan joylangan")
            ok = False
        pre[n] = c
        if ok and len(idx) == len(items) and idx[n - 1] != c:
            err("prefilled", f"{n}-element oldindan «{cats[c]}» ga joylangan, lekin Javob qatorida «{cats[idx[n - 1]]}» yozilgan — ular mos bo'lishi kerak")
            ok = False
    if not ok or len(idx) != len(items):
        return None
    return {"interaction": {
        "items": [{"id": f"i{i + 1}", "text": t, "is_code": mono} for i, t in enumerate(items)],
        "categories": [{"id": f"c{i + 1}", "label": c} for i, c in enumerate(cats)],
        "answer": {f"i{i + 1}": f"c{j + 1}" for i, j in enumerate(idx)},
        "prefilled": {f"i{n}": f"c{c + 1}" for n, c in sorted(pre.items())}}}


def _build_code_gap(f, err, warn):
    blocks = _lines(f.get("blocks"))
    tpl = _code(f.get("template"))
    if not blocks:
        err("blocks", "Kod bo'laklari (bloklar) kiritilmagan (har biri yangi qatorda)")
    if not tpl:
        err("template", "Kod shabloni bo'sh. Katak joylarini {{1}}, {{2}}, ... bilan belgilang")
        return None
    bad = [m for m in re.findall(r"\{\{(.*?)\}\}", tpl) if not re.fullmatch(r"\s*\d+\s*", m)]
    if bad:
        err("template", f"{{{{{bad[0]}}}}} noto'g'ri: katak faqat raqam bilan yoziladi, masalan {{{{1}}}}")
        return None
    nums = [int(x) for x in re.findall(r"\{\{\s*(\d+)\s*\}\}", tpl)]
    if not nums:
        err("template", "Shablonda birorta ham katak ({{1}}) yo'q")
        return None
    if len(nums) != len(set(nums)):
        err("template", f"{{{{{next(n for n in nums if nums.count(n) > 1)}}}}} katagi shablonda bir necha marta uchraydi")
        return None
    if sorted(nums) != list(range(1, len(nums) + 1)):
        err("template", f"Kataklar 1 dan ketma-ket bo'lishi kerak (topilgan: {', '.join(map(str, sorted(nums)))})")
        return None
    ans = _lines(f.get("answer"))
    if not blocks or not ans:
        if not ans:
            err("answer", f"Javob bo'sh: {len(nums)} ta katak uchun bittadan qator yozing")
        return None
    if len(ans) != len(nums):
        err("answer", f"Javoblar soni ({len(ans)}) kataklar soniga ({len(nums)}) teng emas")
        return None
    idx, ok = [], True
    for i, a in enumerate(ans, 1):
        try:
            idx.append(_resolve(a, blocks, "Bloklar", [], "answer"))
        except ValueError as e:
            err("answer", f"{{{{{i}}}}} katagi: {e}")
            ok = False
    if not ok:
        return None
    if len(set(idx)) != len(idx):
        d = next(i for i in idx if idx.count(i) > 1)
        err("answer", f"Bitta blok («{blocks[d]}») ikki katakka berilgan")
        return None
    tpl_g = re.sub(r"\{\{\s*(\d+)\s*\}\}", r"{{g\1}}", tpl)
    block_objs = [{"id": f"b{i + 1}", "text": b} for i, b in enumerate(blocks)]
    answer = {f"g{i + 1}": f"b{j + 1}" for i, j in enumerate(idx)}
    assembled = assemble_code(tpl_g, answer, block_objs)
    solution = _code(f.get("solution"))
    if solution and _strip_ws(solution) != _strip_ws(assembled):
        warn("solution", "To'g'ri kod shablon va javoblardan yig'ilgan kodga mos emas (bo'shliqlardan tashqari). Yig'ilgani: " + assembled.replace("\n", " ⏎ ")[:120])
    solution = solution or assembled
    if not solution.strip():
        err("solution", "To'g'ri kod bo'sh bo'lmasligi kerak")
        return None
    ix = {"blocks": block_objs, "template": tpl_g, "answer": answer, "alternatives": [], "solution": solution}
    if _text(f.get("expected")):
        ix["result"] = _code(f.get("expected"))
    return {"interaction": ix}


def _build_from_json(t, f, err, warn):
    try:
        ix = json.loads(_s(f.get("ix_json")))
    except ValueError as e:
        err("ix_json", f"JSON o'qilmadi: {e}")
        return None
    problems = validate_interaction(t, ix)
    for p in problems:
        err("ix_json", p)
    return None if problems else {"interaction": ix}


# ---------------------------------------------------------------- asosiy (bazasiz) kompilyator
def _compile_core(f):
    errs, warns = [], []
    err = lambda field, msg: errs.append(Issue(field, msg))   # noqa: E731
    warn = lambda field, msg: warns.append(Issue(field, msg))  # noqa: E731
    data = {"present": set()}

    t = _text(f.get("type")).lower()
    if not t:
        err("type", "Tur ko'rsatilmagan. Ruxsat: " + ", ".join(TYPES))
    elif t not in TYPES:
        err("type", f"«{t}» noto'g'ri tur. Ruxsat: " + ", ".join(TYPES))
        t = ""
    data["type"] = t

    bank = _text(f.get("bank")).lower() or "module"
    if bank not in BANKS:
        err("bank", f"«{bank}» noto'g'ri. Ruxsat: " + ", ".join(BANKS))
    data["bank"] = bank

    module = None
    try:
        module = _int(f.get("module"))
    except ValueError as e:
        err("module", f"«{e}» noto'g'ri: modul raqami butun son bo'lishi kerak")
    if module is not None and module < 1:
        err("module", f"Modul {module} noto'g'ri: raqam 1 dan boshlanadi")
        module = None
    # Qo'shimcha modulda (5, 6, ...) bo'lim ixtiyoriy va istalgan PCEP bo'limi bo'lishi mumkin;
    # bunday modul bazada borligini compile_question tekshiradi.
    extra = module is not None and module not in PcepModule.OFFICIAL

    section = _text(f.get("section"))
    sec_module = None
    if not section:
        if not extra:
            err("section", "Bo'lim ko'rsatilmagan (1.1 … 4.3): statistika shunga tayanadi")
    elif section not in SECTION_NAMES:
        err("section", f"«{section}» noto'g'ri bo'lim. Mavjudlari: " + ", ".join(SECTION_NAMES))
    else:
        sec_module = int(section.split(".")[0])
    data["section"] = section

    if module is not None and not extra and sec_module is not None and module != sec_module:
        err("module", f"Modul {module}, lekin Bo'lim {section} {sec_module}-modulga tegishli")
    data["module"] = module if module is not None else sec_module

    text = _text(f.get("text"))
    if not text:
        err("text", "Savol matni bo'sh")
    data["text"] = text
    data["code"] = _code(f.get("code"))

    num = None
    try:
        num = _int(f.get("num"))
    except ValueError as e:
        err("num", f"«{e}» noto'g'ri: № butun son bo'lishi kerak (bo'sh qoldirsangiz o'zi beriladi)")
    if num is not None and num < 1:
        err("num", "№ 1 dan kichik bo'lmasligi kerak")
        num = None
    data["num"] = num

    # optional atributlar ("berilgan" bo'lsagina o'zgaradi)
    for key in ("explanation_en", "source_file", "note"):
        if _present(f, key):
            data["present"].add(key)
    data["explanation_en"] = _text(f.get("explanation_en"))
    data["source_file"] = _text(f.get("source_file"))[:300]
    data["review_note"] = _text(f.get("note"))[:300]
    if _text(f.get("note")) and len(_text(f.get("note"))) > 300:
        warn("note", "Izoh 300 belgidan oshdi, kesildi")
    for key in ("needs_review", "verified"):
        try:
            v = _tri(f.get(key))
        except ValueError as e:
            err(key, f"«{e}» noto'g'ri: ha yoki yo'q (yoki bo'sh) deb yozing")
            v = None
        data[key] = bool(v)
        if _present(f, key):
            data["present"].add(key)
    uzp = {k: _text(f.get(f"uz_{k}")) for k in UZ_KEYS if _present(f, f"uz_{k}")}
    data["uz_present"] = uzp
    data["explanation_uz"] = {k: v for k, v in uzp.items() if v}
    if uzp:
        data["present"].add("explanation_uz")

    # tur bo'yicha: boshqa turga tegishli ustunlar to'ldirilgan bo'lsa ogohlantirish
    if t in INTERACTIVE and _filled(f, "ix_json"):
        if [k for k in _ALL_TYPE_COLUMNS - {"ix_json"} if _filled(f, k)]:
            warn("ix_json", "Interaktiv JSON to'ldirilgan, shuning uchun boshqa tur ustunlari e'tiborga olinmadi")
    elif t:
        for k in sorted(_ALL_TYPE_COLUMNS - TYPE_COLUMNS[t]):
            if _filled(f, k):
                warn(k, f"Bu ustun «{t}» turida ishlatilmaydi — e'tiborga olinmadi")

    built = None
    if t in ("single", "multiple"):
        built = _build_choice(f, t, err, warn)
    elif t in INTERACTIVE:
        if _filled(f, "ix_json"):
            built = _build_from_json(t, f, err, warn)
        else:
            built = {"match": _build_match, "order": _build_order, "categorize": _build_categorize,
                     "code_gap": _build_code_gap}[t](f, err, warn)
        if built:
            leftover = validate_interaction(t, built["interaction"])  # himoya qatlami
            for p in leftover:
                err("", f"Ichki tekshiruv: {p}")
            if leftover:
                built = None
    if built:
        data.update(built)
    return data, errs, warns


# ---------------------------------------------------------------- bazaga bog'liq qismlar
def _scope(data):
    return data["bank"], (data["module"] if data["bank"] == "module" else None)


def _num_query(bank, module_scope, num):
    qs = PcepQuestion.objects.filter(bank=bank, source_ref=str(num))
    if bank == "module":
        qs = qs.filter(module__number=module_scope)
    return qs


def next_free_num(bank, module_scope, batch=None):
    qs = PcepQuestion.objects.filter(bank=bank)
    if bank == "module":
        qs = qs.filter(module__number=module_scope)
    best = 0
    for ref in qs.values_list("source_ref", flat=True):
        if str(ref).isdigit():
            best = max(best, int(ref))
    if batch:
        best = max([best] + [n for (b, m, n) in batch.nums if (b, m) == (bank, module_scope)])
    return best + 1


def _fingerprint(data):
    code = data["code"]
    return question_fingerprint(data["bank"], data["text"], code, data["type"], data.get("interaction"), data.get("module"))


def _same_pool(qs, data):
    """Takror shu to'plam ichida qidiriladi (fingerprint.scope): rasmiy 1–4 modul birga, har qo'shimcha modul alohida."""
    if data["bank"] != "module":
        return qs
    mod = data.get("module")
    if mod and mod not in PcepModule.OFFICIAL:
        return qs.filter(module__number=mod)
    return qs.filter(Q(module__isnull=True) | Q(module__number__in=PcepModule.OFFICIAL))


def _merged_uz(data, existing):
    uz = {k: v for k, v in (existing.explanation_uz or {}).items() if v}   # bo'sh qiymat = yo'q
    for k, v in data.get("uz_present", {}).items():
        if v:
            uz[k] = v
        else:
            uz.pop(k, None)
    return uz


def _equivalent(data, q):
    """Yozilsa, mavjud savol HECH narsasi o'zgarmaydimi?"""
    if (q.bank, q.module.number if q.module_id else None, q.section, q.question_type, q.text.strip(), q.code) != \
            (data["bank"], data["module"], data["section"], data["type"], data["text"], data["code"]):
        return False
    pres = data["present"]
    if "explanation_en" in pres and q.explanation_en.strip() != data["explanation_en"]:
        return False
    if "source_file" in pres and q.source_file != data["source_file"]:
        return False
    if "note" in pres and q.review_note != data["review_note"]:
        return False
    for key, attr in (("needs_review", "needs_review"), ("verified", "verified")):
        if key in pres and getattr(q, attr) != data[key]:
            return False
    if "explanation_uz" in pres and {k: v for k, v in (q.explanation_uz or {}).items() if v} != _merged_uz(data, q):
        return False
    if data["type"] in INTERACTIVE:
        return _same_interaction(data["type"], q.interaction, data["interaction"])
    return [(o.text, o.is_correct) for o in q.options.all()] == [(o["text"], o["correct"]) for o in data["options"]]


def _find_duplicate(data, exclude_pk=None):
    """Shu bank/matn/kodli savol (fingerprint). Interaktivda qo'shimcha: id va tartibdan qat'i nazar mazmuni bir xil savol
    (fingerprint interaction JSON ga bog'liq, shuning uchun id lari boshqacha, lekin mazmuni bir xil savolni u ushlamaydi)."""
    q = PcepQuestion.objects.filter(fingerprint=data["fingerprint"]).exclude(pk=exclude_pk).first()
    if q or data["type"] not in INTERACTIVE:
        return q
    same = PcepQuestion.objects.filter(bank=data["bank"], question_type=data["type"], text=data["text"]).exclude(pk=exclude_pk)
    for c in _same_pool(same, data):
        if _same_interaction(data["type"], c.interaction, data["interaction"]):
            return c
    return None


def _plan(data, mode, editing_pk=None):
    """(action, existing, xato_matni). action: create | update | unchanged | duplicate | None."""
    bank, mod = _scope(data)
    fp_q = _find_duplicate(data, editing_pk)
    ref_q = _num_query(bank, mod, data["num"]).exclude(pk=editing_pk).first() if data.get("num") else None

    def taken(q):
        return (f"№ {data['num']} band: bazada #{q.pk} savol ({q.bank}{' ' + str(q.module.number) + '-modul' if q.module_id else ''}) "
                f"shu raqamda, lekin matni boshqa. Boshqa raqam yozing yoki bo'sh qoldiring (keyingi bo'sh raqam beriladi)")

    if editing_pk:
        if fp_q:
            return None, None, f"Bunday savol allaqachon bor: #{fp_q.pk} (bank, matn va kod bir xil)"
        if ref_q:
            return None, None, taken(ref_q)
        target = PcepQuestion.objects.get(pk=editing_pk)
        return ("unchanged" if _equivalent(data, target) else "update"), target, None
    if mode == "update":
        if ref_q:
            if fp_q and fp_q.pk != ref_q.pk:
                return None, None, f"Bu matn #{fp_q.pk} savolda ham bor (№ {fp_q.source_ref}); № {data['num']} esa #{ref_q.pk} savolniki"
            return ("unchanged" if _equivalent(data, ref_q) else "update"), ref_q, None
        if fp_q:
            return "duplicate", fp_q, None
        return "create", None, None
    # create
    if fp_q:
        return "duplicate", fp_q, None
    if ref_q:
        return None, None, taken(ref_q)
    return "create", None, None


def compile_question(fields, mode="create", editing=None, batch=None, run_code=True):
    """fields -> (data, errors, warnings). Bazadan faqat O'QIYDI.

    mode: "create" (bor savolga tegmaydi) | "update" (shu bank/modul/№ dagi savolni yangilaydi).
    editing: tahrirlanayotgan savol pk si (forma). batch: BatchContext (Excel fayl ichida № va takrorlar).
    run_code: code_gap da "Kutiladigan natija" bo'lsa kodni ajratilgan jarayonda ishga tushirib tekshiradi.
    data["action"]: create | update | unchanged | duplicate | None (xato bo'lsa).
    """
    data, errs, warns = _compile_core(fields)
    data["action"], data["existing_id"], data["num_auto"] = None, None, False
    mod = data.get("module")
    if mod and mod not in PcepModule.OFFICIAL and not PcepModule.objects.filter(number=mod).exists():
        errs.append(Issue("module", f"{mod}-modul yo'q. Mavjud modullar: {', '.join(map(str, module_numbers()))}. "
                                    "Yangi modulni «Modullar» sahifasida qo'shing"))
    if errs:
        return data, errs, warns

    # tekshirilganlik (a): kod natijasi kutilgan natijaga mos
    ix = data.get("interaction") or {}
    if data["type"] == "code_gap" and run_code and _text(ix.get("result")):
        rc, out, serr = run_python(ix["solution"])
        want = "\n".join(ln.rstrip() for ln in ix["result"].strip().splitlines())
        got = "\n".join(ln.rstrip() for ln in out.splitlines())
        if rc == 0 and got == want:
            data["verified"] = True
            data["present"].add("verified")
        elif rc == 0:
            warns.append(Issue("expected", f"Kod ishga tushirilganda natija boshqacha chiqdi: {got!r} (kutilgan: {want!r})"))
        else:
            warns.append(Issue("expected", "Kod ajratilgan jarayonda xato bilan to'xtadi: " + ((serr.splitlines() or ['?'])[-1][:150])))
    data["fingerprint"] = _fingerprint(data)

    bank, mod = _scope(data)
    if data["num"] is None:
        data["num_auto"] = True
        data["num"] = next_free_num(bank, mod, batch)
    if batch is not None:
        key = (bank, mod, data["num"])
        if data["fingerprint"] in batch.fps:
            data["action"] = "duplicate"
            warns.append(Issue("", "Bu savol shu faylda avvalroq ham bor (takror)"))
            return data, errs, warns
        if key in batch.nums and batch.nums[key] != data["fingerprint"]:
            errs.append(Issue("num", f"№ {data['num']} shu faylda boshqa qatorda ham ishlatilgan (matnlari boshqa)"))
            return data, errs, warns

    action, existing, why = _plan(data, mode, editing)
    if why:
        errs.append(Issue("num" if why.startswith("№") else "", why))
        return data, errs, warns
    data["action"] = action
    data["existing_id"] = existing.pk if existing else None
    if action == "duplicate":
        warns.append(Issue("", f"Takror: bunday savol allaqachon bor (#{existing.pk}, {existing.bank} № {existing.source_ref})"))
    if batch is not None:
        batch.fps.add(data["fingerprint"])
        batch.nums[(bank, mod, data["num"])] = data["fingerprint"]
    return data, errs, warns


@transaction.atomic
def create_or_update(data, mode="create", editing=None):
    """Tayyor `data` ni bazaga yozadi. (action, question) qaytaradi.
    Yozishdan oldin bazaga qayta qaraydi (poyga holatlari uchun)."""
    if not data.get("fingerprint"):
        raise QuestionError("data compile_question dan o'tmagan")
    bank, mod = _scope(data)
    if data.get("num_auto") and not editing:
        data["num"] = next_free_num(bank, mod)
    action, existing, why = _plan(data, mode, editing)
    if why:
        raise QuestionError(why)
    if action in ("duplicate", "unchanged"):
        return action, existing

    module = None
    if data["module"]:
        defaults = {n: (t, w) for n, t, w in MODULE_DEFS}.get(data["module"])
        if defaults:     # rasmiy modul birinchi savol bilan yaratiladi
            module, _ = PcepModule.objects.get_or_create(number=data["module"], defaults={"title": defaults[0], "exam_weight": defaults[1]})
        else:            # qo'shimcha modul oldindan qo'shilgan bo'lishi shart
            module = PcepModule.objects.filter(number=data["module"]).first()
            if module is None:
                raise QuestionError(f"{data['module']}-modul topilmadi (o'chirilgan bo'lishi mumkin)")

    q = existing if action == "update" else PcepQuestion()
    q.bank, q.module, q.section = data["bank"], module, data["section"]
    q.text, q.code, q.question_type = data["text"], data["code"], data["type"]
    q.source_ref = str(data["num"])
    q.fingerprint = data["fingerprint"]
    pres = data["present"]
    creating = action == "create"
    if creating or "explanation_en" in pres:
        q.explanation_en = data["explanation_en"]
    if creating or "source_file" in pres:
        q.source_file = data["source_file"]
    if creating or "note" in pres:
        q.review_note = data["review_note"]
    for key in ("needs_review", "verified"):
        if creating or key in pres:
            setattr(q, key, data[key])
    if creating:
        q.explanation_uz = data["explanation_uz"]
    elif "explanation_uz" in pres:
        q.explanation_uz = _merged_uz(data, q)
    if data["type"] in INTERACTIVE:
        if creating or not _same_interaction(data["type"], q.interaction, data["interaction"]):
            q.interaction = data["interaction"]  # mazmun o'zgarmasa eski id lar saqlanadi (urinishlar buzilmasin)
        q.converted_from = ""
    else:
        q.interaction = {}
    q.save()

    if data["type"] in INTERACTIVE:
        q.options.all().delete()
    else:
        _sync_options(q, data["options"])
    return action, q


def _sync_options(q, options):
    """Variantlarni joyida yangilaydi (id lar saqlanadi: o'tgan urinishlardagi tanlovlar buzilmasin)."""
    cur = list(q.options.order_by("order", "id"))
    for i, o in enumerate(options):
        if i < len(cur):
            cur[i].text, cur[i].is_correct, cur[i].order = o["text"], o["correct"], i
            cur[i].save()
        else:
            PcepOption.objects.create(question=q, text=o["text"], is_correct=o["correct"], order=i)
    for extra in cur[len(options):]:
        extra.delete()


def create_from_interaction(item, interaction=None):
    """interactive.json elementidan (bank, module, ref, type, text, section, interaction, explanation_uz)
    savolni to'g'ridan-to'g'ri (placeholder'siz) yaratadi. Mavjud bo'lsa tegmaydi. (action, savol)."""
    t, ix = item["type"], interaction or item["interaction"]
    problems = validate_interaction(t, ix)
    if problems:
        raise QuestionError("; ".join(problems))
    section = item.get("section") or ""
    module = item.get("module") or (int(section.split(".")[0]) if section else None)
    data = {
        "bank": item["bank"], "module": module, "section": section, "type": t, "text": item["text"].strip(), "code": "",
        "num": int(item["ref"]) if str(item["ref"]).isdigit() else None, "num_auto": False, "interaction": ix,
        "explanation_en": "", "source_file": "", "review_note": "", "needs_review": False,
        "verified": False, "explanation_uz": dict(item.get("explanation_uz") or {}),
        "uz_present": dict(item.get("explanation_uz") or {}),
        "present": {"explanation_uz"},
    }
    if data["num"] is None:
        raise QuestionError("ref raqam bo'lishi kerak")
    data["fingerprint"] = _fingerprint(data)
    return create_or_update(data, "create")


# ---------------------------------------------------------------- bazadagi savol -> jadval maydonlari
def _col(lines):
    return "\n".join(lines)


def decompile_question(q):
    """PcepQuestion -> fields (compile_question bu maydonlarni qaytadan o'qiy oladi).
    Interaktiv savol ustunlarda aniq ifodalanmasa, 'Interaktiv JSON' ustuni to'ldiriladi."""
    f = {
        "mark": "", "bank": q.bank, "module": q.module.number if q.module_id else "",
        "num": int(q.source_ref) if str(q.source_ref).isdigit() else q.source_ref, "section": q.section, "type": q.question_type,
        "text": q.text, "code": q.code, "explanation_en": q.explanation_en, "source_file": q.source_file,
        "needs_review": "ha" if q.needs_review else "", "verified": "ha" if q.verified else "", "note": q.review_note,
    }
    uz = q.explanation_uz or {}
    for k in UZ_KEYS:
        f[f"uz_{k}"] = uz.get(k, "")
    t = q.question_type
    if t in ("single", "multiple"):
        opts = list(q.options.order_by("order", "id"))
        letters = []
        for i, o in enumerate(opts[:len(LETTERS)]):
            f[OPTION_KEYS[i]] = o.text
            if o.is_correct:
                letters.append(LETTERS[i])
        f["correct"] = ", ".join(letters)
        if len(opts) > len(LETTERS):
            f["_warning"] = f"{len(opts)} ta variant bor, lekin ustunlar faqat A–F: ortiqchalari tushib qoldi"
        return f

    ix = q.interaction or {}
    cols = {}
    try:
        if t == "match":
            cols["blocks"] = _col(b["text"] for b in ix["items"])
            cols["targets"] = _col(x["text"] for x in ix["targets"])
            order = [b["id"] for b in ix["items"]]
            cols["answer"] = _col(str(order.index(ix["answer"][x["id"]]) + 1) for x in ix["targets"])
            if not all(x.get("is_code") for x in ix["targets"]):
                cols["mono"] = "yo'q"
        elif t == "order":
            txt = {b["id"]: b["text"] for b in ix["items"]}
            cols["blocks"] = _col(txt[i] for i in ix["answer"])
            if ix.get("top_label") and ix["top_label"] != DEFAULT_TOP:
                cols["top_label"] = ix["top_label"]
            if ix.get("bottom_label") and ix["bottom_label"] != DEFAULT_BOTTOM:
                cols["bottom_label"] = ix["bottom_label"]
        elif t == "categorize":
            ids = [x["id"] for x in ix["items"]]
            cats = [c["id"] for c in ix["categories"]]
            cols["blocks"] = _col(x["text"] for x in ix["items"])
            cols["targets"] = _col(c["label"] for c in ix["categories"])
            cols["answer"] = _col(str(cats.index(ix["answer"][i]) + 1) for i in ids)
            cols["prefilled"] = _col(f"{ids.index(k) + 1}={cats.index(v) + 1}" for k, v in (ix.get("prefilled") or {}).items())
            if not all(x.get("is_code") for x in ix["items"]):
                cols["mono"] = "yo'q"
        elif t == "code_gap":
            ids = [b["id"] for b in ix["blocks"]]
            cols["blocks"] = _col(b["text"] for b in ix["blocks"])
            cols["template"] = re.sub(r"\{\{g(\d+)\}\}", r"{{\1}}", ix["template"])
            slots = sorted(ix["answer"], key=lambda k: int(k[1:]))
            cols["answer"] = _col(str(ids.index(ix["answer"][k]) + 1) for k in slots)
            cols["solution"] = ix.get("solution", "")
            cols["expected"] = ix.get("result", "")
    except (KeyError, ValueError, TypeError, AttributeError):
        cols = None
    if cols is not None:
        trial = {**f, **cols}
        data, errs, _w = _compile_core(trial)
        if not errs and data.get("interaction") and _same_interaction(t, data["interaction"], ix):
            f.update(cols)
            return f
    f["ix_json"] = json.dumps(ix, ensure_ascii=False)
    return f


def data_to_question(data):
    """Saqlamasdan, o'quvchi ko'radigan ko'rinishni qurish uchun (preview): saqlanmagan PcepQuestion."""
    q = PcepQuestion(bank=data["bank"], section=data["section"], text=data["text"], code=data["code"],
                     question_type=data["type"], interaction=data.get("interaction") or {},
                     explanation_en=data.get("explanation_en", ""), explanation_uz=data.get("explanation_uz") or {})
    return q
