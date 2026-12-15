"""PCEP savollari uchun Excel o'qish/yozish (faqat fayl bilan ishlaydi, bazaga tegmaydi).

O'qish: `read_questions(fayl)` -> ExcelSheet (qatorlar `question_service.compile_question` kutadigan `fields` ko'rinishida).
Yozish: `questions_workbook(fields_ro'yxati)` — eksport va shablon uchun bir xil format.
"""
import io
import os
import zipfile
from dataclasses import dataclass, field

from openpyxl import Workbook, load_workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from .question_service import BANKS, COLUMNS, HEADERS, TYPES, header_key
from .services import SECTION_NAMES

SHEET = "Savollar"
MAX_ROWS = 1000                       # bitta faylda eng ko'pi bilan shuncha savol qatori
MAX_FILE_BYTES = 5 * 1024 * 1024      # yuklanadigan fayl hajmi
MAX_UNZIPPED_BYTES = 60 * 1024 * 1024  # ochilgandagi hajm (zip-bomba himoyasi)
REQUIRED_KEYS = ("type", "text", "section")
IGNORED_HEADERS = {"xato", "xatolar", "xato xabari", "ogohlantirish", "ogohlantirishlar", "holat", "qator"}
SAMPLE_MARK = "NAMUNA"
TEXT_FORMAT_KEYS = ("section", "num", "module")  # Excel "1.1" ni songa aylantirib yubormasin


class ExcelFileError(Exception):
    """Fayl butunlay yaroqsiz (ochilmadi, varaq/ustun yo'q, juda katta)."""


@dataclass
class ExcelRow:
    number: int      # Excel'dagi qator raqami (foydalanuvchi shuni ko'radi)
    fields: dict


@dataclass
class ExcelSheet:
    rows: list = field(default_factory=list)
    warnings: list = field(default_factory=list)   # fayl darajasidagi ogohlantirishlar (noma'lum ustun va h.k.)
    skipped_samples: int = 0
    keys: list = field(default_factory=list)       # tanilgan ustunlar (tartib bilan)


def _blank(v):
    return v is None or (isinstance(v, str) and not v.strip())


def _check_zip(data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            total = sum(i.file_size for i in z.infolist())
            if "[Content_Types].xml" not in z.namelist():
                raise ExcelFileError("Bu .xlsx fayl emas (Excel tuzilmasi topilmadi)")
    except zipfile.BadZipFile:
        raise ExcelFileError("Bu .xlsx fayl emas yoki buzilgan (Excel faylini .xlsx ko'rinishida saqlang)") from None
    if total > MAX_UNZIPPED_BYTES:
        raise ExcelFileError("Fayl juda katta (ichidagi ma'lumot hajmi chegaradan oshdi)")


def read_questions(source, include_samples=False):
    """source: yo'l yoki bytes yoki fayl-obyekt. Qaytaradi: ExcelSheet. Xato bo'lsa ExcelFileError."""
    if isinstance(source, bytes):
        data = source
    elif isinstance(source, (str, os.PathLike)):
        with open(source, "rb") as fh:
            data = fh.read()
    else:
        data = source.read()
    if len(data) > MAX_FILE_BYTES:
        raise ExcelFileError(f"Fayl hajmi {MAX_FILE_BYTES // 1024 // 1024} MB dan oshmasligi kerak")
    _check_zip(data)
    try:
        wb = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    except Exception as e:  # noqa: BLE001 (openpyxl turli xato turlarini ko'taradi)
        raise ExcelFileError(f"Fayl o'qilmadi: {e}") from None
    try:
        name = next((n for n in wb.sheetnames if n.strip().lower() == SHEET.lower()), None)
        if name is None:
            raise ExcelFileError(f"«{SHEET}» varag'i topilmadi (faylda bor varaqlar: {', '.join(wb.sheetnames) or 'yo‘q'})")
        ws = wb[name]
        ws.reset_dimensions()
        out = ExcelSheet()
        header_at, keys = None, {}
        buffered = []
        for n, row in enumerate(ws.iter_rows(values_only=True), start=1):
            if header_at is None:
                found = {j: header_key(v) for j, v in enumerate(row) if not _blank(v) and header_key(v)}
                if len(found) >= 3:
                    header_at = n
                    for j, k in found.items():
                        if k not in keys.values():
                            keys[j] = k
                        else:
                            out.warnings.append(f"«{HEADERS[k]}» ustuni ikki marta uchraydi: ikkinchisi e'tiborga olinmadi")
                    for j, v in enumerate(row):
                        if not _blank(v) and header_key(v) is None and str(v).strip().lower() not in IGNORED_HEADERS:
                            out.warnings.append(f"«{str(v).strip()}» ustuni tanilmadi — e'tiborga olinmadi")
                elif n >= 10:
                    break
                continue
            if all(_blank(v) for v in row):
                continue
            buffered.append((n, row))
            if len(buffered) > MAX_ROWS:
                raise ExcelFileError(f"Faylda {MAX_ROWS} tadan ortiq qator bor. Uni bir necha faylga bo'lib yuklang")
        if header_at is None:
            raise ExcelFileError("Sarlavha qatori topilmadi: «%s» varag'ining birinchi qatorida ustun nomlari (Tur, Savol matni, Bo'lim ...) bo'lishi kerak" % name)
        out.keys = list(keys.values())
        missing = [HEADERS[k] for k in REQUIRED_KEYS if k not in out.keys]
        if missing:
            raise ExcelFileError("Majburiy ustun(lar) topilmadi: " + ", ".join(missing))
        for n, row in buffered:
            fields = {k: row[j] if j < len(row) else None for j, k in keys.items()}
            if str(fields.get("mark") or "").strip().upper() == SAMPLE_MARK and not include_samples:
                out.skipped_samples += 1
                continue
            out.rows.append(ExcelRow(n, fields))
        return out
    finally:
        wb.close()


# ---------------------------------------------------------------- yozish
_HEAD_FILL = PatternFill("solid", fgColor="6C3BFF")
_WIDTHS = {"text": 50, "code": 38, "blocks": 32, "targets": 28, "answer": 14, "template": 38, "solution": 34, "ix_json": 40,
           "explanation_en": 40, "uz_javob": 28, "uz_nega": 40, "uz_xato": 40, "uz_eslab": 28, "note": 24, "source_file": 20,
           "correct": 14, "section": 9, "type": 11, "bank": 10, "module": 8, "num": 6, "mark": 9, "mono": 12,
           "needs_review": 11, "verified": 11, "prefilled": 14, "expected": 20, "top_label": 14, "bottom_label": 14}
LISTS = {
    "mark": [SAMPLE_MARK], "bank": list(BANKS), "module": [1, 2, 3, 4], "section": list(SECTION_NAMES),
    "type": list(TYPES), "needs_review": ["ha"], "verified": ["ha"], "mono": ["ha", "yo'q"],
}


def _put(cell, value):
    if value is None or value == "":
        return
    if isinstance(value, str):
        value = ILLEGAL_CHARACTERS_RE.sub("", value)
        cell.value = value
        if value.startswith("="):
            cell.data_type = "s"       # Excel uni formula deb ishga tushirmasin
    else:
        cell.value = value


def questions_workbook(rows, extra_sheets=True, modules=None):
    """rows: fields lug'atlari ro'yxati (decompile_question natijasi). Savollar + Qiymatlar + Bo'limlar varaqlari.
    modules: «Modul» ustuni ro'yxatidagi raqamlar (qo'shimcha modullar bilan); berilmasa rasmiy 1–4."""
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    keys = [k for k, _ in COLUMNS]
    for j, (k, h) in enumerate(COLUMNS, start=1):
        c = ws.cell(1, j, h)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), _HEAD_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(j)].width = _WIDTHS.get(k, 16)
        if k in TEXT_FORMAT_KEYS:
            ws.column_dimensions[get_column_letter(j)].number_format = "@"   # ustun bo'yicha: bo'sh qatorlar yaratilmaydi
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 30
    for i, fields in enumerate(rows, start=2):
        for j, k in enumerate(keys, start=1):
            c = ws.cell(i, j)
            _put(c, fields.get(k))
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if k in ("code", "template", "solution") and c.value:
                c.font = Font(name="Consolas")
    if extra_sheets:
        wv = wb.create_sheet("Qiymatlar")
        ranges = {}
        lists = {**LISTS, "module": list(modules)} if modules else LISTS
        for j, (k, vals) in enumerate(lists.items(), start=1):
            wv.cell(1, j, HEADERS[k]).font = Font(bold=True)
            for i, v in enumerate(vals, start=2):
                wv.cell(i, j, v)
            ranges[k] = f"Qiymatlar!${get_column_letter(j)}$2:${get_column_letter(j)}${len(vals) + 1}"
        for k, rng in ranges.items():
            col = get_column_letter(keys.index(k) + 1)
            dv = DataValidation(type="list", formula1="=" + rng, allow_blank=True, showErrorMessage=True,
                                errorTitle="Noto'g'ri qiymat", error="Ro'yxatdan tanlang")
            ws.add_data_validation(dv)
            dv.add(f"{col}2:{col}{MAX_ROWS + 1}")
        wb_s = wb.create_sheet("Bo'limlar")
        for j, h in enumerate(("Bo'lim", "Nomi", "Modul"), start=1):
            wb_s.cell(1, j, h).font = Font(bold=True)
        for i, (code, name) in enumerate(SECTION_NAMES.items(), start=2):
            wb_s.cell(i, 1, code)
            wb_s.cell(i, 2, name)
            wb_s.cell(i, 3, int(code.split(".")[0]))
        wb_s.column_dimensions["B"].width = 36
        wv.column_dimensions["A"].width = 14
    return wb


def workbook_bytes(wb):
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def errors_workbook(failed):
    """Xatoli qatorlarni tuzatib qayta yuklash uchun fayl: oddiy format + oxirida «Xato xabari» ustuni (qayta yuklashda e'tiborga olinmaydi)."""
    wb = questions_workbook([r.fields for r in failed], extra_sheets=False)
    ws = wb[SHEET]
    col = len(COLUMNS) + 1
    c = ws.cell(1, col, "Xato xabari")
    c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="D64545")
    ws.column_dimensions[get_column_letter(col)].width = 60
    for i, r in enumerate(failed, start=2):
        cell = ws.cell(i, col, f"[{r.number}-qator] " + " | ".join(str(e) for e in r.errors))
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    return wb


_H1 = Font(bold=True, size=16, color="6C3BFF")
_H2 = Font(bold=True, size=12, color="FFFFFF")
_H2_FILL = PatternFill("solid", fgColor="6C3BFF")
_TH = Font(bold=True)
_TH_FILL = PatternFill("solid", fgColor="E8E1FF")
_SAMPLE_FILL = PatternFill("solid", fgColor="F1F1F5")
_REQUIRED_FILL = PatternFill("solid", fgColor="FFF3C4")


def _instruction_sheet(wb):
    """«Ko'rsatma» varag'i: matn pcep.guide dan (sahifadagi «Yordam» bilan bir xil manba)."""
    from . import guide
    ws = wb.create_sheet("Ko'rsatma", 0)
    widths = (24, 34, 44, 44)
    for j, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    wrap = Alignment(wrap_text=True, vertical="top")
    row = [1]

    def line(values, font=None, fill=None, merge=True, height=None):
        r = row[0]
        for j, v in enumerate(values, start=1):
            c = ws.cell(r, j, v)
            c.alignment = wrap
            if font:
                c.font = font
            if fill:
                c.fill = fill
        if merge and len(values) == 1:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(widths))
            n = len(str(values[0])) // 120 + 1 + str(values[0]).count(chr(10))
            ws.row_dimensions[r].height = height or max(18, 16 * n)
        else:
            longest = max((len(str(v)) / max(1, widths[j] * 1.1) for j, v in enumerate(values)), default=1)
            ws.row_dimensions[r].height = height or max(18, 16 * (int(longest) + 1))
        row[0] += 1

    def head(text):
        row[0] += 1
        line([text], font=_H2, fill=_H2_FILL, height=22)

    def table(header, rows):
        line(header, font=_TH, fill=_TH_FILL)
        for r in rows:
            line(list(r))

    line(["PCEP savollarini Excel orqali qo'shish"], font=_H1, height=28)
    line(["Bu varaq faqat o'qish uchun. Savollarni «Savollar» varag'iga yozing."])

    head("1. Qisqacha: 5 qadam")
    for i, t in enumerate(guide.STEPS, 1):
        line([f"{i}. {t}"])
    line([guide.limits(MAX_ROWS, MAX_FILE_BYTES // 1024 // 1024)])

    head("2. PCEP imtihoni tuzilmasi (savollar shunga mos bo'lishi kerak)")
    e = guide.EXAM
    line([f"{e['modules']} ta modul, imtihonda {e['questions']} ta savol, {e['minutes']} daqiqa, o'tish bali {e['pass_percent']}%. "
          "Aralash test va imtihon rejimida savollar modullarga quyidagicha taqsimlanadi:"])
    table(["Modul", "Nomi", "Imtihondagi ulushi", f"{e['questions']} savolda taxminan"],
          [(n, title, f"{w}%", f"{k} ta") for n, title, w, k in e["split"]])
    line(["Aralash testga faqat «module» bankidagi savollar kiradi. Practice va Final banklari alohida testlar."])

    head("3. Savol turlari (6 ta)")
    table(["Tur", "Nima", "O'quvchi nimani ko'radi", "Qaysi ustunlar to'ldiriladi"],
          [(f"{t} — {name}", what, sees, cols) for t, name, what, sees, cols in guide.TYPES])

    head("4. Ustunlar")
    table(["Ustun", "Qachon kerak", "Izoh", ""],
          [(HEADERS[k], when, note, "") for k, (when, note) in guide.COLUMN_INFO.items()])
    for r in range(row[0] - len(guide.COLUMN_INFO), row[0]):
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
        ws.row_dimensions[r].height = max(18, 16 * (len(str(ws.cell(r, 3).value)) // 85 + 1))

    head("5. Interaktiv savollar (match, order, categorize, code_gap) qoidalari")
    for t in guide.INTERACTIVE_RULES:
        line(["• " + t])

    head("6. Ko'p uchraydigan xatolar")
    table(["Xabar", "Sababi va chorasi", "", ""], [(a, b, "", "") for a, b in guide.COMMON_ERRORS])
    for r in range(row[0] - len(guide.COMMON_ERRORS), row[0]):
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        ws.row_dimensions[r].height = max(30, 16 * (len(str(ws.cell(r, 1).value)) // 24 + 1))

    head("7. Mavjud savollarni o'zgartirish")
    line([guide.UPDATE_NOTE])
    ws.sheet_view.showGridLines = False
    return ws


def template_workbook(modules=None):
    """Teacher shabloni: Ko'rsatma + Savollar (NAMUNA qatorlari) + Qiymatlar + Bo'limlar. Sarlavhalarga izoh (kursor ustida) qo'shilgan."""
    from openpyxl.comments import Comment
    from . import guide
    from .template_samples import SAMPLES
    wb = questions_workbook(SAMPLES, modules=modules)
    ws = wb[SHEET]
    for j, (k, _h) in enumerate(COLUMNS, start=1):
        when, note = guide.COLUMN_INFO[k]
        c = ws.cell(1, j)
        c.comment = Comment(f"{when}. {note}", "Bilimdon", width=320, height=110)
        if when == "MAJBURIY":
            c.fill = PatternFill("solid", fgColor="D64545")
    for i in range(2, len(SAMPLES) + 2):
        for j in range(1, len(COLUMNS) + 1):
            c = ws.cell(i, j)
            c.fill = _SAMPLE_FILL
            if j == 1:
                c.font = Font(bold=True, color="888888")
    _instruction_sheet(wb)
    for sheet in wb.worksheets:
        sheet.sheet_view.tabSelected = False
    wb.active = 0
    wb.worksheets[0].sheet_view.tabSelected = True
    return wb
