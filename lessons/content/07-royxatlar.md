---
title: Ro'yxatlar (list)
part: ozgaruvchilar
summary: Ro'yxat yaratish, elementlarga indeks orqali murojaat, o'zgartirish, qo'shish (append, insert) va o'chirish (del, pop, remove)
minutes: 18
---

Bitta o'zgaruvchida bitta qiymat saqlanadi. Butun sinfning ismlari, kundalikdagi baholar yoki xaridlar ro'yxati kabi ko'p qiymatlarni saqlash uchun esa **ro'yxat** (`list`) ishlatiladi.

## Ro'yxat yaratish

Ro'yxat kvadrat qavslar `[ ]` ichida yoziladi, elementlar vergul bilan ajratiladi:

```python
fanlar = ["matematika", "fizika", "ona tili", "ingliz tili"]
print(fanlar)
```

```output
['matematika', 'fizika', 'ona tili', 'ingliz tili']
```

!!! tip "Nomni ko'plikda yozing"
    Ro'yxat ko'p narsani saqlagani uchun uning nomini ko'plikda yozish odat: `fanlar`, `ismlar`, `baholar`. Shunda `fan` — bitta element, `fanlar` — butun ro'yxat ekani darhol tushuniladi.

## Elementga murojaat

Ro'yxat elementlari ham satrdagi belgilar kabi **0 dan** boshlab raqamlangan. Manfiy indeks oxiridan sanaydi.

```python
fanlar = ["matematika", "fizika", "ona tili", "ingliz tili"]
print(fanlar[0])
print(fanlar[2])
print(fanlar[-1])
print(fanlar[0].upper())
print(f"Eng sevimli fanim — {fanlar[1]}.")
```

```output
matematika
ona tili
ingliz tili
MATEMATIKA
Eng sevimli fanim — fizika.
```

Ro'yxatda yo'q indeksga murojaat qilinsa, `IndexError` chiqadi. 3 ta elementli ro'yxatning oxirgi indeksi — `2`:

```python
sonlar = [10, 20, 30]
print(sonlar[3])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(sonlar[3])
          ~~~~~~^^^
IndexError: list index out of range
```

## Elementni o'zgartirish

Satrdan farqli ravishda ro'yxatni o'zgartirish mumkin. Buning uchun kerakli indeksga yangi qiymat beriladi:

```python
mehmonlar = ["Ali", "Vali", "Gulnora"]
mehmonlar[1] = "Sardor"
print(mehmonlar)
```

```output
['Ali', 'Sardor', 'Gulnora']
```

## Element qo'shish

`append()` — elementni ro'yxat **oxiriga** qo'shadi. Ko'pincha bo'sh ro'yxatdan boshlab, uni asta-sekin to'ldirib boriladi:

```python
savat = []
savat.append("non")
savat.append("sut")
savat.append("tuxum")
print(savat)
```

```output
['non', 'sut', 'tuxum']
```

`insert(indeks, qiymat)` — elementni ko'rsatilgan **joyga** qo'yadi, qolganlari bir pog'ona o'ngga suriladi:

```python
navbat = ["Ali", "Vali", "Gulnora"]
navbat.insert(0, "Dilshod")
navbat.insert(2, "Madina")
print(navbat)
```

```output
['Dilshod', 'Ali', 'Madina', 'Vali', 'Gulnora']
```

## Element o'chirish

### del — indeks bo'yicha

```python
ranglar = ["qizil", "yashil", "ko'k", "sariq"]
del ranglar[1]
print(ranglar)
```

```output
['qizil', "ko'k", 'sariq']
```

### pop() — olib, qaytaradi

`pop()` oxirgi elementni ro'yxatdan olib tashlaydi va uni **qaytaradi** — shuning uchun o'chirilgan qiymatdan keyin ham foydalanish mumkin. `pop(indeks)` istalgan joydagi elementni oladi.

```python
ranglar = ["qizil", "yashil", "ko'k", "sariq"]
oxirgi = ranglar.pop()
print(oxirgi)
print(ranglar)
birinchi = ranglar.pop(0)
print(birinchi)
print(ranglar)
```

```output
sariq
['qizil', 'yashil', "ko'k"]
qizil
['yashil', "ko'k"]
```

### remove() — qiymat bo'yicha

Indeks noma'lum, lekin qiymat ma'lum bo'lsa, `remove()` ishlatiladi. U faqat **birinchi** uchragan mos elementni o'chiradi:

```python
mevalar = ["olma", "nok", "olma", "uzum"]
mevalar.remove("olma")
print(mevalar)
```

```output
['nok', 'olma', 'uzum']
```

Ro'yxatda yo'q qiymatni o'chirmoqchi bo'lsangiz, `ValueError` chiqadi:

```python
mevalar = ["olma", "nok"]
mevalar.remove("banan")
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    mevalar.remove("banan")
    ~~~~~~~~~~~~~~^^^^^^^^^
ValueError: list.remove(x): x not in list
```

| Usul | Qachon ishlatiladi |
|---|---|
| `del royxat[i]` | indeks ma'lum, o'chirilgan qiymat kerak emas |
| `royxat.pop(i)` | indeks ma'lum va o'chirilgan qiymat kerak |
| `royxat.remove(x)` | faqat qiymat ma'lum |

## Uzunlik va tekshirish

`len()` ro'yxatdagi elementlar sonini beradi, `in` esa element ro'yxatda bor-yo'qligini tekshiradi:

```python
sinfdoshlar = ["Aziza", "Bobur", "Dilnoza", "Jasur"]
print(len(sinfdoshlar))
print("Bobur" in sinfdoshlar)
print("Kamola" in sinfdoshlar)
print(sinfdoshlar[len(sinfdoshlar) - 1])
```

```output
4
True
False
Jasur
```

## Turli turdagi elementlar

Ro'yxatda istalgan turdagi qiymatlar saqlanishi mumkin. Lekin amalda bitta ro'yxatda odatda bir xil ma'nodagi qiymatlar saqlanadi.

```python
oquvchi = ["Aziza", 13, 4.8, True]
print(oquvchi)
print(type(oquvchi))
bosh_royxat = []
print(len(bosh_royxat))
```

```output
['Aziza', 13, 4.8, True]
<class 'list'>
0
```

## list() bilan ro'yxat yasash

`list()` funksiyasi boshqa ketma-ketliklardan ro'yxat yasaydi. `range(n)` — `0` dan `n - 1` gacha sonlar, `range(a, b, qadam)` — `a` dan `b` gacha (b kirmaydi) berilgan qadam bilan. `range()` bilan keyingi darslarda yaqindan ishlaymiz.

```python
print(list(range(5)))
print(list(range(1, 11, 2)))
print(list("salom"))
```

```output
[0, 1, 2, 3, 4]
[1, 3, 5, 7, 9]
['s', 'a', 'l', 'o', 'm']
```

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| a = [10, 20, 30]
| print(a[1])
- `10`
+ `20`
- `30`
- `[20]`

? Bu kod nimani chiqaradi?
| a = [10, 20, 30]
| print(a[-1])
- `10`
- `-1`
+ `30`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| a = [1, 2]
| a.append(3)
| print(len(a))
- `2`
+ `3`
- `[1, 2, 3]`
- `4`

? Bu kod nimani chiqaradi?
| harflar = ["x", "y", "z"]
| oxirgi = harflar.pop()
| print(oxirgi)
- `x`
+ `z`
- `["x", "y"]`
- `None`
> `pop()` oxirgi elementni olib tashlaydi va qaytaradi.

? Bu kod nimani chiqaradi?
| a = [1, 2, 1]
| a.remove(1)
| print(a)
- `[2]`
+ `[2, 1]`
- `[1, 2]`
- `[1, 1]`
> `remove()` faqat birinchi uchragan qiymatni o'chiradi.

? Bu kod nimani chiqaradi?
| a = ["b", "c"]
| a.insert(0, "a")
| print(a)
+ `['a', 'b', 'c']`
- `['b', 'c', 'a']`
- `['b', 'a', 'c']`
- `['a', 'c']`
```

## Mashqlar

### 1. Do'stlar

Uchta do'stingiz ismidan ro'yxat tuzing. Har biriga ro'yxatdagi indeksi orqali murojaat qilib, alohida tabrik chiqaring: `Salom, Aziza! Bugun darsga kelasanmi?`

```solution
dostlar = ["Aziza", "Bobur", "Dilnoza"]
print(f"Salom, {dostlar[0]}! Bugun darsga kelasanmi?")
print(f"Salom, {dostlar[1]}! Bugun darsga kelasanmi?")
print(f"Salom, {dostlar[2]}! Bugun darsga kelasanmi?")
```

### 2. Tug'ilgan kun

Tug'ilgan kuningizga 3 kishini taklif qildingiz. Ulardan biri kela olmasligini aytdi — uning o'rniga boshqasini taklif qiling. Keyin yana ikki kishini qo'shing: birini ro'yxat boshiga, birini oxiriga. Oxirida ro'yxatni va mehmonlar sonini chiqaring.

```solution
mehmonlar = ["Ali", "Vali", "Gulnora"]
mehmonlar[1] = "Sardor"
mehmonlar.insert(0, "Madina")
mehmonlar.append("Jasur")
print(mehmonlar)
print("Mehmonlar soni:", len(mehmonlar))
```

### 3. Xaridlar ro'yxati

Bo'sh ro'yxat yarating. Foydalanuvchidan uchta mahsulot nomini so'rab, ularni ro'yxatga qo'shing. Oxirida ro'yxatni va undagi mahsulotlar sonini chiqaring.

```python
xaridlar = []
```

```stdin
non
sut
olma
```

```solution
xaridlar = []
xaridlar.append(input("1-mahsulot: "))
xaridlar.append(input("2-mahsulot: "))
xaridlar.append(input("3-mahsulot: "))
print(xaridlar)
print("Jami:", len(xaridlar), "ta")
```

```stdin
non
sut
olma
```

### 4. Navbat

Shifokor qabulida navbatda 5 kishi turibdi. Navbatdagi dastlabki ikki kishi qabul qilindi: ularni `pop(0)` bilan navbatdan chiqaring, har biri uchun `... qabul qilindi` deb yozing va oxirida navbatda kimlar qolganini chiqaring.

```solution
navbat = ["Anvar", "Barno", "Davron", "Elnora", "Farrux"]
birinchi = navbat.pop(0)
print(birinchi, "qabul qilindi")
ikkinchi = navbat.pop(0)
print(ikkinchi, "qabul qilindi")
print("Navbatda qolganlar:", navbat)
```
