---
title: print() va arifmetik amallar
part: ilk-qadamlar
summary: print() imkoniyatlari (sep, end, maxsus belgilar), Python sintaksisi qoidalari va hisob-kitob amallari
minutes: 18
---

O'tgan darsda `print()` bilan tanishdik. Bu darsda uning qo'shimcha imkoniyatlarini, Python kodini yozish qoidalarini va Python'ni kalkulyator sifatida ishlatishni o'rganamiz.

## Bir nechta qiymat

`print()` ga vergul bilan istalgancha qiymat berish mumkin: matn, son, hisob-kitob. Ular bitta qatorga, orasiga bo'sh joy qo'yilib chiqadi.

```python
print("Bugun", 9, "dekabr")
print("Bir haftada", 7 * 24, "soat bor")
```

```output
Bugun 9 dekabr
Bir haftada 168 soat bor
```

## sep va end parametrlari

`print()` ning ikkita foydali sozlamasi bor:

- `sep` (*separator* — ajratuvchi) — qiymatlar orasiga nima qo'yilishi. Odatda bo'sh joy (`" "`).
- `end` — chiqarilgan matn oxiriga nima qo'shilishi. Odatda yangi qator belgisi, shuning uchun har bir `print()` yangi qatordan boshlanadi.

```python
print(9, 12, 2026, sep=".")
print("olma", "nok", "uzum", sep=" | ")
print("A", "B", "C", sep="")
```

```output
9.12.2026
olma | nok | uzum
ABC
```

`end` yordamida bir nechta `print()` natijasini bitta qatorga yozish mumkin:

```python
print("Yuklanmoqda", end="")
print("...", end=" ")
print("tayyor!")
```

```output
Yuklanmoqda... tayyor!
```

## Maxsus belgilar

Matn ichida teskari chiziq `\` bilan boshlanadigan **maxsus belgilar** (escape-belgilar) ishlatiladi:

| Yozilishi | Ma'nosi |
|---|---|
| `\n` | yangi qator |
| `\t` | tabulyatsiya (katta bo'sh joy) |
| `\"` | qo'shaloq qo'shtirnoq |
| `\'` | yakka qo'shtirnoq |
| `\\` | teskari chiziqning o'zi |

```python
print("Birinchi qator\nIkkinchi qator")
print("Ustoz: \"Ajoyib!\"")
print('Men o\'quvchiman')
print("Papka: C:\\Darslar")
```

```output
Birinchi qator
Ikkinchi qator
Ustoz: "Ajoyib!"
Men o'quvchiman
Papka: C:\Darslar
```

Uzun, ko'p qatorli matn uchun uchta qo'shtirnoq (`"""`) qulay — matn qanday yozilgan bo'lsa, shunday chiqadi:

```python
print("""Kun tartibi:
  08:00 - darslar
  14:00 - to'garak""")
```

```output
Kun tartibi:
  08:00 - darslar
  14:00 - to'garak
```

## Arifmetik amallar

Python ajoyib kalkulyator. Asosiy amallar:

| Amal | Belgi | Misol | Natija |
|---|---|---|---|
| Qo'shish | `+` | `7 + 2` | `9` |
| Ayirish | `-` | `7 - 2` | `5` |
| Ko'paytirish | `*` | `7 * 2` | `14` |
| Bo'lish | `/` | `7 / 2` | `3.5` |
| Butun bo'lish | `//` | `7 // 2` | `3` |
| Qoldiq | `%` | `7 % 2` | `1` |
| Darajaga ko'tarish | `**` | `7 ** 2` | `49` |

```python
print(15 + 4)
print(15 - 4)
print(15 * 4)
print(15 / 4)
print(15 // 4)
print(15 % 4)
print(2 ** 10)
```

```output
19
11
60
3.75
3
3
1024
```

!!! note "Oddiy bo'lish doim o'nli son beradi"
    `/` natijasi har doim o'nli son (kasr): `10 / 2` natijasi `5` emas, `5.0`. Butun natija kerak bo'lsa, `//` dan foydalaning.

## // va % amallari

Bu ikki amal birinchi qarashda g'alati ko'rinadi, lekin juda foydali:

- `a // b` — `a` ning ichida `b` **necha marta to'liq** sig'adi;
- `a % b` — bo'lgandan keyin **qancha qoldiq** qoladi.

Masalan, 135 daqiqa necha soat va necha daqiqa?

```python
print(135 // 60, "soat")
print(135 % 60, "daqiqa")
```

```output
2 soat
15 daqiqa
```

`%` yordamida sonning juft yoki toqligini bilish mumkin: juft sonni 2 ga bo'lganda qoldiq `0`, toq sonda `1` bo'ladi. `% 10` esa sonning oxirgi raqamini beradi:

```python
print(14 % 2)
print(15 % 2)
print(2026 % 10)
```

```output
0
1
6
```

## Amallar tartibi

Python matematikadagi kabi tartibga amal qiladi:

1. qavs ichidagi amallar `( )`;
2. darajaga ko'tarish `**`;
3. ko'paytirish va bo'lish: `*`, `/`, `//`, `%`;
4. qo'shish va ayirish: `+`, `-`.

Bir xil darajadagi amallar chapdan o'ngga bajariladi.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(20 - 5 - 3)
print(2 * 3 ** 2)
```

```output
14
20
12
18
```

!!! tip "Shubha bo'lsa — qavs qo'ying"
    Qavslar kodni o'qishni osonlashtiradi. `(a + b) / 2` deb yozish `a + b / 2` deb yozib, keyin xatoni qidirishdan ancha yaxshi.

## Katta sonlar

Katta sonlarni o'qish oson bo'lishi uchun raqamlar orasiga pastki chiziq `_` qo'yish mumkin — Python uni e'tiborsiz qoldiradi. Python'da butun sonlar uchun chegara yo'q:

```python
print(1_000_000 + 1)
print(2 ** 100)
```

```output
1000001
1267650600228229401496703205376
```

## Sintaksis qoidalari

**Sintaksis** — tilning yozilish qoidalari. Python ularga qat'iy rioya qiladi:

- har bir ochilgan qavs va qo'shtirnoq yopilishi kerak;
- katta-kichik harflar farqlanadi (`print` ≠ `Print`);
- qator boshidagi bo'sh joylar (**chekinish**) Python'da ma'noga ega — keraksiz joyda qo'yib bo'lmaydi.

```python
print("Salom")
  print("Dunyo")
```

```output
  File "<kod>", line 2
    print("Dunyo")
IndentationError: unexpected indent
```

`IndentationError: unexpected indent` — «kutilmagan chekinish». 2-qator boshidagi ikkita bo'sh joyni o'chirsangiz, kod ishlaydi. Chekinish qachon kerakligini tsikllar va shartlar darsida ko'ramiz.

## O'zingizni tekshiring

```quiz
? `17 // 5` natijasi nechaga teng?
- `3.4`
+ `3`
- `2`
- `4`

? `17 % 5` natijasi nechaga teng?
- `3`
- `3.4`
+ `2`
- `0`
> 17 ni 5 ga bo'lsak, 3 marta sig'adi (15) va 2 qoladi.

? `10 / 2` natijasi qanday chiqadi?
- `5`
+ `5.0`
- `5,0`
- `2`
> `/` amali har doim o'nli son qaytaradi.

? Bu kod nimani chiqaradi?
| print(1, 2, 3, sep="")
- `1 2 3`
+ `123`
- `1,2,3`
- `6`

? Bu kod nimani chiqaradi?
| print("A", end="-")
| print("B")
- `A` va keyingi qatorda `B`
- `A B`
+ `A-B`
- `-AB`
> Birinchi `print()` qator oxiriga yangi qator o'rniga `-` qo'ydi.

? `2 + 2 * 2` natijasi?
- `8`
+ `6`
- `4`
- `16`
> Avval ko'paytirish bajariladi: 2 * 2 = 4, keyin 2 + 4 = 6.
```

## Mashqlar

### 1. To'g'ri to'rtburchak

Bo'yi 12 sm, eni 7 sm bo'lgan to'g'ri to'rtburchakning yuzi va perimetrini hisoblab chiqaring. Javoblar shunday ko'rinsin:

```output
Yuza: 84 sm2
Perimetr: 38 sm
```

```python
# yuza = bo'yi * eni, perimetr = 2 * (bo'yi + eni)
print("Yuza:")
print("Perimetr:")
```

```solution
print("Yuza:", 12 * 7, "sm2")
print("Perimetr:", 2 * (12 + 7), "sm")
```

### 2. Daqiqalar

Kino 200 daqiqa davom etadi. `//` va `%` yordamida bu necha soat va necha daqiqa ekanini **bitta** `print()` bilan chiqaring: `3 soat 20 daqiqa`.

```solution
print(200 // 60, "soat", 200 % 60, "daqiqa")
```

### 3. Sana

`sep` parametridan foydalanib, uchta son — `25`, `12`, `2026` — dan `25/12/2026` ni chiqaring.

```solution
print(25, 12, 2026, sep="/")
```

### 4. Bitta print — uch qator

Faqat **bitta** `print()` va `\n` yordamida quyidagini chiqaring:

```output
Python
o'rganish
qiziqarli!
```

```solution
print("Python\no'rganish\nqiziqarli!")
```

### 5. Do'kon

Daftar 4 500 so'm, ruchka 2 000 so'm turadi. 3 ta daftar va 2 ta ruchka uchun qancha to'lanadi? 50 000 so'mdan qancha qaytim qoladi? Ikkala javobni hisoblab chiqaring.

```solution
print("Jami:", 3 * 4500 + 2 * 2000, "so'm")
print("Qaytim:", 50_000 - (3 * 4500 + 2 * 2000), "so'm")
```
