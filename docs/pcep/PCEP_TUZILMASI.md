# PCEP bo'limi: tuzilma, import va holat hisoboti

Birinchi tuzilma hisoboti 2026-11-23 da yozilgan (o'sha paytda kod o'zgartirilmagan). **Keyin savol qo'shish to'liq yo'lga qo'yildi (1–5-bosqichlar)**; hujjat shunga moslab yangilandi. Eski kamchiliklar jadvali 7-bo'limda holati bilan keltirilgan.

Fayllar:

| Fayl | Nima |
|---|---|
| `docs/pcep/SAVOL_QOSHISH.md` | o'qituvchi uchun qisqa yo'riqnoma (forma va Excel) |
| `docs/pcep/pcep_savollar_shablon.xlsx` | Excel shablon: Ko'rsatma / Savollar (7 NAMUNA qatori) / Qiymatlar / Bo'limlar. Kodda quriladi, `python docs/pcep/build_template.py` bilan qayta yoziladi (test sinxronligini tekshiradi) |
| `docs/pcep/build_template.py` | shablonni qayta yaratish |
| `docs/pcep/samples.json` | bazadagi haqiqiy namunalar (NAMUNA qatorlari shulardan olingan) |
| `docs/pcep/backup_export.py`, `docs/pcep/backup/` | bazadagi savollarning JSON zaxirasi (migratsiyadan oldin olingan) |
| `docs/pcep/qoshimcha_savollar_18.xlsx` | 18 ta qo'shimcha modul savoli (1-modulga 7, 2-ga 2, 3-ga 7, 4-ga 2): lokal bazada har modul 28/33/28/33 dan 35 taga yetdi. Import formatida; javoblari `pcep/test_extra_questions.py` da haqiqiy Python bilan tekshiriladi |
| `docs/pcep/PCEP_TUZILMASI.md` | shu hujjat |

Kod: `pcep/question_service.py` (tekshirish/yozish/qaytarish: yagona servis), `pcep/excel_io.py`, `pcep/excel_import.py`, `pcep/export.py`, `pcep/manage_views.py` (sahifalar), `pcep/guide.py` (ko'rsatma matni), `pcep/template_samples.py`, `pcep/sandbox.py`, `pcep/fingerprint.py`.

> **Hozirgi holat:** 6 tur ham Excel (`/panel/pcep/savollar/import/`, `import_pcep_excel`) va forma (`/panel/pcep/savollar/yangi/`) orqali qo'shiladi, tahrirlanadi, nusxalanadi va (ishlatilmagan bo'lsa) o'chiriladi. Eski Excel→JSON konvertor olib tashlangan. `import_pcep` (JSON) va admin ham ishlaydi.

---

## 1. Modellar (`pcep/models.py`)

| Model | Maydonlar (qisqacha) |
|---|---|
| `PcepModule` | `number` (unikal: rasmiy 1–4, qo'shimcha 5, 6, …), `title`, `exam_weight` (%; qo'shimchada 0). `OFFICIAL = (1, 2, 3, 4)`, `is_extra` |
| `PcepQuestion` | `bank` (`module` / `practice` / `final`), `module` (FK, null), `section` ("1.1"…"4.3"), `text`, `code`, `image`, `question_type`, `interaction` (JSON), `source_file`, `source_ref`, `converted_from`, `explanation_uz` (JSON), `explanation_en` (matn), `fingerprint` (unikal, `editable=False`), `verified`, `needs_review`, `review_note` |
| `PcepOption` | `question` (FK), `text`, `is_correct`, `order` — faqat single/multiple uchun |
| `PcepAttempt` | `student` (FK), `user` (FK, null), `mode` (module/mixed/exam/mistakes/practice/final), `module`, `total`, `correct`, `percent`, `duration_seconds`, `timed`, `started_at`, `finished_at` |
| `PcepAttemptAnswer` | `attempt`, `question`, `order`, `option_order` (JSON, aralashtirilgan tartib), `selected_option_ids` (JSON), `response` (JSON, interaktivlar uchun), `is_correct`, `flagged` |

Modullar (import `ensure_modules()` yaratadi): 1 — Computer Programming and Python Fundamentals (18%), 2 — Control Flow (29%), 3 — Data Collections (25%), 4 — Functions and Exceptions (28%).

**Qo'shimcha modullar** (`pcep/modules.py`, sahifa: `/panel/pcep/modullar/`). O'qituvchi nom beradi, raqam o'zi qo'yiladi (eng kattasidan keyingisi, kamida 5), `exam_weight=0`.
- O'quvchilar uchun o'z modul testi bor (`/pcep/start/<raqam>/`); savoli yo'q qo'shimcha modul o'quvchiga ko'rinmaydi. Aralash test va imtihon faqat rasmiy 1–4 dan (`MIXED_BASE`).
- Savol qoidasi: qo'shimcha modulda `section` ixtiyoriy, berilsa istalgan PCEP bo'limi bo'lishi mumkin (moslik tekshirilmaydi); modul bazada bo'lishi shart. Bo'limsiz savol statistikasi modul raqami bo'yicha yig'iladi (`5-modul`).
- Takror (`fingerprint`) har qo'shimcha modul ichida alohida tekshiriladi (`fingerprint.scope`: `module#5`), shuning uchun 1–4-modul savolini qo'shimcha modulga ham qo'shsa bo'ladi. Rasmiy 1–4 modul avvalgidek bitta to'plam; ularning, Practice va Final savollarining barmoq izi o'zgarmagan.
- Nomini o'zgartirish mumkin; o'chirish faqat bo'sh modulda (savollari va urinishlari yo'q). Rasmiy modullar o'zgarmaydi.

**«Qayerga qo'shamiz?»** Yangi savol sahifasi avval joyni so'raydi (modul, Practice yoki Final), keyin turni (`?qayerga=` forma boshlang'ich qiymati). Excel import ham so'raydi: *Fayldagidek* (har qatordagi Bank va Modul) yoki bitta modul / test — unda fayldagi Bank va Modul e'tiborga olinmaydi, Bo'lim qoladi (`excel_import.parse_target` / `target_fields`; buyruqda `--target`). Ikkala sahifada ham shu joyning o'zida yangi modul qo'shsa bo'ladi.

## 2. Savol turlari (kodda 6 ta)

Manba: `PcepQuestion.TYPES`. Hammasi: **single, multiple, match, order, categorize, code_gap**. Qo'shimcha tur kodda topilmadi.

| Tur | Tavsif | Ma'lumot tuzilmasi | Qayerda ishlanadi | Excel'da qanday yoziladi |
|---|---|---|---|---|
| `single` | Bitta to'g'ri javobli test | `PcepOption` qatorlari (2+, aynan bittasi `is_correct`) | Import: `import_pcep.py` (`parse_item`). Server: `services.grade_answer`. Ko'rsatish: `templates/pcep/attempt.html` (`kind==='single'`), natija `review.html`, `views._client_item` | Variant A–F + To'g'ri javob (harf) |
| `multiple` | 2+ to'g'ri javob ("Select two answers") | xuddi shunday, 2+ ta `is_correct` | xuddi shunday (`cur.multiple`, `n_correct` ko'rsatiladi, qaysilari — yo'q) | Variant A–F + To'g'ri javoblar (`A, C`) |
| `match` | Har bir *target*ga bitta blok | `interaction`: `items[{id,text}]`, `targets[{id,text,is_code}]`, `answer{target_id: item_id}` | Yuklash: `convert_interactive.py`. Baholash: `services.interactive_correct`. UI: `attempt.html` (`kind==='match'`), review: `views._interactive_card` | Bloklar / Katakchalar / Javob ustunlari (JSON'siz) |
| `order` | Tartiblash (yuqori → past) | `interaction`: `items[{id,text}]`, `answer[id,…]` (to'g'ri tartib), `top_label`, `bottom_label` | xuddi shunday (`kind==='order'`) | Bloklar (to'g'ri tartibda), Yuqori/Pastki yorliq |
| `categorize` | Elementlarni toifalarga | `interaction`: `items[{id,text,is_code}]`, `categories[{id,label}]`, `answer{item_id: cat_id}`, `prefilled{item_id: cat_id}` (oldindan joylangan) | xuddi shunday (`kind==='categorize'`) | Bloklar / Toifalar / Javob / Oldindan joylangan |
| `code_gap` | Kodga bloklarni joylash | `interaction`: `blocks[{id,text}]`, `template` (`{{g1}}`… kataklar), `answer{g1: block_id}`, `solution` (to'g'ri kod), `alternatives[{…}]`, `result` (ixtiyoriy, review'da ko'rsatiladi) | xuddi shunday (`kind==='code_gap'`) | Bloklar / Kod shabloni `{{1}}` / Javob / To'g'ri kod / Kutiladigan natija |

JS qismi bitta faylda: `templates/pcep/attempt.html` ichidagi `attemptApp()` (sudrab tashlash — Pointer Events, bosib tanlash ham ishlaydi). Alohida `.js` fayl yo'q.

### Baholash (serverda, `pcep/services.py`)

- **single/multiple:** tanlangan variantlar to'plami to'g'ri javoblar to'plamiga **aynan teng** bo'lsa to'g'ri, aks holda xato. **Qisman ball yo'q.** Javobsiz — xato.
- **order:** `response.order == answer` (to'liq mos bo'lishi kerak).
- **match / categorize / code_gap:** `response.slots` `answer` ga (yoki `alternatives` dan biriga) teng bo'lishi kerak. **Hamma katak to'g'ri bo'lmasa — savol xato.** match va code_gap'da bitta blokni ikki katakka qo'yish — xato.
- **Qisman natija** (`slot_report`) faqat sharh sahifasida ko'rsatiladi ("To'g'ri joylashtirilgan: 3/5"), ballga ta'sir qilmaydi.
- Brauzerga to'g'ri javoblar **yuborilmaydi** (`_client_item`, testlar bilan tasdiqlangan).
- O'tish bali: `PASS_PERCENT = 70` (`pct >= 70`).

### Bazadagi haqiqiy misollar (har tur uchun bittadan)

**single** — `final #5`, bo'lim 1.1
> A binary code consists of:
> - ✅ a sequence of bits which encodes machine instructions.
> - ❌ a list of keywords.
> - ❌ a set of a certain alphabet symbols.
> - ❌ a sequence of ASCII characters.

**multiple** — `final #3`, bo'lim 1.4
> Which of the following expressions evaluate to a zero result? (Select two answers.)
> - ✅ `1 // 3 * 3 ** 0`
> - ✅ `1 ** 2 - 4 // 3`
> - ❌ `4 - 3 // 2 + 1`
> - ❌ `4 / 2 + 2 ** 1`

**match** — `final #2`, bo'lim 1.3: "Drag and drop the literals to match their data type names."
```json
{"items":[{"id":"b1","text":"Integer"},{"id":"b2","text":"String"},{"id":"b3","text":"Boolean"},{"id":"b4","text":"Float"}],
 "targets":[{"id":"t1","text":"\"\\\"\"","is_code":true},{"id":"t2","text":"False","is_code":true},{"id":"t3","text":"-1_999","is_code":true},{"id":"t4","text":"-1.999","is_code":true}],
 "answer":{"t1":"b2","t2":"b3","t3":"b1","t4":"b4"}}
```
To'g'ri javob: `"\""` → String, `False` → Boolean, `-1_999` → Integer, `-1.999` → Float.

**order** — `final #7`, bo'lim 1.4: "Arrange the arithmetic operations in the order which reflects their priorities…"
```json
{"items":[{"id":"i1","text":"ADDITION"},{"id":"i2","text":"DIVISION"},{"id":"i3","text":"EXPONENTIATION"}],
 "answer":["i3","i2","i1"],"top_label":"Eng yuqori ustuvorlik","bottom_label":"Eng past ustuvorlik"}
```
To'g'ri javob: EXPONENTIATION → DIVISION → ADDITION.

**categorize** — `module 1 #11`, bo'lim 1.3: "Decide which variable names are legal in Python…"
```json
{"items":[{"id":"i1","text":"i_am_a_variable","is_code":true},{"id":"i2","text":"for","is_code":true},{"id":"i3","text":"2nd_class","is_code":true},
          {"id":"i4","text":"_fun","is_code":true},{"id":"i5","text":"For","is_code":true},{"id":"p1","text":"samplevariable","is_code":true},{"id":"p2","text":"@home","is_code":true}],
 "categories":[{"id":"c1","label":"Legal names ✓"},{"id":"c2","label":"Illegal names ✗"}],
 "answer":{"i1":"c1","i2":"c2","i3":"c2","i4":"c1","i5":"c1","p1":"c1","p2":"c2"},"prefilled":{"p1":"c1","p2":"c2"}}
```

**code_gap** — `final #1`, bo'lim 1.5: "Insert the code boxes in the correct positions … (some code boxes will not be used.)"
```json
{"blocks":[{"id":"b1","text":"="},{"id":"b2","text":"\"Enter major version number:\" )"},{"id":"b3","text":"input("},{"id":"b4","text":")"},{"id":"b5","text":"int("},{"id":"b6","text":"=="},{"id":"b7","text":"float("}],
 "template":"version {{g1}}{{g2}}{{g3}}{{g4}}{{g5}}",
 "answer":{"g1":"b1","g2":"b5","g3":"b3","g4":"b2","g5":"b4"},
 "solution":"version = int(input(\"Enter major version number:\"))","alternatives":[]}
```

## 3. Import: savollar bazaga qanday kiradi

| Yo'l | Holat |
|---|---|
| **Excel**: `/panel/pcep/savollar/import/` yoki `python manage.py import_pcep_excel fayl.xlsx [--update] [--dry-run] [--only-valid] [--include-samples]` | 6 tur ham. Avval tekshiriladi (✓/⚠/✗, qator raqami va ustun nomi bilan), keyin tasdiqlanadi; hammasi bitta tranzaksiyada. |
| **Forma**: `/panel/pcep/savollar/yangi/<tur>/`, `.../<id>/`, `.../<id>/nusxa/`, `.../<id>/ochirish/` | 6 tur ham, jonli ko'rinish va «Sinab ko'rish». |
| **Eksport**: `/panel/pcep/savollar/eksport/` yoki `export_pcep_excel` | Import formatida, tushuntirishlari bilan; qaytarib yuklasangiz hech narsa o'zgarmaydi. |
| `python manage.py import_pcep pcep/data` | JSON, `single`/`multiple`; `explanation_uz` va `verified`ni ham o'qiydi; (bank, modul, №) band bo'lib matni boshqa bo'lsa — xato (jimgina tashlanmaydi); `--dry-run` hech narsa yozmaydi. |
| `python manage.py convert_interactive [--path ...] [--no-create]` | `interactive.json` dan interaktivlarni qo'llaydi; `eval` yo'q (`ast.literal_eval`), kod sandbox'da. |
| Django admin | Ishlaydi; ketma-ket qo'shganda `fingerprint` xatosi tuzatilgan. |

Foydalanuvchi kiritgan ma'lumot hech qaysi yo'lda `eval/exec` ga tushmaydi (testda AST orqali tekshiriladi). Kod faqat `pcep/sandbox.py` orqali ajratilgan jarayonda (`python -I`, 3 soniya, bo'sh muhit, tarmoqsiz) ishga tushadi va faqat code_gap «Kutiladigan natija» tekshiruvi uchun.

### `import_pcep` kutadigan JSON (har bir element)

| Kalit | Majburiy | Izoh |
|---|---|---|
| `bank` | yo'q (standart `module`) | `module` / `practice` / `final` |
| `module` | `bank=module` uchun amalda ha | 1–4 (Excel importida qo'shimcha modul raqami ham). Bo'sh bo'lsa `section` ning birinchi raqamidan olinadi (`"2.1"` → 2) |
| `num` | ha (amalda) | Tartib raqami → `source_ref`. **Takror aniqlash uchun ishlatiladi** |
| `section` | yo'q (lekin tavsiya) | "1.1"…"4.3" |
| `text` | **ha** | bo'sh bo'lsa xato |
| `code` | yo'q | kod bloki |
| `type` | yo'q | `single`/`multiple`; berilmasa to'g'ri javoblar soni bo'yicha aniqlanadi |
| `options[{text, correct}]` | **ha** | kamida 2 ta, kamida 1 ta `correct` |
| `explanation_en` | yo'q | saqlanadi |
| `source_file`, `note` (→ `review_note`, 300 belgi), `needs_review`, `converted_from`, `image` (JSON fayli yonidagi nisbiy yo'l) | yo'q | |
| `unsupported` | — | qiymati bor bo'lsa element rad etiladi |

`explanation_uz` kaliti o'qiladi (`{javob, nega, xato, eslab}`); `verified` ham.

**Tekshiruv xabarlari (`parse_item`):** "savol matni bo'sh" · "variantlar 2 tadan kam" · "to'g'ri javob belgilanmagan" · "single savolda to'g'ri javob soni 1 emas" · "multiple savolda to'g'ri javoblar 2 tadan kam" · "qo'llab-quvvatlanmaydi: tur …" / "qo'llab-quvvatlanmaydi: …" (`unsupported`).
**Takror:** `fingerprint` (sha256: bank + matn + kod) yoki (`bank`, `modul`, `num`) bo'yicha mavjud bo'lsa — **jimgina o'tkazib yuboriladi** (hisobotda "takror" soni).
**Hisobot:** modul/bank bo'yicha "yuklandi / takror", jami, xatolar ro'yxati (`bank:modul#num: sabab`), "Tekshirilmagan/aylantirilgan savollar" ro'yxati.
`--dry-run`: hech narsa saqlamaydi, **lekin 4 ta `PcepModule` qatorini `update_or_create` qiladi** (qiymatlar o'zgarmaydi).

### `interactive.json` formati (`convert_interactive` uchun)

Element: `bank`, `module`, `ref` (= `num`), `type`, `text`, `section`, `interaction` (2-bo'limdagi tuzilmalar), `explanation_uz` (`{javob, nega, xato, eslab}`), `verify` (ixtiyoriy; code_gap uchun `setup`/`suffix`/`expect`).
Har bir element avtomatik tekshiriladi (`verify_item`): `match` — `eval()` bilan Python turlari, `order` — faqat `ADDITION/DIVISION/…` operator nomlari ustuvorlik jadvali bilan, `categorize` — `isidentifier()`+kalit so'z; `code_gap` — shablon+`solution` yig'indisi, `expect` bo'lsa kod ishga tushiriladi, bo'lmasa faqat `compile`. O'tmasa `verified=False`, `needs_review=True`.

## 4. Tushuntirishlar

- **`explanation_uz`** (JSON, `PcepQuestion`): `{"javob","nega","xato","eslab"}`. `review.html` shu to'rtta kalitni ko'rsatadi ("Javob", "Nega shunday", "Boshqa variantlar nega xato", "💡 Eslab qoling"); bo'sh bo'lsa "tushuntirish hali yo'q".
- **`explanation_en`** (matn): manbadagi inglizcha izoh. **Hech bir shablonda ko'rsatilmaydi.**
- Kiritish: Excel va formada UZ ustunlari (`UZ: Javob`, `UZ: Nega shunday`, `UZ: Nega boshqalari xato`, `UZ: Eslab qoling`) va `Asl izoh (EN)` bor; JSON importi ham ikkalasini o'qiydi. Yangilashda UZ kalitlari alohida-alohida birlashtiriladi (berilmagan kalit tegilmaydi).

## 5. Aralash test va imtihon (`pcep/services.py`)

- `MIXED_BASE = {1:5, 2:9, 3:8, 4:8}` (imtihon nisbati). `mixed_distribution(total)` — eng katta qoldiq usuli; 30 savolda aynan 5/9/8/8.
- Faqat `bank="module"` savollaridan olinadi (practice/final banklar aralash testga kirmaydi). Tanlash: `weighted_sample` — avval ko'p xato qilingan savollar ustuvor (`og'irlik = 1 + 2·xatolar`).
- **Aralash test:** hajmi 10/20/30 yoki "Hammasi" (`size=0` → 60). **Imtihon rejimi** (`kind="exam"`): `EXAM_TOTAL=30`, `EXAM_SECONDS=40·60`, taymer majburiy. Boshqa taymerli testlar: `savollar × 80 soniya`. Practice/Final: bankdagi hamma savol (30 ta), 40 daqiqa.
- O'tish: `PASS_PERCENT = 70`.
- Natija sahifasi: modullar kesimi, eng zaif modul, interaktivlar uchun qisman hisob; statistika sahifasi: modul o'sishi, eng ko'p xato qilingan bo'limlar (`SECTION_NAMES`), "imtihonga tayyorlik" (oxirgi 3 aralash/imtihon o'rtachasi).

## 6. Bazadagi hozirgi holat (faqat o'qildi)

Jami **122 savol**, 340 variant, 25 urinish (17 tugatilgan), 442 javob.

| Bank | Soni | Modul 1 | Modul 2 | Modul 3 | Modul 4 |
|---|---|---|---|---|---|
| module | 62 | 17 | 16 | 13 | 16 |
| practice | 30 | 7 | 8 | 7 | 8 |
| final | 30 | 7 | 8 | 7 | 8 |

(practice/final savollarida `module` bo'limdan hisoblab qo'yilgan.)

| Tur | module | practice | final | Jami |
|---|---|---|---|---|
| single | 32 | 15 | 15 | **62** |
| multiple | 11 | 6 | 6 | **23** |
| code_gap | 14 | 7 | 7 | **28** |
| match | 2 | 1 | 1 | **4** |
| order | 2 | 1 | 1 | **4** |
| categorize | 1 | 0 | 0 | **1** |

Modul testlari bo'yicha tur: 1-modul — single 6, multiple 2, match 2, order 2, categorize 1, code_gap 4; 2-modul — single 10, code_gap 6; 3-modul — single 6, multiple 5, code_gap 2; 4-modul — single 10, multiple 4, code_gap 2.
Bo'limlar: 1.1:8, 1.2:2, 1.3:5, 1.4:8, 1.5:8, 2.1:12, 2.2:20, 3.1:12, 3.2:7, 3.3:8, 4.1:2, 4.2:18, 4.3:12. Bo'limsiz savol: 0. Rasmli: 0. Kodli: 60.

- `explanation_uz` bor: **122/122**; `explanation_en` bor: 122/122.
- `verified=True`: **122/122**; `verified=False`: 0.
- `needs_review=True`: **2** ta — `module 1 #10` (multiple; manbadagi izohda ifoda xato) va `module 4 #10` (single; "width gets 2" nomuvofiqligi).
- Interaktivlarda qolib ketgan eski variantlar: 0; bo'sh `interaction`: 0; single/multiple variant mosligi (1 yoki 2+ to'g'ri) buzilgani: 0.
- Qo'shimcha: `data/*.json` jami 123 ta element, bazada 122 (1 ta takror o'tkazib yuborilgan). `interactive.json`: 28 noyob savol → 37 ta yozuv (nusxalari bilan).

## 7. Kamchiliklar: birinchi hisobotdagi ro'yxat va hozirgi holati

| № | Kamchilik | Holat |
|---|---|---|
| 1 | Excel import yo'q, interaktiv turlar qo'shilmaydi | **Hal qilingan:** Excel + forma, 6 tur. `convert_interactive` yo'li parametrli, `eval` olib tashlangan. |
| 2 | `explanation_uz` import qilinmaydi; repoda 85 ta single/multiple tushuntirishi yo'q | **Qisman:** import va Excel `explanation_uz` ni o'qiydi/yozadi. Lekin `pcep/data/*.json` fayllari hali boyitilmagan: baza yo'qolsa shu 85 ta tushuntirish faqat `docs/pcep/backup/` JSON zaxirasidan tiklanadi. |
| 3 | Admin'da ikkinchi savolda `fingerprint` xatosi | **Hal qilingan** (`save()`/`clean()`), testlangan. |
| 4 | Band № bilan kelgan yangi matn jimgina tashlanadi | **Hal qilingan:** endi xato (qator va ustun bilan); Excel'da bo'sh № — avtomatik. |
| 5 | Taymer faqat brauzerda | **O'zgartirilmagan** (vazifa shartiga ko'ra tegilmadi). |
| 6 | Rasm ko'rsatilmaydi, `explanation_en` ko'rsatilmaydi | **O'zgartirilmagan** (rasm ko'rsatilishi tegilmasin degan shart). Excel/formada rasm maydoni yo'q. |
| 7 | «Aralash — Hammasi» 60 so'raydi, 55 qaytaradi | **O'zgartirilmagan** (vazifa shartiga ko'ra tegilmadi). |
| 8 | `--dry-run` ham `PcepModule` yozadi | **Hal qilingan:** `import_pcep --dry-run` va `import_pcep_excel --dry-run` hech narsa yozmaydi. |
| 9 | Testlarda qattiq `122/37` | **Hal qilingan:** testlar ma'lumot fayllaridan hisoblaydi. |
| 10 | Variant bo'yicha alohida tushuntirish yo'q | **O'zgartirilmagan.** |

Yangi cheklovlar va ochiq nuqtalar:
- Forma va Excel `single`/`multiple` uchun faqat 6 tagacha variant (A–F) ko'rsatadi; bazada 6 dan ko'p variantli savol bo'lsa, forma ogohlantiradi.
- Ishlatilgan savolni (urinishlarda bor) o'chirib bo'lmaydi: `PcepAttemptAnswer` CASCADE bog'langan, o'chirsa o'quvchi natijalari buziladi. Arxivlash maydoni yo'q.
- `fingerprint` interaktivlar uchun interaction JSON'ga bog'liq (id va tartib ham), shuning uchun mazmunan bir xil takrorlarni qo'shimcha «mazmun bo'yicha» tekshiruv ushlaydi (`question_service._find_duplicate`).
- Sandbox faqat Python bilan ajratilgan jarayon (vaqt, bo'sh muhit, tarmoqsiz), konteyner emas. Faqat o'qituvchi yozgan kodni, faqat «Kutiladigan natija» bo'lsa ishga tushiradi; bir importda ko'pi bilan 50 ta.

### Birinchi hisobotdagi asl matn (tarixiy)

1. **Excel orqali import yo'q; interaktiv turlar umuman qo'shilmaydi.** `convert_interactive` yo'li qattiq (`pcep/data/interactive.json`), avval o'rin egasi oddiy savol talab qiladi, tekshiruv (`verify_item`) faqat mavjud savollarga moslashtirilgan: `match`da `eval()` bilan turlar, `order`da faqat 5 ta operator nomi, `categorize`da faqat nom-tekshiruvi — yangi, boshqa mazmundagi savol `verified=False` bo'ladi yoki xato beradi (`eval` esa ma'lumotga ishonishni talab qiladi). *Tavsiya:* `convert_interactive --path` parametri, tekshiruvni `verify.kind` bo'yicha tanlanadigan qilish, ixtiyoriy savol uchun "tekshirmasdan qabul qilish" rejimi; so'ng Excel ustunlari va konvertor to'g'ridan-to'g'ri import bo'ladi.
2. **Repo bazani qayta yarata olmaydi (ma'lumot repodan tashqarida).** Toza bazaga `import_pcep pcep/data` → `verified` faqat **37** ta (interaktivlar), `explanation_uz` faqat 37 ta; haqiqiy bazada esa 122/122. Ya'ni 85 ta single/multiple savolning o'zbekcha tushuntirishi va `verified=True` belgisi repoda hech qayerda yo'q (qanday kiritilgani — **topilmadi**). Baza yo'qolsa bu ma'lumot ham yo'qoladi. `import_pcep` `explanation_uz`ni umuman o'qimaydi. *Tavsiya:* bazadan `explanation_uz`ni eksport qilib repoga qo'shish va importni shu kalitga o'rgatish.
3. **Admin orqali savol qo'shib bo'lmaydi (ikkinchisidan).** `fingerprint` unikal, lekin `editable=False` va `save()`da to'ldirilmaydi → birinchi admin-savoli `""` bilan saqlanadi, ikkinchisi `IntegrityError` (sinovda tasdiqlandi). *Tavsiya:* `save()`da hisoblash yoki admin'da avto-to'ldirish.
4. **Takror aniqlash jimgina savolni yo'qotadi.** Mavjud (`bank`, `modul`, `num`) bilan kelgan YANGI matnli savol "takror" deb o'tkazib yuboriladi (faqat hisobotda son ko'rinadi, xato emas). Excel'da № ni takrorlash xavfli. *Tavsiya:* shu holatni xato/ogohlantirish sifatida chiqarish.
5. **Taymer faqat brauzerda.** Server `save`/`finish`da vaqtni tekshirmaydi; faqat `duration_seconds` qiymatini limit bilan cheklaydi. Imtihon rejimida vaqtdan keyin ham javob qabul qilinadi.
6. **Rasm qo'llab-quvvatlanishi yarim.** Model (`image`) va import (`image` yo'li) bor, lekin `views._client_item` va `attempt/review` shablonlari rasmni ko'rsatmaydi (rasmli savol 0 ta). `explanation_en` ham hech qayerda ko'rsatilmaydi.
7. **"Aralash test — Hammasi" 60 savol so'raydi, aslida 55 qaytaradi** (so'ralgan taqsimot 10/18/16/16, mavjud 17/16/13/16 → 10+16+13+16). Practice/Final banklari aralash testga hech qachon kirmaydi (faqat `bank=module`).
8. **`--dry-run` to'liq "quruq" emas:** `ensure_modules()` 4 ta `PcepModule`ni baribir `update_or_create` qiladi (qiymatlar bir xil bo'lsa o'zgarishsiz).
9. `verified` / `needs_review` maydonlari savol tanlashga ta'sir qilmaydi (faqat review sahifasida "tekshirilmoqda" ogohlantirishi). Testlarda `122`/`37` qattiq yozilgan (`test_import_produces_37_interactive_questions`) — savol qo'shilganda test sinadi.
10. Variantlarga alohida (per-option) tushuntirish yo'q; `explanation_uz` bitta kalitlar to'plami.

## 8. Savol qo'shish yo'riqnomasi

Alohida hujjatga ko'chirildi: **`docs/pcep/SAVOL_QOSHISH.md`** (shu matn `/panel/pcep/savollar/yordam/` sahifasida va shablonning «Ko'rsatma» varag'ida ham bor). Eski JSON-konvertor yo'riqnomasi (`pcep_excel_to_json.py`) endi yo'q.

### Qanday sinaladi
- `pcep/test_question_service.py` (servis qatlami), `pcep/test_excel.py` (Excel o'qish/yozish, buyruqlar, sahifalar, ruxsat), `pcep/test_stage4.py` (forma, ro'yxat, preview, «Sinab ko'rish», brauzer JS sintaksisi), `pcep/test_stage5.py` (shablon, namunalar, yordam, `SAVOL_QOSHISH.md` dagi yo'l va buyruqlar).
- Shablondagi 7 NAMUNA qatori testda o'qiladi, yuklanadi, haqiqiy baholash bilan to'g'ri deb topiladi va sharhda tushuntirishi ko'rinadi; eksport → yangilash o'zgarishsiz qaytadi.
