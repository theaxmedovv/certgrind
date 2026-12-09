---
title: Xatolar bilan ishlash
part: chekinish
summary: Xato xabarini (traceback) o'qish, eng ko'p uchraydigan xatolar va ularning sabablari, mantiqiy xatolar, xatoni topish usullari va try-except
minutes: 24
---

Dasturlashda xato qilish — mutlaqo normal hol. Tajribali dasturchilar ham har kuni xato qiladi; ularning farqi — xato xabarini tez o'qib, sababini topa olishida. Bu darsda aynan shu ko'nikmani o'rganamiz.

## Xato xabari qanday o'qiladi

Quyidagi dastur xato bilan tugaydi. Ishga tushirib, xabarni ko'ring:

```python
narxlar = [12000, 8000, 15000]
jami = sum(narxlar)
ortacha = jami / len(narxlar)
print("O'rtacha narx: " + ortacha)
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    print("O'rtacha narx: " + ortacha)
          ~~~~~~~~~~~~~~~~~~^~~~~~~~~
TypeError: can only concatenate str (not "float") to str
```

Bu xabar **traceback** deyiladi. Uning qismlari:

1. `Traceback (most recent call last):` — xato haqidagi hisobot boshlandi.
2. `File "<kod>", line 4` — xato qaysi faylda va **nechanchi qatorda** yuz berdi. Bu sahifada fayl nomi `<kod>`, kompyuteringizda esa, masalan, `salom.py` bo'ladi.
3. Xato yuz bergan kod qatori, uning ostida `~` va `^` belgilari esa aynan qaysi joy aybdor ekanini ko'rsatadi.
4. **Oxirgi qator** — eng muhimi: xato turi (`TypeError`) va tushuntirish.

Bu yerda tushuntirish: *«faqat str (float emas) ni str ga qo'shish mumkin»*. Ya'ni matnga o'nli sonni `+` bilan qo'shib bo'lmaydi. Tuzatish: `print(f"O'rtacha narx: {ortacha}")`.

!!! tip "Pastdan yuqoriga o'qing"
    Xato xabarini doim **oxirgi qatordan** boshlab o'qing: avval xato turi va tushuntirish, keyin qator raqami. Tushuntirish tushunarsiz bo'lsa, oxirgi qatorni nusxalab internetdan qidiring — siz duch kelgan xatoga boshqalar ham albatta duch kelgan.

## Eng ko'p uchraydigan xatolar

### SyntaxError — yozilish xatosi

Kod Python qoidalariga mos yozilmagan: qavs yoki qo'shtirnoq yopilmagan, `:` unutilgan. Bunday kod umuman ishga tushmaydi.

```python
print("Salom"
```

```output
  File "<kod>", line 1
    print("Salom"
         ^
SyntaxError: '(' was never closed
```

!!! note "Xato oldingi qatorda bo'lishi mumkin"
    Qavs yopilmasa, Python ba'zan xatoni keyingi qatorda «sezadi». Ko'rsatilgan qatorda xato topilmasa, undan oldingi qatorni tekshiring.

### IndentationError — chekinish xatosi

Bitta blokdagi qatorlar bir xil chekinishda bo'lishi kerak:

```python
if True:
    print("bir")
  print("ikki")
```

```output
  File "<kod>", line 3
    print("ikki")
                 ^
IndentationError: unindent does not match any outer indentation level
```

### NameError — noma'lum nom

Nom xato yozilgan, katta-kichik harf adashgan yoki o'zgaruvchi hali yaratilmagan:

```python
ism = "Aziza"
print("Salom,", Ism)
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print("Salom,", Ism)
                    ^^^
NameError: name 'Ism' is not defined. Did you mean: 'ism'?
```

Matnni qo'shtirnoqsiz yozish ham `NameError` beradi: `print(Salom)` — Python `Salom` ni o'zgaruvchi deb qidiradi.

### TypeError — tur mos emas

Amal yoki funksiya bu turdagi qiymat bilan ishlamaydi:

```python
print(len(2026))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print(len(2026))
          ~~~^^^^^^
TypeError: object of type 'int' has no len()
```

Eng ko'p uchraydigan holat — matn bilan sonni qo'shish (`"13" + 1`) yoki `input()` dan olingan matnni songa aylantirishni unutish.

### ValueError — qiymat yaroqsiz

Tur to'g'ri, lekin qiymat mos emas:

```python
son = int("o'n")
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    son = int("o'n")
ValueError: invalid literal for int() with base 10: "o'n"
```

### IndexError — bunday indeks yo'q

```python
kunlar = ["dushanba", "seshanba", "chorshanba"]
print(kunlar[3])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(kunlar[3])
          ~~~~~~^^^
IndexError: list index out of range
```

### KeyError — bunday kalit yo'q

Lug'atlarda (ular bilan keyingi bo'limda tanishamiz) mavjud bo'lmagan kalitga murojaat qilinganda chiqadi:

```python
narxlar = {"non": 4000, "sut": 12000}
print(narxlar["choy"])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(narxlar["choy"])
          ~~~~~~~^^^^^^^^
KeyError: 'choy'
```

### ZeroDivisionError — nolga bo'lish

```python
print(10 / 0)
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```

### AttributeError — bunday metod yo'q

Metod nomi xato yozilgan yoki bu turda bunday metod umuman yo'q:

```python
gap = "salom"
print(gap.uper())
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(gap.uper())
          ^^^^^^^^
AttributeError: 'str' object has no attribute 'uper'. Did you mean: 'upper'?
```

| Xato | Ma'nosi | Odatiy sababi |
|---|---|---|
| `SyntaxError` | yozilish qoidasi buzilgan | qavs, qo'shtirnoq yoki `:` unutilgan |
| `IndentationError` | chekinish noto'g'ri | bo'sh joylar soni mos emas |
| `NameError` | nom topilmadi | nom xato yozilgan yoki hali yaratilmagan |
| `TypeError` | tur mos emas | matn bilan son qo'shilgan |
| `ValueError` | qiymat yaroqsiz | `int("abc")` |
| `IndexError` | indeks yo'q | ro'yxat chegarasidan chiqilgan |
| `KeyError` | kalit yo'q | lug'atda bunday kalit yo'q |
| `ZeroDivisionError` | nolga bo'lish | bo'luvchi 0 ga teng |
| `AttributeError` | metod yo'q | metod nomi xato yozilgan |

## Mantiqiy xatolar

Eng ayyor xatolar — Python sezmaydiganlari. Dastur xatosiz ishlaydi, lekin natija **noto'g'ri**:

```python
a = 4
b = 6
ortacha = a + b / 2
print(ortacha)
```

```output
7.0
```

4 va 6 ning o'rtachasi 5 bo'lishi kerak edi. Sabab — amallar tartibi: avval `b / 2` hisoblandi. To'g'risi: `(a + b) / 2`. Bunday xatolarni topishning yagona yo'li — natijani **oldindan bilgan** holda dasturni tekshirib ko'rish.

## Xatoni qanday topish mumkin

1. **Xabarni o'qing** — oxirgi qatordan boshlab.
2. **Ko'rsatilgan qatorga** va undan oldingi qatorga qarang.
3. **Yordamchi `print()` qo'shing** — o'zgaruvchilar qiymati va turini ko'ring.
4. **Kichik qismlarga bo'lib sinang** — muammo qaysi qismda ekanini aniqlang.
5. **Kodni ovoz chiqarib tushuntiring** — har bir qator nima qilishini aytib chiqing. Ko'pincha xato aynan shunda «ko'rinib qoladi».

Yordamchi `print()` bilan tekshirishga misol:

```python
ballar = ["85", "92", "78"]
jami = 0
for ball in ballar:
    print("tekshiruv:", type(ball), ball)
    jami += int(ball)
print("Jami:", jami)
```

```output
tekshiruv: <class 'str'> 85
tekshiruv: <class 'str'> 92
tekshiruv: <class 'str'> 78
Jami: 255
```

Endi ro'yxatdagi qiymatlar matn ekanini aniq ko'rib turibmiz — shuning uchun `int()` kerak bo'ldi. Muammo hal bo'lgach, yordamchi `print()` ni o'chirib qo'ying.

## try-except — xatoni ushlash

Ba'zi xatolarni oldindan to'liq bartaraf etib bo'lmaydi: masalan, foydalanuvchi son o'rniga so'z yozishi mumkin. Bunday hollarda dastur «qulab tushmasligi» uchun `try-except` ishlatiladi:

```python
try:
    yosh = int(input("Yoshingiz: "))
    print("Kelasi yili", yosh + 1, "yoshda bo'lasiz")
except ValueError:
    print("Iltimos, yoshingizni raqam bilan yozing!")
```

```stdin
o'n uch
```

```output
Yoshingiz: o'n uch
Iltimos, yoshingizni raqam bilan yozing!
```

Qanday ishlaydi:

- `try` ichidagi kod odatdagidek bajariladi;
- unda `ValueError` yuz bersa, Python darhol `except ValueError:` qismiga o'tadi;
- xato bo'lmasa, `except` qismi tashlab o'tiladi.

`stdin` maydoniga `13` deb yozib, qayta ishga tushirib ko'ring.

Har xil xatolar uchun alohida `except` yozish mumkin. `else` qismi esa xato **bo'lmaganda** bajariladi:

```python
sonlar = ["10", "0", "abc", "5"]
for matn in sonlar:
    try:
        natija = 100 / int(matn)
    except ValueError:
        print(f"'{matn}' — son emas")
    except ZeroDivisionError:
        print(f"'{matn}' — nolga bo'lib bo'lmaydi")
    else:
        print(f"100 / {matn} = {natija}")
```

```output
100 / 10 = 10.0
'0' — nolga bo'lib bo'lmaydi
'abc' — son emas
100 / 5 = 20.0
```

Yana bir qism — `finally`: u xato bo'lsa ham, bo'lmasa ham **har doim** bajariladi. Masalan, ochilgan faylni yopish uchun ishlatiladi.

!!! warning "Barcha xatolarni ko'r-ko'rona ushlamang"
    `except:` (xato turisiz) yoki `except Exception:` deb yozib, hamma xatoni «yutib yuborish» yomon odat: dasturdagi haqiqiy xatolar ham yashirinib qoladi. Faqat kutilayotgan xato turini ushlang.

## raise — o'zimiz xato chiqarish

Ba'zan noto'g'ri ma'lumot kelganda dasturni ataylab to'xtatish kerak bo'ladi. Buning uchun `raise` ishlatiladi:

```python
yosh = -5
if yosh < 0:
    raise ValueError("Yosh manfiy bo'lishi mumkin emas")
```

```output
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    raise ValueError("Yosh manfiy bo'lishi mumkin emas")
ValueError: Yosh manfiy bo'lishi mumkin emas
```

## O'zingizni tekshiring

```quiz
? `int("abc")` qanday xato beradi?
- `TypeError`
+ `ValueError`
- `NameError`
- `SyntaxError`
> Tur (matn) to'g'ri, lekin qiymatni songa aylantirib bo'lmaydi.

? `[1, 2][5]` qanday xato beradi?
- `KeyError`
- `ValueError`
+ `IndexError`
- Xato chiqmaydi

? `"5" + 5` qanday xato beradi?
+ `TypeError`
- `ValueError`
- `SyntaxError`
- Xato chiqmaydi, natija `10`

? Xato xabarini (traceback) o'qishni qayerdan boshlash kerak?
- Birinchi qatordan
+ Oxirgi qatordan — xato turi va tushuntirishdan
- O'rtasidan
- Faqat qator raqamidan

? Bu kod nimani chiqaradi?
| try:
|     print(1 / 0)
| except ZeroDivisionError:
|     print("xato")
| print("davom")
- Faqat `ZeroDivisionError` xabari
- `xato`
+ `xato`, keyin `davom`
- `davom`
> Xato ushlandi, `except` qismi bajarildi va dastur davom etdi.

? Mantiqiy xato nima?
- Python qoidalari buzilgan kod
- Dastur ishga tushmaydigan xato
+ Dastur ishlaydi, lekin natija noto'g'ri
- `try` ichidagi xato
```

## Mashqlar

### 1. Xatolarni tuzating

Bu dasturda bir nechta xato bor. Uni ishga tushiring, xabarni o'qing, tuzating — va yana ishga tushiring, toki dastur to'g'ri ishlamaguncha. Dastur `Aziz, siz hali yoshsiz. Voyaga yetishingizga 3 yil qoldi.` deb yozishi kerak.

```python
ism = input("Ismingiz: ")
yosh = input("Yoshingiz: ")
if yosh >= 18
    print(ism + ", siz voyaga yetgansiz.")
else:
    print(ism + ", siz hali yoshsiz. Voyaga yetishingizga", 18 - yosh, "yil qoldi.")
```

```stdin
Aziz
15
```

```output
  File "<kod>", line 3
    if yosh >= 18
                 ^
SyntaxError: expected ':'
```

```solution
ism = input("Ismingiz: ")
yosh = int(input("Yoshingiz: "))
if yosh >= 18:
    print(ism + ", siz voyaga yetgansiz.")
else:
    print(ism + ", siz hali yoshsiz. Voyaga yetishingizga", 18 - yosh, "yil qoldi.")
```

```stdin
Aziz
15
```

### 2. Xavfsiz kvadrat

Foydalanuvchidan son so'rang va uning kvadratini chiqaring. Son o'rniga boshqa narsa kiritilsa, dastur qulamasin — `Bu son emas` desin.

```solution
try:
    son = float(input("Son: "))
    print("Kvadrati:", son ** 2)
except ValueError:
    print("Bu son emas")
```

```stdin
yetti
```

### 3. Xavfsiz bo'lish

Ikki son kiritiladi, birinchisi ikkinchisiga bo'linadi. `ValueError` va `ZeroDivisionError` uchun alohida, tushunarli xabar chiqaring.

```solution
try:
    a = float(input("Bo'linuvchi: "))
    b = float(input("Bo'luvchi: "))
    print("Natija:", a / b)
except ValueError:
    print("Iltimos, faqat son kiriting")
except ZeroDivisionError:
    print("Nolga bo'lib bo'lmaydi")
```

```stdin
12
0
```

### 4. Mantiqiy xatoni toping

Bu dastur baholarning o'rtachasini hisoblashi kerak (to'g'ri javob — `4.25`), lekin boshqa natija chiqaryapti. Xatoni toping va tuzating. Yordamchi `print()` qo'shib ko'ring.

```python
baholar = [5, 4, 3, 5]
jami = 0
for baho in baholar:
    jami = baho
print("O'rtacha:", jami / len(baholar))
```

```output
O'rtacha: 1.25
```

```solution
baholar = [5, 4, 3, 5]
jami = 0
for baho in baholar:
    jami += baho
print("O'rtacha:", jami / len(baholar))
```
