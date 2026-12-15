"""O'qituvchi uchun ko'rsatma MATNI — yagona manba: Excel shablonining «Ko'rsatma» varag'i va panel «PCEP → Yordam» sahifasi (/panel/pcep/savollar/yordam/) shuni ishlatadi.

Raqamlar (savollar soni, vaqt, o'tish bali, modul og'irliklari) kodning o'zidagi konstantalardan olinadi, qo'lda yozilmaydi.
"""
from . import services
from .question_service import COLUMNS, MODULE_DEFS, SECTION_NAMES

EXAM = {
    "modules": len(MODULE_DEFS), "questions": services.EXAM_TOTAL, "minutes": services.EXAM_SECONDS // 60,
    "pass_percent": services.PASS_PERCENT,
    "split": [(n, title, weight, services.MIXED_BASE[n]) for n, title, weight in MODULE_DEFS],
}

STEPS = [
    "Shablonni oching: «Savollar» varag'ida namuna qatorlari bor (Belgi = NAMUNA). Ular yuklanmaydi, faqat ko'rsatish uchun.",
    "O'z savollaringizni namuna qatorlari ostiga yozing. Belgi ustunini bo'sh qoldiring. Bo'lim, Tur kabi ustunlarda ro'yxatdan tanlang.",
    "Faylni saqlang (.xlsx) va panelda «PCEP savollari → Excel'dan yuklash» (/panel/pcep/savollar/import/) sahifasida yuklang. Avval faqat TEKSHIRILADI: har qator uchun ✓ / ⚠ / ✗ ko'rsatiladi, baza o'zgarmaydi.",
    "Natija yoqsa «Tasdiqlab yuklash»ni bosing. Xatoli qatorlar bo'lsa, ularni Excel'da yuklab oling, tuzating va qayta yuklang.",
    "Bitta-bitta qo'shish uchun «PCEP savollari → Yangi savol» (/panel/pcep/savollar/yangi/) sahifasidan foydalaning: o'ng tomonda o'quvchi ko'radigan ko'rinish chiqadi.",
]

# (tur, nomi, nima, o'quvchi nimani ko'radi, to'ldiriladigan ustunlar)
TYPES = [
    ("single", "Bitta javobli test", "Variantlardan aynan bittasi to'g'ri.", "Savol va variantlar; bittasini tanlaydi.",
     "Variant A…F, To'g'ri javob(lar) (masalan B)"),
    ("multiple", "Bir nechta javobli test", "2 yoki undan ko'p to'g'ri javob («Select two answers»).",
     "Variantlar va «N ta javobni tanlang». Qaysilari to'g'riligi ko'rsatilmaydi.", "Variant A…F, To'g'ri javob(lar) (masalan A, C)"),
    ("match", "Moslashtirish", "Har bir katakchaga bitta blok.", "Bloklarni katakchalarga sudraydi.",
     "Bloklar, Katakchalar, Javob (+ Kod shriftida)"),
    ("order", "Tartiblash", "Elementlarni to'g'ri tartibga qo'yish.", "Aralashtirilgan elementlarni sudrab yoki ↑↓ bilan tartiblaydi.",
     "Bloklar (TO'G'RI tartibda), ixtiyoriy Yuqori/Pastki yorliq"),
    ("categorize", "Guruhlash", "Elementlarni toifalarga ajratish.", "Elementlarni toifa qutilariga tashlaydi; ba'zilari oldindan joylangan bo'lishi mumkin.",
     "Bloklar, Katakchalar / Toifalar, Javob, ixtiyoriy Oldindan joylangan"),
    ("code_gap", "Kodga joylash", "Kod bo'laklarini bo'sh joylarga qo'yib kodni to'ldirish.", "Kod ichida bo'sh kataklar va kod bo'laklari banki (ba'zilari ortiqcha).",
     "Bloklar, Kod shabloni ({{1}}, {{2}}…), Javob, ixtiyoriy To'g'ri kod va Kutiladigan natija"),
]

# kalit -> (qachon kerak, izoh). Hamma COLUMNS kalitlari shu yerda bo'lishi shart (test tekshiradi).
COLUMN_INFO = {
    "mark": ("ixtiyoriy", "Faqat «NAMUNA» yozilsa, qator yuklanmaydi. O'z savollaringizda bo'sh qoldiring."),
    "bank": ("ixtiyoriy", "module (modul testi, standart) / practice / final. Ro'yxatdan tanlang."),
    "module": ("ixtiyoriy", "1–4 yoki qo'shimcha modul raqami (5, 6, … — «Modullar» sahifasida qo'shiladi). "
                            "Bo'sh qolsa Bo'limdan olinadi. 1–4 da Bo'limga to'g'ri kelmasa — xato. "
                            "Importda modul tanlansa, bu ustun e'tiborga olinmaydi."),
    "num": ("ixtiyoriy", "Tartib raqami. Bo'sh qolsa keyingi bo'sh raqam beriladi. Band raqam (boshqa matnli savol) — xato."),
    "section": ("MAJBURIY", "1.1 … 4.3 («Bo'limlar» varag'iga qarang). Statistika shunga tayanadi. "
                            "Qo'shimcha modulda ixtiyoriy (istalgan bo'lim yozilishi mumkin)."),
    "type": ("MAJBURIY", "single / multiple / match / order / categorize / code_gap."),
    "text": ("MAJBURIY", "Savol matni."),
    "code": ("ixtiyoriy", "Savol ostida ko'rsatiladigan kod (chekinishlar saqlanadi)."),
    **{f"option_{c}": ("single/multiple", f"Variant {c.upper()}. Kamida 2 ta variant kerak; bo'sh variant tashlab ketiladi.") for c in "abcdef"},
    "correct": ("single/multiple", "To'g'ri variant(lar) harfi: B yoki A, C. single — aynan bitta, multiple — kamida ikkita."),
    "blocks": ("interaktiv", "Har bir blok/element — YANGI QATORDA (katak ichida Alt+Enter). order'da to'g'ri tartibda yoziladi."),
    "targets": ("match/categorize", "match: katakchalar; categorize: toifalar nomi. Har biri yangi qatorda."),
    "answer": ("match/categorize/code_gap",
               "Har bir katakcha/element/katak uchun bitta qator: blokning (toifaning) RAQAMI (1 dan) yoki aynan matni."),
    "template": ("code_gap", "Kod; bo'sh joylar {{1}}, {{2}}, … (1 dan ketma-ket, har biri bir marta)."),
    "prefilled": ("categorize", "Oldindan joylangan elementlar: har qatorda element_raqami=toifa_raqami (masalan 6=1)."),
    "solution": ("code_gap", "To'g'ri kod. Bo'sh qolsa shablon va javoblardan avtomatik yig'iladi."),
    "expected": ("code_gap", "Kod ishga tushganda chiqadigan natija. Mos kelsa savol «tekshirilgan» bo'ladi, mos kelmasa — ogohlantirish."),
    "top_label": ("order", "Yuqori yorliq (bo'sh = «Eng yuqori»)."),
    "bottom_label": ("order", "Pastki yorliq (bo'sh = «Eng past»)."),
    "mono": ("match/categorize", "Bloklar kod shriftida ko'rinsinmi: ha / yo'q (bo'sh = ha)."),
    "ix_json": ("ilg'or", "Tayyor interaction JSON. To'ldirilsa, boshqa interaktiv ustunlar e'tiborga olinmaydi. Odatda kerak emas."),
    "explanation_en": ("ixtiyoriy", "Asl inglizcha izoh (o'quvchiga ko'rsatilmaydi)."),
    "source_file": ("ixtiyoriy", "Manba fayli nomi."),
    "needs_review": ("ixtiyoriy", "ha — savol keyin tekshirilishi kerak."),
    "verified": ("ixtiyoriy", "ha — savol tekshirilgan. code_gap'da «Kutiladigan natija» mos kelsa o'zi belgilanadi."),
    "note": ("ixtiyoriy", "Ichki izoh (300 belgigacha)."),
    "uz_javob": ("tavsiya", "O'quvchi sharhida: «Javob»."),
    "uz_nega": ("tavsiya", "O'quvchi sharhida: «Nega shunday»."),
    "uz_xato": ("tavsiya", "O'quvchi sharhida: «Nega boshqalari xato»."),
    "uz_eslab": ("tavsiya", "O'quvchi sharhida: «💡 Eslab qoling»."),
}

INTERACTIVE_RULES = [
    "Javob ustunida blokni RAQAM bilan (1 dan) yoki aynan matni bilan yozasiz. Bir xil matnli bloklar bo'lsa, raqam ishlating.",
    "match: bitta blok ikki katakchaga berilsa — xato (o'quvchi to'g'ri yecha olmaydi). Ortiqcha (chalg'ituvchi) bloklar bo'lishi mumkin.",
    "categorize: element va toifa raqamlari 1 dan boshlanadi. Oldindan joylangan: 6=1 degani «6-element 1-toifada qulflangan».",
    "code_gap: shablonda {{1}}, {{2}}… kataklar; bloklar ichida ishlatilmaydiganlari ham bo'lishi mumkin. To'g'ri kod bo'sh qolsa o'zi yig'iladi.",
    "code_gap «Kutiladigan natija»: kod ajratilgan jarayonda (3 soniya, internetsiz, fayl o'qimaydi) ishga tushiriladi; natija mos kelsa savol «tekshirilgan». Mos kelmasa faqat ogohlantirish, savol baribir yuklanadi.",
    "Baholash (o'quvchi uchun): hamma katak to'g'ri bo'lsagina savol to'g'ri hisoblanadi. Qisman ball yo'q; qisman natija faqat sharhda ko'rsatiladi.",
    "Blok matni «=» bilan boshlansa, Excel uni formula deb o'ylaydi: oldiga apostrof qo'ying ('=). Apostrof katakda ko'rinmaydi.",
]

# (belgi / xabar, sababi va chorasi)
COMMON_ERRORS = [
    ("Bo'lim ko'rsatilmagan", "Bo'lim ustuni bo'sh. Ro'yxatdan tanlang (1.1 … 4.3)."),
    ("Modul 2, lekin Bo'lim 1.3 1-modulga tegishli", "Modul va Bo'lim mos emas. Modulni bo'sh qoldiring yoki bo'limni tuzating."),
    ("To'g'ri javob ko'rsatilmagan (masalan B yoki A, C)", "single/multiple'da «To'g'ri javob(lar)» bo'sh."),
    ("To'g'ri javob X deb belgilangan, lekin Variant X bo'sh", "Harf bo'sh variantni ko'rsatyapti."),
    ("single savolda to'g'ri javob aynan bitta bo'lishi kerak", "Bitta to'g'ri javob uchun «single», ikkita va undan ko'pi uchun «multiple» turini tanlang."),
    ("Javoblar soni (N) katakchalar soniga (M) teng emas", "Javob ustunida har bir katakcha uchun bittadan qator bo'lishi kerak (Alt+Enter bilan yangi qator)."),
    ("«X» Bloklar ichida topilmadi", "Javobdagi matn blokka aynan mos emas (probel, harf). Raqam bilan yozing."),
    ("Bitta blok ikki katakchaga berilgan", "match/code_gap'da har blok bitta katakka."),
    ("Kataklar 1 dan ketma-ket bo'lishi kerak", "Shablonda {{1}}, {{2}}, {{3}} — raqamlar tushib qolmasin."),
    ("№ N band: bazada #… savol shu raqamda, lekin matni boshqa", "Raqamni bo'sh qoldiring (keyingisi beriladi) yoki boshqa raqam yozing."),
    ("Takror: bunday savol allaqachon bor", "Xato emas: bazada bor savol qayta yuklanmaydi. O'zgartirmoqchi bo'lsangiz «Mavjudlarini ham yangila» rejimini tanlang."),
    ("Bo'lim «1.1» Excel'da «1,1» bo'lib qoldi", "Faylni boshqa dasturdan olgan bo'lsangiz, Bo'lim ustunini «Matn» formatiga o'tkazing."),
]

UPDATE_NOTE = ("Mavjud savollarni o'zgartirish: avval «Mavjud savollar»ni Excel'ga yuklab oling, tuzating va yuklashda "
               "«Mavjudlarini ham yangila» rejimini tanlang. Yangilashda faqat faylda ustuni bor maydonlar o'zgaradi; "
               "ustun bor-u katak bo'sh bo'lsa, o'sha maydon tozalanadi.")



def limits(max_rows, max_mb):
    return f"Bir fayl — ko'pi bilan {max_rows} qator va {max_mb} MB. Katta ish uchun bir necha faylga bo'ling."

SECTIONS = list(SECTION_NAMES.items())
HEADERS_BY_KEY = dict(COLUMNS)
