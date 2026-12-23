---
title: Literallar, sanoq tizimlari va o'zgaruvchilar
section: 1.3
summary: int, float, str, bool va None literallari, ikkilik/sakkizlik/o'n oltilik sonlar, o'zgaruvchi nomlash qoidalari
minutes: 15
---

**Literal** — kodning o'zida to'g'ridan-to'g'ri yozilgan qiymat: `42`, `3.14`, `"salom"`, `True`, `None`. Imtihonda literalning turini aniqlash, boshqa sanoq tizimidagi sonni o'nlikka o'girish va to'g'ri o'zgaruvchi nomini tanlash bo'yicha savollar ko'p uchraydi.

## Literal turlari

Har bir qiymatning **turi** bor. Uni `type()` funksiyasi ko'rsatadi:

```python
print(type(42), type(3.14), type("42"), type(True), type(None))
```

```output
<class 'int'> <class 'float'> <class 'str'> <class 'bool'> <class 'NoneType'>
```

| Tur | Nomi | Misollar |
|---|---|---|
| `int` | butun son | `7`, `-3`, `0`, `1_000_000`, `0x1F` |
| `float` | haqiqiy (o'nli kasr) son | `3.14`, `.5`, `5.`, `2e3`, `1E-3` |
| `str` | satr (matn) | `"salom"`, `'42'`, `""` |
| `bool` | mantiqiy qiymat | `True`, `False` |
| `NoneType` | «qiymat yo'q» | `None` |

E'tibor bering: `"42"` qo'shtirnoq ichida, shuning uchun bu son emas, **satr**.

## Butun sonlar va sanoq tizimlari

Python'da butun sonning o'lchami cheklanmagan. Uzun sonni o'qish oson bo'lishi uchun raqamlar orasiga `_` qo'yish mumkin: `1_000_000`.

Butun sonni boshqa sanoq tizimlarida ham yozish mumkin. Buning uchun maxsus prefikslar bor:

| Prefiks | Tizim | Raqamlar | Misol | O'nlikda |
|---|---|---|---|---|
| `0b` yoki `0B` | ikkilik (binary) | 0–1 | `0b101` | 5 |
| `0o` yoki `0O` | sakkizlik (octal) | 0–7 | `0o17` | 15 |
| `0x` yoki `0X` | o'n oltilik (hexadecimal) | 0–9, A–F | `0x1F` | 31 |

`print()` har doim **o'nlik** ko'rinishda chiqaradi. Teskari o'girish uchun `bin()`, `oct()` va `hex()` funksiyalari bor. Ular satr qaytaradi:

```python
print(0b101, 0o17, 0x1F, 1_000_000)
print(bin(10), oct(8), hex(255))
```

```output
5 15 31 1000000
0b1010 0o10 0xff
```

## Haqiqiy sonlar (float)

Nuqtasi bor son `float` hisoblanadi. Nuqtaning bir tomoni bo'sh bo'lishi mumkin: `.5` bu 0.5, `5.` esa 5.0. Juda katta yoki juda kichik sonlar **ilmiy ko'rinishda** (scientific notation) yoziladi: `3e2` = 3 × 10² = 300.0. Bunday yozuv **har doim float** beradi, natija butun bo'lsa ham:

```python
print(.5, 5., 3e2, 1E-3, 0.0000001)
```

```output
0.5 5.0 300.0 0.001 1e-07
```

Oxirgi qiymatga qarang: Python juda kichik sonni o'zi ilmiy ko'rinishda chiqardi.

## Satrlar, mantiqiy qiymatlar va None

**Satr** bir (`'...'`) yoki qo'sh (`"..."`) qo'shtirnoq ichida yoziladi. Satr ichida apostrof kerak bo'lsa, qo'sh qo'shtirnoq ishlating, va aksincha. Satrlarni `+` bilan qo'shish sonlarni qo'shishdan farq qiladi:

```python
print("It's", 'He said "Hi"')
print("42" + "8", 42 + 8)
```

```output
It's He said "Hi"
428 50
```

**Mantiqiy qiymatlar** — faqat ikkita: `True` va `False`. Aslida `bool` turi `int` ning «bolasi»: `True` 1 ga, `False` 0 ga teng. Shuning uchun ular bilan hisoblash mumkin:

```python
print(True + True, True * 10, False == 0)
print(type(True + 1))
```

```output
2 10 True
<class 'int'>
```

**None** «qiymat yo'q» degan ma'noni bildiradi. Bu o'z turiga ega yagona qiymat:

```python
x = None
print(x, type(x))
```

```output
None <class 'NoneType'>
```

## O'zgaruvchilar

O'zgaruvchi `=` bilan yaratiladi: o'ng tomondagi qiymat chap tomondagi nomga bog'lanadi. Python'da o'zgaruvchini oldindan e'lon qilish yoki turini yozish shart emas. Bitta o'zgaruvchi avval son, keyin satr saqlashi mumkin:

```python
value = 5
print(type(value))
value = "five"
print(type(value))
```

```output
<class 'int'>
<class 'str'>
```

Bir qatorda bir nechta o'zgaruvchiga qiymat berish va ularni almashtirish mumkin:

```python
a, b = 1, 2
a, b = b, a
print(a, b)
x = y = 10
y = y + 5
print(x, y)
```

```output
2 1
10 15
```

**Nomlash qoidalari:**

1. Nom harflar, raqamlar va `_` dan iborat bo'lishi mumkin.
2. Nom **raqam bilan boshlanmaydi**: `2name` noto'g'ri, `name2` to'g'ri.
3. Nomda bo'sh joy, `-`, `$`, `@` kabi belgilar bo'lmaydi: `my-var` va `my var` noto'g'ri.
4. Nom kalit so'z bo'lmaydi: `for`, `if`, `None` noto'g'ri.
5. Katta-kichik harf farq qiladi: `Age` va `age` — ikki xil o'zgaruvchi.

```python
Age = 15
age = 16
print(Age, age)
```

```output
15 16
```

**PEP 8 tavsiyalari** (majburiy emas, lekin shunday yozish odat): o'zgaruvchi va funksiya nomlari kichik harflarda, so'zlar `_` bilan ajratiladi (`max_speed`), o'zgarmaslar katta harflarda (`MAX_SIZE`).

## Qanday yechiladi?

**Boshqa sanoq tizimidan o'nlikka.** Har bir raqamni o'z o'rnining «og'irligi»ga ko'paytirib, natijalarni qo'shing. O'ngdan chapga og'irliklar quyidagicha: ikkilikda 1, 2, 4, 8, 16…; sakkizlikda 1, 8, 64…; o'n oltilikda 1, 16, 256…

- `0b1011` = 8 + 0 + 2 + 1 = **11**
- `0o25` = 2·8 + 5 = **21**
- `0x2A` = 2·16 + 10 (A = 10) = **42**

```python
print(0b1011, 0o25, 0x2A)
```

```output
11 21 42
```

**Literal turini aniqlash.** Avval qo'shtirnoqqa qarang: qo'shtirnoq bo'lsa, bu satr. Keyin nuqta yoki `e` bormi, tekshiring: bo'lsa, float. `True`, `False` bool, `None` esa NoneType. Qolgani int.

**To'g'ri nomni tanlash.** Har bir variantni beshta qoida bo'yicha tekshirib chiqing. Shubhali holatlar: `_1` to'g'ri (pastki chiziq bilan boshlanishi mumkin), `For` to'g'ri (`for` kalit so'z, lekin `For` emas), `print` texnik jihatdan to'g'ri (u kalit so'z emas).

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `1e3` butun son emas: bu `1000.0`, ya'ni float.
    - `0o8` xato: sakkizlik tizimda faqat 0–7 raqamlari bor.
    - `print(0x10)` `0x10` emas, `16` chiqaradi.
    - O'nlik sonni nol bilan boshlash mumkin emas: `007` sintaksis xatosi.
    - `1_000` to'g'ri son, lekin `_1000` son emas, o'zgaruvchi nomi.
    - `True + True` xato emas, `2` beradi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| print(0o12 + 0b11)
- `15`
+ `13`
- `0o15`
- `23`
> `0o12` = 1·8 + 2 = 10, `0b11` = 2 + 1 = 3. Natija o'nlik ko'rinishda: 13.

? Bu kod nimani chiqaradi?
| print(2e3)
- `2000`
+ `2000.0`
- `2e3`
- `8`
> Ilmiy ko'rinishdagi literal har doim float: 2 × 10³ = 2000.0.

? Qaysi juftlikda **ikkala** nom ham to'g'ri o'zgaruvchi nomi?
+ `_count` va `Total2`
- `2nd` va `total`
- `my-name` va `name`
- `for` va `For`
> `2nd` raqam bilan boshlangan, `my-name` da chiziqcha bor, `for` esa kalit so'z.

? Bu kod nimani chiqaradi?
| print(type("3.14"))
- `<class 'float'>`
+ `<class 'str'>`
- `<class 'int'>`
- `3.14`
> Qiymat qo'shtirnoq ichida, demak bu satr.

? Bu kod nimani chiqaradi?
| x = 5
| y = x
| x = "five"
| print(y)
+ `5`
- `five`
- `None`
- `NameError` xatosi
> `y = x` paytida `y` ga 5 bog'landi. `x` keyin boshqa qiymatga bog'landi, lekin bu `y` ga ta'sir qilmaydi.

? Bu kod nimani chiqaradi?
| print(True + 2)
+ `3`
- `True2`
- `TypeError` xatosi
- `2`
> `True` 1 ga teng, shuning uchun 1 + 2 = 3.
```
