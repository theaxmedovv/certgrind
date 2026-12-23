---
title: Kalit so'zlar, chekinish va izohlar
section: 1.2
summary: Python dasturining tuzilishi: ko'rsatmalar, band qilingan so'zlar, bo'sh joy bilan bloklar va izohlar
minutes: 10
---

Python dasturi — interpretator yuqoridan pastga bajaradigan **ko'rsatmalar** (instructions, statements) ketma-ketligi. Bu darslikda dasturning «skeleti» haqida gaplashamiz: qatorlar qanday ajratiladi, qaysi so'zlar band qilingan, bloklar qanday belgilanadi va interpretator nimani e'tiborsiz qoldiradi.

## Ko'rsatmalar va qatorlar

Odatda **bitta qatorda bitta ko'rsatma** yoziladi. Bir qatorga bir nechta ko'rsatmani `;` bilan ajratib yozish mumkin, lekin bu tavsiya etilmaydi. Juda uzun ko'rsatmani qator oxiridagi `\` belgisi bilan keyingi qatorga davom ettirish mumkin:

```python
a = 1; b = 2
print(a + b)
total = 1 + \
        2
print(total)
```

```output
3
3
```

Qavslar ichida (`()`, `[]`, `{}`) `\` siz ham qatorni bo'lish mumkin: Python qavs yopilguncha ko'rsatma davom etayotganini biladi.

## Kalit so'zlar

**Kalit so'zlar** (keywords) Python uchun alohida ma'noga ega. Ular band qilingan, shuning uchun ularni o'zgaruvchi yoki funksiya nomi sifatida ishlatib bo'lmaydi. Python 3 da 35 ta kalit so'z bor:

| Qiymatlar | Mantiqiy | Shartlar va tsikllar | Funksiyalar va xatolar | Boshqalar |
|---|---|---|---|---|
| `True` | `and` | `if` | `def` | `import` |
| `False` | `or` | `elif` | `return` | `from` |
| `None` | `not` | `else` | `yield` | `as` |
| | `in` | `for` | `lambda` | `class` |
| | `is` | `while` | `global` | `with` |
| | | `break` | `nonlocal` | `del` |
| | | `continue` | `try` | `assert` |
| | | `pass` | `except` | `async` |
| | | | `finally` | `await` |
| | | | `raise` | |

Ro'yxatni Python'ning o'zidan ham so'rash mumkin:

```python
import keyword
print(len(keyword.kwlist))
print(keyword.iskeyword("pass"), keyword.iskeyword("print"), keyword.iskeyword("true"))
```

```output
35
True False False
```

E'tibor bering:

- **Katta-kichik harf muhim.** `True` kalit so'z, `true` esa oddiy nom.
- `print`, `input`, `len`, `int`, `str` kalit so'z **emas**. Ular o'rnatilgan (built-in) funksiyalar. Ularning nomini o'zgaruvchiga berish mumkin, lekin shundan keyin asl funksiya «yo'qoladi»:

```python
len = 10
print(len)
```

```output
10
```

Shundan keyin bu dasturda `len("abc")` ishlamaydi. Bunday qilmang: imtihonda faqat buning **mumkinligini** bilish kifoya.

## Chekinish (indentation)

Ko'p tillarda kod bloklari `{ }` qavslar bilan belgilanadi. Python'da blok **chekinish**, ya'ni qator boshidagi bo'sh joylar bilan belgilanadi. Ikki nuqta (`:`) bilan tugaydigan qatordan keyin (`if`, `for`, `while`, `def`, `try` …) blok boshlanadi. Blokning hamma qatorlari bir xil chekinishga ega bo'lishi kerak. PEP 8 tavsiyasi: **4 ta bo'sh joy**.

```python
x = 7
if x > 5:
    print("big")
    if x % 2 == 1:
        print("odd")
print("done")
```

```output
big
odd
done
```

`print("done")` chekinishsiz yozilgan, shuning uchun u `if` blokiga kirmaydi va har doim bajariladi.

Chekinish xato bo'lsa, `IndentationError` chiqadi. Bu sintaksis xatosining bir turi, shuning uchun dastur umuman ishga tushmaydi:

```py
if True:
print("yes")         # IndentationError
```

```py
if True:
    print("one")
      print("two")   # IndentationError
```

## Izohlar

`#` belgisidan qator oxirigacha bo'lgan qism **izoh** (comment). Interpretator uni butunlay e'tiborsiz qoldiradi. Izohlar odamlar uchun yoziladi: kod nima qilayotganini tushuntirish yoki biror qatorni vaqtincha «o'chirib qo'yish» uchun.

```python
# This whole line is a comment
print("Hello")  # a comment after the code
# print("this line does not run")
print("# this is not a comment")
```

```output
Hello
# this is not a comment
```

Oxirgi qatorga e'tibor bering: qo'shtirnoq ichidagi `#` izoh emas, u satrning bir qismi.

Python'da ko'p qatorli izoh uchun alohida belgi yo'q: har bir qator `#` bilan boshlanadi. Ba'zan izoh o'rniga hech narsaga tayinlanmagan uch qo'shtirnoqli satr (`"""..."""`) ishlatiladi. Bu aslida izoh emas, satr, lekin u hech narsaga ta'sir qilmaydi:

```python
"""
A string that is not assigned to anything
is often used as a multi-line comment.
"""
print("after the string")
```

```output
after the string
```

## Qanday yechiladi?

**Kalit so'zlarni tanlash savoli.** Masalan: *«Quyidagilardan qaysi ikkitasi Python kalit so'zi?»* `pass`, `print`, `None`, `true`. Har bir variantni jadval bilan solishtiring:

1. `pass` — jadvalda bor, demak kalit so'z.
2. `print` — funksiya, kalit so'z emas.
3. `None` — jadvalda bor, katta harf bilan.
4. `true` — kichik harf bilan yozilgan, demak oddiy nom.

Javob: `pass` va `None`.

**Izohli kod savoli.** Kodni o'qishdan oldin har bir qatorning `#` dan keyingi qismini xayolan o'chirib chiqing. Faqat `#` qo'shtirnoq ichida bo'lsa, unga tegmang:

```python
x = 1  # x = 2
# x = 3
print(x, "# x")
```

```output
1 # x
```

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `True`, `False`, `None` katta harf bilan yoziladi va kalit so'z hisoblanadi. `true`, `none` esa oddiy nomlar.
    - `print`, `input`, `len` kalit so'z emas, o'rnatilgan funksiyalar.
    - Qo'shtirnoq ichidagi `#` izoh emas.
    - `;` bilan bir qatorga bir nechta ko'rsatma yozish **mumkin**: bu xato emas.
    - Blokdagi chekinish bir xil bo'lmasa, `IndentationError` chiqadi va dastur umuman ishga tushmaydi.

## O'zingizni tekshiring

```quiz
? Quyidagilardan qaysi biri Python kalit so'zi?
- `print`
- `true`
+ `None`
- `input`
> `None` — 35 ta kalit so'zdan biri. `print` va `input` funksiyalar, `true` esa kichik harf bilan yozilgan oddiy nom.

? Bu kod nimani chiqaradi?
| # print("one")
| print("two") # print("three")
| print("#four")
- `one`, `two` va `#four`
+ `two` va `#four`
- `two`, `three` va `#four`
- Faqat `two`
> 1-qator butunlay izoh. 2-qatorda `#` dan keyingi qism izoh. 3-qatordagi `#` esa qo'shtirnoq ichida, demak u satrning bir qismi.

? Interpretator izohni nima qiladi?
+ E'tiborsiz qoldiradi: izoh bajarilmaydi
- Ekranga chiqaradi
- Xato beradi, agar izoh kod bilan bir qatorda bo'lsa
- Uni satr sifatida xotirada saqlaydi
> Izoh faqat odamlar uchun. Interpretator `#` dan keyingi qismni o'qimaydi.

? Bu kod ishga tushirilsa, nima bo'ladi?
| if 3 > 2:
| print("yes")
- `yes` chiqadi
+ `IndentationError`: kod ishga tushmaydi
- Hech narsa chiqmaydi, xato ham bo'lmaydi
- `NameError`
> `if` dan keyingi blok chekinish bilan yozilishi shart. Bu sintaksis xatosi, shuning uchun kod umuman bajarilmaydi.

? Bu kod nimani chiqaradi?
| a = 1; b = 2; print(a, b)
+ `1 2`
- `12`
- `1; 2`
- `SyntaxError` xatosi
> `;` bir qatordagi ko'rsatmalarni ajratadi: bu ruxsat etilgan. `print` qiymatlarni bo'sh joy bilan ajratib chiqaradi.

? Qaysi nomni o'zgaruvchi nomi sifatida ishlatib **bo'lmaydi**?
+ `class`
- `Class`
- `print`
- `_class`
> `class` kalit so'z. `Class` katta harf bilan boshlangani uchun boshqa nom. `print` nomini ishlatish mumkin, lekin bu yaxshi odat emas.
```
