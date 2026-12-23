---
title: Satrlar (str)
section: 3.4
summary: Qo'shtirnoqlar va maxsus belgilar, ko'p qatorli satrlar, indekslash va kesish, o'zgarmaslik va eng kerakli satr metodlari
minutes: 15
---

Satr (string) — belgilar ketma-ketligi. Indekslash va kesish ro'yxatdagidek ishlaydi, lekin satr tuple kabi **o'zgarmas**. Imtihonda satr savollari ko'pincha metodlar zanjiri va maxsus belgilarni sanash bilan bog'liq.

## Qo'shtirnoqlar va maxsus belgilar

Satr bir (`'...'`) yoki qo'sh (`"..."`) qo'shtirnoq ichida yoziladi: ikkalasi bir xil. Satr ichida xuddi shu qo'shtirnoq kerak bo'lsa, oldiga `\` qo'yiladi. `\` bilan boshlanadigan juftlik (escape) **bitta belgi** hisoblanadi:

| Yozuv | Ma'nosi |
|---|---|
| `\n` | yangi qator |
| `\t` | tabulyatsiya |
| `\\` | bitta teskari chiziq `\` |
| `\'`, `\"` | qo'shtirnoq |

```python
print('It\'s', "a \"quote\"", len("a\nb"))
print("C:\\new")
```

```output
It's a "quote" 3
C:\new
```

`len("a\nb")` 3 ga teng: `a`, yangi qator belgisi va `b`.

Uch qo'shtirnoq (`"""..."""` yoki `'''...'''`) **ko'p qatorli** satr yaratadi. Qatorlar orasidagi yangi qator ham satrning bir qismi:

```python
text = """one
two"""
print(text)
print(len(text))
```

```output
one
two
7
```

## Indekslash va kesish

Hammasi ro'yxatdagidek: indeks 0 dan boshlanadi, manfiy indeks oxiridan sanaydi, kesish `[start:stop:step]` yangi satr qaytaradi.

```python
s = "Python"
print(s[0], s[-1], s[1:4], s[::-1], s[::2])
```

```output
P n yth nohtyP Pto
```

## O'zgarmaslik

Satrdagi belgini almashtirib bo'lmaydi:

```python
s = "Python"
s[0] = "J"
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    s[0] = "J"
    ~^^^
TypeError: 'str' object does not support item assignment
```

Buning o'rniga **yangi satr** yasab, uni o'sha nomga beriladi:

```python
s = "Python"
s = "J" + s[1:]
print(s)
```

```output
Jython
```

## Operatorlar, ord() va chr()

`+` satrlarni qo'shib yozadi, `*` takrorlaydi, `in` esa satr ichida **qism satr** borligini tekshiradi. Har bir belgining son kodi bor: `ord()` belgidan kodni, `chr()` esa koddan belgini beradi.

```python
print("th" in "Python", ord("A"), chr(98), "ab" * 2 + "c")
```

```output
True 65 b ababc
```

Satrlar belgilar kodi bo'yicha, chapdan o'ngga solishtiriladi. Katta harflarning kodi kichiklarinikidan kichik (`"Z"` 90, `"a"` 97). Agar bir satr ikkinchisining boshi bo'lsa, qisqarog'i kichik hisoblanadi.

```python
print("apple" < "apples", "Zebra" < "apple", "a" * 3 == "aaa")
```

```output
True True True
```

## Satr metodlari

| Metod | Nima qiladi |
|---|---|
| `upper()`, `lower()` | hammasini katta / kichik harfga o'giradi |
| `capitalize()`, `title()` | birinchi harfni / har bir so'zning birinchi harfini katta qiladi |
| `strip()` | boshi va oxiridagi bo'sh joylarni olib tashlaydi |
| `replace(a, b)` | hamma `a` ni `b` ga almashtiradi |
| `find(s)` | `s` ning birinchi indeksi, topilmasa **−1** |
| `index(s)` | `find` kabi, lekin topilmasa **`ValueError`** |
| `count(s)` | `s` necha marta uchrashi |
| `split(sep)` | satrni ro'yxatga bo'ladi (argumentsiz — bo'sh joylar bo'yicha) |
| `sep.join(ro'yxat)` | ro'yxatdagi satrlarni `sep` bilan birlashtiradi |
| `startswith(s)`, `endswith(s)` | `s` bilan boshlanadimi / tugaydimi |
| `isdigit()`, `isalpha()` | faqat raqamlardan / faqat harflardan iboratmi |

```python
s = "  Hello World  "
print(s.strip())
print(s.strip().lower(), s.upper().strip())
print("a,b,c".split(","), "one two".split())
print("-".join(["x", "y", "z"]))
```

```output
Hello World
hello world HELLO WORLD
['a', 'b', 'c'] ['one', 'two']
x-y-z
```

```python
w = "banana"
print(w.replace("a", "o"), w.count("a"), w.find("n"), w.find("z"))
print("42".isdigit(), "4.2".isdigit(), "abc".isalpha(), w.startswith("ba"))
print(w.capitalize(), "hello world".title())
```

```output
bonono 3 2 -1
True False True True
Banana Hello World
```

`find()` topilmasa −1 qaytaradi, `index()` esa xato beradi:

```python
print("banana".index("z"))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("banana".index("z"))
          ~~~~~~~~~~~~~~^^^^^
ValueError: substring not found
```

**Eng muhim qoida:** satr metodlari satrni o'zgartirmaydi, **yangi satr qaytaradi**. Natija biror nomga berilmasa, u yo'qoladi:

```python
s = "abc"
s.upper()
print(s)
s = s.upper()
print(s)
```

```output
abc
ABC
```

## Satr bo'ylab tsikl

`for` satrning har bir belgisini navbat bilan beradi:

```python
vowels = 0
for ch in "education":
    if ch in "aeiou":
        vowels += 1
print(vowels)
```

```output
5
```

## Qanday yechiladi?

**Indeks savollarida** satr ostiga indekslarni yozib oling:

```text
 belgi:    a   b   c   d   e   f
 indeks:   0   1   2   3   4   5
 manfiy:  -6  -5  -4  -3  -2  -1
```

```python
s = "abcdef"
print(s[-2:0:-2], s[1::2])
```

```output
ec bdf
```

`s[-2:0:-2]`: −2 indeks — `e`, ikki qadam orqaga — `c`. Keyingisi 0-indeks bo'lardi, lekin stop kirmaydi. `s[1::2]`: 1-, 3- va 5-indekslar → `bdf`.

**Metodlar zanjirini** chapdan o'ngga, har qadamda oraliq natijani yozib hisoblang:

```python
print(" PCEP exam ".strip().lower().replace(" ", "_"))
```

```output
pcep_exam
```

`strip()` → `"PCEP exam"` → `lower()` → `"pcep exam"` → `replace` → `"pcep_exam"`.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Satr o'zgarmas: `s[0] = "x"` → `TypeError`.
    - Metod satrni o'zgartirmaydi: `s.upper()` natijasi biror nomga berilishi kerak.
    - `find()` topilmasa −1, `index()` esa `ValueError` beradi.
    - `\n`, `\t`, `\\` bittadan belgi: `len("a\tb")` → 3.
    - `split()` argumentsiz bo'lsa, istalgan bo'sh joylar bo'yicha bo'ladi va bo'sh qismlarni tashlab yuboradi.
    - `"5" + "5"` → `"55"`, `"5" * 2` ham `"55"`.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| s = "PCEP-30-02"
| print(s[2:4] + s[-1])
- `CE2`
+ `EP2`
- `EP-2`
- `EP02`
> `s[2:4]` — 2- va 3-indekslar: "EP". `s[-1]` oxirgi belgi: "2".

? Bu kod nimani chiqaradi?
| print("a-b-c".split("-")[1].upper())
- `b`
+ `B`
- `A`
- `['B']`
> `split("-")` → ['a', 'b', 'c'], `[1]` → 'b', `upper()` → 'B'.

? Bu kod nimani chiqaradi?
| s = "hello"
| s.capitalize()
| print(s)
- `Hello`
+ `hello`
- `HELLO`
- `None`
> `capitalize()` yangi satr qaytaradi, lekin u hech qayerga saqlanmadi. `s` o'zgarmadi.

? Bu kod nimani chiqaradi?
| print(len("a\tb\\"))
+ `4`
- `5`
- `6`
- `3`
> `a`, `\t`, `b` va `\\` — har biri bitta belgi.

? Bu kod nimani chiqaradi?
| print("banana".find("x"), "banana".index("n"))
+ `-1 2`
- `ValueError` xatosi
- `None 2`
- `0 2`
> "x" yo'q, shuning uchun `find` −1 qaytaradi. Birinchi "n" 2-indeksda.

? Bu kod nimani chiqaradi?
| s = "abc"
| s[1] = "z"
| print(s)
- `azc`
+ `TypeError` xatosi
- `abc`
- `zbc`
> Satr o'zgarmas: belgiga yangi qiymat berib bo'lmaydi.
```
