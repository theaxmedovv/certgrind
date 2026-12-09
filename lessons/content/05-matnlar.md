---
title: Matnlar (string)
part: ozgaruvchilar
summary: Satr yaratish va birlashtirish, len(), indeks va kesish, satr metodlari, f-string, split() va join()
minutes: 22
---

Dasturlarda eng ko'p ishlatiladigan ma'lumot turlaridan biri — matn. Python'da matn **string** (satr) deb ataladi, turi `str`. Bu darsda satrlar bilan ishlashning asosiy usullarini o'rganamiz.

## Satr yaratish

Satr yakka (`'...'`), qo'shaloq (`"..."`) yoki uchtalik (`"""..."""`) qo'shtirnoq ichida yoziladi. Uchtalik qo'shtirnoq bir necha qatorli matn uchun qulay.

```python
a = "Salom"
b = 'Python'
c = """Bu
bir necha
qatorli matn"""
print(a)
print(b)
print(c)
```

```output
Salom
Python
Bu
bir necha
qatorli matn
```

## Birlashtirish va takrorlash

`+` ikki satrni birlashtiradi, `*` esa satrni bir necha marta takrorlaydi:

```python
ism = "Aziza"
familiya = "Karimova"
toliq_ism = ism + " " + familiya
print(toliq_ism)
print("ha" * 3)
print("=" * 20)
```

```output
Aziza Karimova
hahaha
====================
```

Satrga sonni `+` bilan qo'shib bo'lmaydi — Python matn bilan sonni qanday qo'shishni bilmaydi:

```python
yosh = 13
print("Men " + yosh + " yoshdaman")
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print("Men " + yosh + " yoshdaman")
          ~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str
```

Yechim — sonni `str()` bilan matnga aylantirish: `"Men " + str(yosh) + " yoshdaman"`. Lekin bundan ham qulay usul bor — f-string. U haqida quyida.

## Satr uzunligi: len()

`len()` funksiyasi satrdagi belgilar sonini qaytaradi. Bo'sh joy va tinish belgilari ham hisoblanadi.

```python
print(len("Python"))
print(len("Salom, dunyo!"))
print(len(""))
```

```output
6
13
0
```

## Indekslar

Satrdagi har bir belgining tartib raqami — **indeksi** bor. Indekslar **0 dan** boshlanadi. Oxiridan sanash uchun manfiy indekslar ishlatiladi: `-1` — oxirgi belgi, `-2` — oxiridan ikkinchi va hokazo.

| Belgi | P | Y | T | H | O | N |
|---|---|---|---|---|---|---|
| Indeks | 0 | 1 | 2 | 3 | 4 | 5 |
| Manfiy indeks | -6 | -5 | -4 | -3 | -2 | -1 |

Belgini olish uchun indeksni kvadrat qavsda yozamiz:

```python
soz = "PYTHON"
print(soz[0])
print(soz[3])
print(soz[-1])
print(soz[-2])
```

```output
P
H
N
O
```

Mavjud bo'lmagan indeksga murojaat qilinsa, `IndexError` chiqadi. 6 harfli so'zning oxirgi indeksi `5` ekanini unutmang:

```python
soz = "PYTHON"
print(soz[6])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(soz[6])
          ~~~^^^
IndexError: string index out of range
```

## Kesish (slicing)

Satrning bir qismini olish uchun `satr[boshi:oxiri]` yoziladi. **Boshi** natijaga kiradi, **oxiri** esa kirmaydi. Boshi yozilmasa — satr boshidan, oxiri yozilmasa — satr oxirigacha olinadi. Uchinchi son — **qadam**.

```python
soz = "dasturlash"
print(soz[0:6])
print(soz[6:])
print(soz[:3])
print(soz[-4:])
print(soz[::2])
print(soz[::-1])
```

```output
dastur
lash
das
lash
dsuls
hsalrutsad
```

!!! tip "Satrni teskari aylantirish"
    `satr[::-1]` — satrni teskari o'qishning eng qisqa usuli: qadam `-1` bo'lsa, belgilar oxiridan boshiga qarab olinadi.

## Satr metodlari

**Metod** — ma'lum turdagi qiymatga tegishli funksiya. U qiymatdan keyin nuqta qo'yib chaqiriladi: `satr.upper()`. Eng ko'p ishlatiladiganlari:

| Metod | Nima qiladi |
|---|---|
| `upper()` / `lower()` | hamma harflarni katta / kichik qiladi |
| `title()` | har bir so'zni bosh harf bilan yozadi |
| `capitalize()` | faqat birinchi harfni katta qiladi |
| `strip()` | boshi va oxiridagi bo'sh joylarni olib tashlaydi |
| `replace(eski, yangi)` | matn qismini almashtiradi |
| `count(x)` | `x` necha marta uchrashini sanaydi |
| `find(x)` | `x` qayerdan boshlanishini (indeksini) topadi, topilmasa `-1` |
| `startswith(x)` / `endswith(x)` | `x` bilan boshlanadimi / tugaydimi |
| `isdigit()` / `isalpha()` | faqat raqamlardanmi / faqat harflardanmi |

### Harflar kattaligi

```python
ism = "aziza karimova"
print(ism.upper())
print(ism.title())
print(ism.capitalize())
print("SALOM".lower())
```

```output
AZIZA KARIMOVA
Aziza Karimova
Aziza karimova
salom
```

### Bo'sh joylarni tozalash

Foydalanuvchi ko'pincha bilmasdan ortiqcha bo'sh joy kiritib yuboradi. `strip()` ularni olib tashlaydi (`lstrip()` — faqat chapdan, `rstrip()` — faqat o'ngdan):

```python
pochta = "   ali@mail.uz   "
print("[" + pochta + "]")
print("[" + pochta.strip() + "]")
print("[" + pochta.lstrip() + "]")
print("[" + pochta.rstrip() + "]")
```

```output
[   ali@mail.uz   ]
[ali@mail.uz]
[ali@mail.uz   ]
[   ali@mail.uz]
```

### Qidirish va almashtirish

```python
gap = "Men olma yaxshi ko'raman. Olma foydali."
print(gap.replace("olma", "nok"))
print(gap.lower().count("olma"))
print(gap.find("yaxshi"))
print(gap.find("banan"))
```

```output
Men nok yaxshi ko'raman. Olma foydali.
2
9
-1
```

E'tibor bering: `replace()` katta harf bilan yozilgan `Olma` ni almashtirmadi — Python uchun `olma` va `Olma` har xil matn. Ikkinchi qatorda esa avval hamma harflarni kichik qilib (`lower()`), keyin sanadik. Metodlarni shunday ketma-ket ulash mumkin.

### Tekshiruvchi metodlar

Bu metodlar `True` (rost) yoki `False` (yolg'on) qaytaradi:

```python
fayl = "rasm.png"
print(fayl.endswith(".png"))
print(fayl.startswith("doc"))
print("2026".isdigit())
print("12a".isdigit())
print("Salom".isalpha())
```

```output
True
False
True
False
True
```

## Satrlar o'zgarmas

Satrni yaratgandan keyin uning ichidagi belgini almashtirib bo'lmaydi:

```python
soz = "Python"
soz[0] = "J"
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    soz[0] = "J"
    ~~~^^^
TypeError: 'str' object does not support item assignment
```

Shuning uchun satr metodlari asl satrni o'zgartirmaydi — ular **yangi satr** qaytaradi. Natijani saqlash uchun uni o'zgaruvchiga yozish kerak:

```python
soz = "python"
katta = soz.upper()
print(soz)
print(katta)
soz = "J" + soz[1:]
print(soz)
```

```output
python
PYTHON
Jython
```

## f-string — qulay formatlash

Satr oldiga `f` harfini qo'ysangiz, uning ichidagi jingalak qavslar `{ }` ga o'zgaruvchi yoki ifoda yozish mumkin. Python ularning qiymatini matnga o'zi qo'yib beradi va sonlarni `str()` ga aylantirish shart emas.

```python
ism = "Aziza"
yosh = 13
print(f"Salom, {ism}! Siz {yosh} yoshdasiz.")
print(f"Kelasi yili {yosh + 1} yoshga to'lasiz.")
print(f"Ismingizda {len(ism)} ta harf bor.")
```

```output
Salom, Aziza! Siz 13 yoshdasiz.
Kelasi yili 14 yoshga to'lasiz.
Ismingizda 5 ta harf bor.
```

Ikki nuqtadan keyin **format** ko'rsatish mumkin: `,` — minglarni ajratish, `.2f` — verguldan keyin 2 xona, `>6` / `^6` — 6 belgilik joyda o'ngga / o'rtaga tekislash:

```python
narx = 1250000
pi = 3.14159265
soz = "OK"
print(f"Narxi: {narx:,} so'm")
print(f"Pi soni: {pi:.2f}")
print(f"[{soz:>6}]")
print(f"[{soz:^6}]")
```

```output
Narxi: 1,250,000 so'm
Pi soni: 3.14
[    OK]
[  OK  ]
```

!!! note "Eski usullar"
    Boshqa kodlarda `"Salom, {}!".format(ism)` yoki `"Salom, " + ism + "!"` ko'rinishini ham uchratasiz. Ular ham ishlaydi, lekin f-string eng qisqa va o'qilishi oson usul.

## in operatori

`in` matn ichida boshqa matn borligini tekshiradi, `not in` esa yo'qligini:

```python
gap = "Python o'rganish qiziqarli"
print("Python" in gap)
print("java" in gap)
print("java" not in gap)
```

```output
True
False
True
```

## split() va join()

`split()` satrni bo'laklarga ajratib, **ro'yxat** qaytaradi (ro'yxatlar bilan keyingi darslarda yaqindan tanishamiz). Ajratuvchi berilmasa, bo'sh joylar bo'yicha ajratadi. `join()` esa teskarisi — bo'laklarni bitta satrga yig'adi.

```python
mevalar = "olma,anor,uzum"
royxat = mevalar.split(",")
print(royxat)
print(" va ".join(royxat))
print("Python juda zo'r til".split())
```

```output
['olma', 'anor', 'uzum']
olma va anor va uzum
['Python', 'juda', "zo'r", 'til']
```

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| s = "Python"
| print(s[1])
- `P`
+ `y`
- `t`
- `Py`
> Indekslar 0 dan boshlanadi: `s[0]` — `P`, `s[1]` — `y`.

? `"Python"[-1]` qiymati?
- `P`
+ `n`
- `o`
- Xato chiqadi
> `-1` — oxirgi belgi.

? Bu kod nimani chiqaradi?
| print("Python"[1:4])
- `Pyt`
+ `yth`
- `ytho`
- `ytho n`
> 1-indeksdan boshlab, 4-indeksgacha (4 kirmaydi): `y`, `t`, `h`.

? `len("salom dunyo")` nechaga teng?
- `10`
+ `11`
- `2`
- `12`
> Bo'sh joy ham belgi hisoblanadi: 5 + 1 + 5 = 11.

? Bu kod nimani chiqaradi?
| ism = "Ali"
| print(f"{ism} {len(ism)}")
- `{ism} {len(ism)}`
- `Ali len(ism)`
+ `Ali 3`
- `ism 3`

? Satr metodi asl satrni o'zgartiradimi? Bu kod nimani chiqaradi?
| soz = "salom"
| soz.upper()
| print(soz)
- `SALOM`
+ `salom`
- `Salom`
- Xato chiqadi
> `upper()` yangi satr qaytaradi, lekin u hech qayerga saqlanmadi. `soz` o'zgarmadi.
```

## Mashqlar

### 1. Qisqa imzo

Foydalanuvchidan ism va familiyani so'rang va `Familiya I.` ko'rinishida chiqaring. Foydalanuvchi kichik harflar bilan yozsa ham natija to'g'ri chiqsin: `aziza` va `karimova` uchun `Karimova A.`

```python
ism = input("Ism: ")
familiya = input("Familiya: ")
```

```stdin
aziza
karimova
```

```solution
ism = input("Ism: ")
familiya = input("Familiya: ")
print(f"{familiya.title()} {ism[0].upper()}.")
```

```stdin
aziza
karimova
```

### 2. Teskari so'z

Foydalanuvchi kiritgan so'zni teskari tartibda chiqaring: `kitob` → `botik`.

```solution
soz = input("So'z: ")
print(soz[::-1])
```

```stdin
kitob
```

### 3. Harflarni sanash

`"Assalomu alaykum, aziz do'stlar!"` gapida `a` harfi necha marta uchraydi? Katta `A` ham hisoblansin.

```solution
gap = "Assalomu alaykum, aziz do'stlar!"
print(gap.lower().count("a"))
```

### 4. Elektron pochta

`"ali.valiyev@mail.uz"` manzilidan foydalanuvchi nomi (`ali.valiyev`) va domenni (`mail.uz`) ajratib chiqaring. Ikki usulda urinib ko'ring: `find()` va kesish bilan hamda `split("@")` bilan.

```solution
pochta = "ali.valiyev@mail.uz"
belgi = pochta.find("@")
print(pochta[:belgi])
print(pochta[belgi + 1:])

nom, domen = pochta.split("@")
print(nom, domen)
```

### 5. Chek

Mahsulot nomi, narxi va sonini o'zgaruvchilarga yozing va f-string bilan quyidagidek chek chiqaring (narxlar minglar ajratilgan holda):

```output
Mahsulot: Daftar
Narxi: 4,500 so'm x 12 dona
Jami: 54,000 so'm
```

```solution
nomi = "Daftar"
narx = 4500
soni = 12
print(f"Mahsulot: {nomi}")
print(f"Narxi: {narx:,} so'm x {soni} dona")
print(f"Jami: {narx * soni:,} so'm")
```
