---
title: Arifmetik operatorlar va ustuvorlik
section: 1.4
summary: + - * / // % ** operatorlari, manfiy sonlar bilan butun bo'lish, ustuvorlik, qisqartirilgan operatorlar, satr amallari va turlarni o'zgartirish
minutes: 15
---

Operatorlar bo'limi imtihonning eng «ayyor» qismi. Savollar oddiy ko'rinadi (`print(-7 // 2)`), lekin ichida tuzoq bo'ladi. Bu darslikda arifmetik operatorlar, ularning ustuvorligi va turlarni o'zgartirish haqida gaplashamiz. Taqqoslash, mantiqiy va bitli operatorlar keyingi darslikda.

## Arifmetik operatorlar

| Operator | Amal | Misol | Natija |
|---|---|---|---|
| `+` | qo'shish | `7 + 2` | `9` |
| `-` | ayirish | `7 - 2` | `5` |
| `*` | ko'paytirish | `7 * 2` | `14` |
| `/` | bo'lish | `7 / 2` | `3.5` |
| `//` | butun bo'lish (floor division) | `7 // 2` | `3` |
| `%` | qoldiq (modulo) | `7 % 2` | `1` |
| `**` | darajaga ko'tarish | `7 ** 2` | `49` |

Eng muhim qoidalar:

- `/` **har doim float** qaytaradi, sonlar qoldiqsiz bo'linsa ham: `6 / 3` → `2.0`.
- `//` va `%` ikkala operand int bo'lsa, int qaytaradi. Bittasi float bo'lsa, natija ham float: `7.0 // 2` → `3.0`.
- `**` manfiy yoki kasr daraja bilan ham ishlaydi: `2 ** -1` → `0.5`, `4 ** 0.5` → `2.0`.

```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)
print(6 / 3, 7.0 // 2, 2 ** -1, 4 ** 0.5)
```

```output
3.5 3 1 8
2.0 3.0 0.5 2.0
```

Agar ifodada int va float aralash bo'lsa, natija float bo'ladi:

```python
print(2 + 3.0, 3 * 1.0, 10 - 2.5)
```

```output
5.0 3.0 7.5
```

## Manfiy sonlar bilan // va %

Bu imtihonning sevimli mavzusi. `//` natijani **pastga**, ya'ni minus cheksizlik tomonga yaxlitlaydi, nol tomonga emas. Shuning uchun `-7 // 2` natijasi `-3` emas, `-4`: chunki −3.5 dan pastdagi eng yaqin butun son −4.

`%` esa shunday hisoblanadi: `a % b = a - (a // b) * b`. Natijaning ishorasi doim **bo'luvchi** (`b`) ishorasi bilan bir xil bo'ladi.

```python
print(-7 // 2, 7 // -2, -7 % 3, 7 % -3)
```

```output
-4 -4 2 -2
```

Tekshiramiz: `-7 % 3` = −7 − (−7 // 3) · 3 = −7 − (−3) · 3 = −7 + 9 = **2**.

Nolga bo'lish (`/`, `//`, `%` bilan) `ZeroDivisionError` xatosini beradi.

## Ustuvorlik va bog'lanish

Ifodada bir nechta operator bo'lsa, ular **ustuvorlik** (priority) tartibida bajariladi:

| Ustuvorlik | Operatorlar | Qaysi tomondan |
|---|---|---|
| 1 (eng yuqori) | `**` | o'ngdan chapga |
| 2 | `+x`, `-x` (unar plyus va minus) | — |
| 3 | `*`, `/`, `//`, `%` | chapdan o'ngga |
| 4 (eng past) | `+`, `-` (binar) | chapdan o'ngga |

Qavslar `( )` har doim birinchi bajariladi. Uchta muhim natija:

1. `**` **o'ngdan chapga** bog'lanadi: `2 ** 3 ** 2` = `2 ** 9` = 512, 64 emas.
2. `**` unar minusdan kuchliroq: `-2 ** 2` = `-(2 ** 2)` = −4. Qavs bilan esa `(-2) ** 2` = 4.
3. Bir xil ustuvorlikdagi operatorlar chapdan o'ngga bajariladi: `10 - 4 - 3` = 3, `100 / 10 / 5` = 2.0.

```python
print(2 ** 3 ** 2, -2 ** 2, (-2) ** 2)
print(10 - 4 - 3, 100 / 10 / 5, 2 + 3 * 4 ** 2)
```

```output
512 -4 4
3 2.0 50
```

## Qisqartirilgan operatorlar

`x = x + 1` ni qisqaroq `x += 1` deb yozish mumkin. Xuddi shunday `-=`, `*=`, `/=`, `//=`, `%=`, `**=` ham bor. Muhim tuzoq: o'ng tomon **avval to'liq hisoblanadi**. `x *= 2 + 1` bu `x = x * (2 + 1)` degani, `x = x * 2 + 1` emas.

```python
x = 4
x *= 2 + 1
print(x)
x //= 5
print(x)
x **= 3
print(x)
```

```output
12
2
8
```

## Satrlar bilan + va *

Satrlar uchun `+` ikki satrni **qo'shib yozadi** (concatenation), `*` esa satrni butun songa ko'paytirib **takrorlaydi**. Satrni 0 ga ko'paytirsangiz, bo'sh satr chiqadi:

```python
print("Py" + "thon", "ha" * 3, 3 * "-", "ab" * 0 + "!")
```

```output
Python hahaha --- !
```

Satrni satrga ko'paytirib yoki satrga son qo'shib bo'lmaydi: bu `TypeError`.

```python
print("5" * "5")
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("5" * "5")
          ~~~~^~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

## Turlarni o'zgartirish (type casting)

| Funksiya | Nima qiladi | Misollar |
|---|---|---|
| `int()` | butun songa o'giradi, kasr qismini **tashlab yuboradi** | `int(3.99)` → `3`, `int(-3.99)` → `-3`, `int(" 7 ")` → `7` |
| `float()` | haqiqiy songa o'giradi | `float("2.5")` → `2.5`, `float(2)` → `2.0` |
| `str()` | satrga o'giradi | `str(10)` → `"10"` |
| `bool()` | mantiqiy qiymatga o'giradi | `0`, `0.0`, `""` → `False`, qolgani `True` |

```python
print(int(3.99), int(-3.99), int(" 7 "), float("2.5"), str(10) + "1")
print(bool(0), bool(""), bool("0"), bool(-1), bool(0.0))
```

```output
3 -3 7 2.5 101
False False True True False
```

`int()` nuqtali satrni o'gira olmaydi:

```python
print(int("3.5"))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print(int("3.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```

## Float aniqligi

Kompyuter haqiqiy sonlarni ikkilik tizimda saqlaydi, shuning uchun `0.1` kabi sonlar **taxminiy** saqlanadi. Natijada kutilmagan narsalar chiqadi:

```python
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(1 / 3)
```

```output
0.30000000000000004 False
0.3333333333333333
```

Imtihonda bu haqida savol bo'lsa, javob bitta: **float qiymatlarni `==` bilan solishtirish ishonchsiz**.

## Qanday yechiladi?

Ifodani bosqichma-bosqich hisoblang. Har qadamda **eng yuqori ustuvorlikdagi** operatorni topib, o'sha qismini qiymat bilan almashtiring:

```python
print(2 ** 2 ** 3 // 10 % 7 - 1)
```

```output
3
```

1. `**` eng kuchli va o'ngdan bajariladi: `2 ** 3` = 8, keyin `2 ** 8` = 256.
2. `//` va `%` bir xil darajada, chapdan o'ngga: `256 // 10` = 25, keyin `25 % 7` = 4.
3. Oxirida ayirish: `4 - 1` = **3**.

Natija turini ham kuzating. Ifodada bitta `/` bo'lsa ham, natija float bo'ladi:

```python
x = 1 + 2 * 3 / 2
print(x)
```

```output
4.0
```

`2 * 3` = 6 → `6 / 2` = 3.0 (float!) → `1 + 3.0` = **4.0**.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `/` doim float beradi: `4 / 2` → `2.0`.
    - `-7 // 2` → `-4`, chunki `//` pastga yaxlitlaydi. `int(-3.5)` esa `-3`, chunki `int()` kasr qismini shunchaki tashlab yuboradi.
    - `%` natijasining ishorasi bo'luvchiniki bilan bir xil: `-7 % 3` → `2`.
    - `2 ** 3 ** 2` → `512`, chunki `**` o'ngdan chapga bajariladi.
    - `-2 ** 2` → `-4`, chunki `**` unar minusdan oldin bajariladi.
    - `x *= 2 + 1` bu `x = x * 3` degani.
    - `"5" * 3` → `"555"`, `"5" + 3` esa `TypeError`.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(-11 // 4)
- `-2`
+ `-3`
- `-2.75`
- `3`
> −11 / 4 = −2.75. `//` pastga yaxlitlaydi, shuning uchun −3.

? Bu kod nimani chiqaradi?
| print(-11 % 4)
- `-3`
- `3`
+ `1`
- `-1`
> −11 − (−11 // 4) · 4 = −11 − (−3) · 4 = −11 + 12 = 1. Ishora bo'luvchi (4) bilan bir xil.

? Bu kod nimani chiqaradi?
| print(2 ** 3 ** 2 // 100)
- `0`
+ `5`
- `5.12`
- `6`
> `3 ** 2` = 9, `2 ** 9` = 512, `512 // 100` = 5. Agar `**` chapdan bajarilganda edi, (2 ** 3) ** 2 = 64 va javob 0 bo'lardi.

? Bu kod nimani chiqaradi?
| x = 10
| x -= 2 * 3
| print(x)
- `24`
+ `4`
- `-4`
- `16`
> O'ng tomon avval hisoblanadi: 2 * 3 = 6, keyin x = 10 − 6 = 4.

? Bu kod nimani chiqaradi?
| print(int("12") + float("1.5"))
- `13`
+ `13.5`
- `121.5`
- `TypeError` xatosi
> `int("12")` = 12, `float("1.5")` = 1.5. int + float = float: 13.5.

? Bu kod nimani chiqaradi?
| print(-2 ** 2 + 10 / 5)
- `6.0`
- `-2`
+ `-2.0`
- `2.0`
> `-2 ** 2` = −4 (`**` birinchi), `10 / 5` = 2.0 (float). −4 + 2.0 = −2.0.
```
