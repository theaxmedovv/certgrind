"""Excel shablonidagi NAMUNA qatorlari: har bir tur uchun bittadan (+ kodli test), jadval ustunlarida (JSON'siz).

Namunalar bazadagi haqiqiy savollardan olingan (docs/pcep/samples.json), faqat ustunlar ko'rinishiga keltirilgan.
`Belgi = NAMUNA` qatorlari import paytida o'tkazib yuboriladi (faqat --include-samples bilan o'qiladi).
Testlar (pcep/test_stage5.py) har bir namuna to'g'ri o'qilishi va to'g'ri baholanishini tekshiradi.
"""
_BASE = {"mark": "NAMUNA", "bank": "module", "module": 1}

SAMPLES = [
    {**_BASE, "section": "1.1", "type": "single",
     "text": "A binary code consists of:",
     "option_a": "a sequence of bits which encodes machine instructions.", "option_b": "a list of keywords.",
     "option_c": "a set of a certain alphabet symbols.", "option_d": "a sequence of ASCII characters.", "correct": "A",
     "uz_javob": "Mashina ko'rsatmalarini kodlovchi bitlar ketma-ketligi.",
     "uz_nega": "Binary kod (binary code) — protsessor bajaradigan bitlar ketma-ketligi.",
     "uz_xato": "Kalit so'zlar, belgilar to'plami yoki ASCII — binary kodning ta'rifi emas.",
     "uz_eslab": "Binary code = 0 va 1 lar."},
    {**_BASE, "section": "2.1", "type": "single",
     "text": "What is the expected output of the following code?",
     "code": "planets = 1 + 2 * 3 // 4\nif planets < 0:\n    print(\"#\")\nelif planets > 2:\n    print(\"##\")\nelse:\n    print(\"###\")",
     "option_a": "##", "option_b": "The code produces no output.", "option_c": "###", "option_d": "#", "correct": "C",
     "uz_javob": "###",
     "uz_nega": "1 + 2*3//4 = 1 + 6//4 = 1 + 1 = 2. 2 < 0 yo'q, 2 > 2 yo'q → else → ###.",
     "uz_xato": "# va ## shartlari bajarilmaydi.", "uz_eslab": "Ustuvorlikka e'tibor bering."},
    {**_BASE, "section": "1.4", "type": "multiple",
     "text": "Which of the following expressions evaluate to a zero result? (Select two answers.)",
     "option_a": "1 // 3 * 3 ** 0", "option_b": "1 ** 2 - 4 // 3", "option_c": "4 - 3 // 2 + 1", "option_d": "4 / 2 + 2 ** 1",
     "correct": "A, B",
     "uz_javob": "1 // 3 * 3 ** 0 va 1 ** 2 - 4 // 3.",
     "uz_nega": "1//3 = 0 → 0*1 = 0. 1**2 = 1, 4//3 = 1 → 1-1 = 0.",
     "uz_xato": "4 - 3 // 2 + 1 = 4; 4 / 2 + 2 ** 1 = 4.0.", "uz_eslab": "// — butun bo'lish."},
    {**_BASE, "section": "1.3", "type": "match",
     "text": "Drag and drop the literals to match their data type names.",
     "blocks": "Integer\nString\nBoolean\nFloat", "targets": "\"\\\"\"\nFalse\n-1_999\n-1.999", "answer": "2\n3\n1\n4",
     "uz_javob": "\"\\\"\" → String; False → Boolean; -1_999 → Integer; -1.999 → Float.",
     "uz_nega": "\"\\\"\" — bitta qo'shtirnoq belgisidan iborat string. -1_999 — butun son (pastki chiziq chalg'itmasin). -1.999 — float.",
     "uz_xato": "-1_999 ni Float deb qo'ymang — nuqta yo'q. False string emas.", "uz_eslab": "Qo'shtirnoq = string; nuqta = float."},
    {**_BASE, "section": "1.4", "type": "order",
     "text": "Arrange the arithmetic operations in the order which reflects their priorities, where the top-most position has the highest priority and the bottom-most position has the lowest priority.",
     "blocks": "EXPONENTIATION\nDIVISION\nADDITION", "top_label": "Eng yuqori ustuvorlik", "bottom_label": "Eng past ustuvorlik",
     "uz_javob": "Daraja, bo'lish, qo'shish.", "uz_nega": "Ustuvorlik: ** → * / // % → + -.",
     "uz_xato": "Qo'shish eng quyida turishi kerak.", "uz_eslab": "** > * / > + -"},
    {**_BASE, "section": "1.3", "type": "categorize",
     "text": "Decide which variable names are legal in Python. Drag and drop them in the right containers labelled \"Legal names\" and \"Illegal names\".",
     "blocks": "i_am_a_variable\nfor\n2nd_class\n_fun\nFor\nsamplevariable\n@home", "targets": "Legal names ✓\nIllegal names ✗",
     "answer": "1\n2\n2\n1\n1\n1\n2", "prefilled": "6=1\n7=2",
     "uz_javob": "To'g'ri nomlar: i_am_a_variable, _fun, For. Noto'g'ri: for, 2nd_class.",
     "uz_nega": "Nom harf yoki pastki chiziq bilan boshlanadi; ichida harf, raqam va _ bo'lishi mumkin. Katta-kichik harf farqlanadi: For — oddiy nom, for — kalit so'z.",
     "uz_xato": "for — band so'z. 2nd_class raqam bilan boshlangan. @ belgisi ruxsat etilmagan.",
     "uz_eslab": "Nom raqam bilan boshlanmaydi, kalit so'z bo'lmaydi, @ kabi belgilar mumkin emas."},
    {**_BASE, "section": "1.5", "type": "code_gap",
     "text": "Insert the code boxes in the correct positions in order to build a line of code which prints the word Salom. (Note: some code boxes will not be used.)",
     "blocks": "print(\n\"Salom\"\n)\ninput(\nlen(", "template": "{{1}}{{2}}{{3}}", "answer": "1\n2\n3",
     "expected": "Salom",
     "uz_javob": "print(\"Salom\")",
     "uz_nega": "print( ekranga chiqaradi, matn qo'shtirnoqda, qavs yopiladi.",
     "uz_xato": "input( ma'lumot so'raydi, len( uzunlikni hisoblaydi.", "uz_eslab": "Kutiladigan natija yozilgan bo'lsa, kod o'zi sinab ko'riladi va savol «tekshirilgan» bo'ladi."},
]

for _s in SAMPLES:        # modul bo'limga mos bo'lishi shart (aks holda import xato beradi)
    _s["module"] = int(_s["section"].split(".")[0])
