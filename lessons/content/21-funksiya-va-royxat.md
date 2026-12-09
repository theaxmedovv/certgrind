---
title: Funksiyalar va ro'yxatlar
part: funksiyalar
summary: Ro'yxatni funksiyaga berish, funksiya ichida ro'yxatni o'zgartirish, nusxa bilan himoyalash, ro'yxat qaytarish, key= bilan saralash va o'zgaruvchan standart qiymat xavfi
minutes: 22
---

Funksiyalar ko'pincha ro'yxatlar bilan ishlaydi: o'quvchilar ro'yxatini chiqaradi, baholarning o'rtachasini hisoblaydi, keraklilarini saralab beradi. Bu darsda ro'yxat funksiyaga berilganda nima bo'lishini va bundan qanday to'g'ri foydalanishni o'rganamiz.

## Ro'yxatni funksiyaga berish

Ro'yxat ham boshqa qiymatlar kabi argument sifatida beriladi:

```python
def hammaga_salom(ismlar):
    for ism in ismlar:
        print(f"Salom, {ism}!")

sinf = ["Aziza", "Bobur", "Dilnoza"]
hammaga_salom(sinf)
```

```output
Salom, Aziza!
Salom, Bobur!
Salom, Dilnoza!
```

## Funksiya ro'yxatni o'zgartira oladi

Muhim farq: funksiyaga ro'yxat berilganda uning **nusxasi emas, o'zi** beriladi. Shuning uchun funksiya ichidagi o'zgarishlar asl ro'yxatda ham ko'rinadi:

```python
def tekshir(tekshirilmagan, tekshirilgan):
    while tekshirilmagan:
        ish = tekshirilmagan.pop(0)
        print("Tekshirildi:", ish)
        tekshirilgan.append(ish)

uy_vazifalari = ["Aziza", "Bobur", "Dilnoza"]
tayyor = []
tekshir(uy_vazifalari, tayyor)
print("Tekshirilmagan:", uy_vazifalari)
print("Tekshirilgan:", tayyor)
```

```output
Tekshirildi: Aziza
Tekshirildi: Bobur
Tekshirildi: Dilnoza
Tekshirilmagan: []
Tekshirilgan: ['Aziza', 'Bobur', 'Dilnoza']
```

Bu ko'pincha foydali: ma'lumotlarni qayta ishlovchi funksiya natijani to'g'ridan-to'g'ri ro'yxatga yozib qo'yadi.

## Sonlar va satrlar bunday o'zgarmaydi

Son, satr va tuple **o'zgarmas** turlar. Funksiya ichida parametrga yangi qiymat berilsa, bu tashqaridagi o'zgaruvchiga ta'sir qilmaydi. Ro'yxat esa o'zgaruvchan — uning ichidagi o'zgarish hammaga ko'rinadi:

```python
def oshir(son):
    son += 1
    print("Funksiya ichida:", son)

def qosh(royxat):
    royxat.append(4)
    print("Funksiya ichida:", royxat)

x = 10
oshir(x)
print("Tashqarida:", x)

r = [1, 2, 3]
qosh(r)
print("Tashqarida:", r)
```

```output
Funksiya ichida: 11
Tashqarida: 10
Funksiya ichida: [1, 2, 3, 4]
Tashqarida: [1, 2, 3, 4]
```

## Asl ro'yxatni himoyalash

Agar asl ro'yxat o'zgarmasligi kerak bo'lsa, funksiyaga uning **nusxasini** bering — `[:]` yoki `copy()` bilan:

```python
def tekshir(tekshirilmagan, tekshirilgan):
    while tekshirilmagan:
        tekshirilgan.append(tekshirilmagan.pop(0))

uy_vazifalari = ["Aziza", "Bobur", "Dilnoza"]
tayyor = []
tekshir(uy_vazifalari[:], tayyor)
print("Asl ro'yxat:", uy_vazifalari)
print("Tekshirilgan:", tayyor)
```

```output
Asl ro'yxat: ['Aziza', 'Bobur', 'Dilnoza']
Tekshirilgan: ['Aziza', 'Bobur', 'Dilnoza']
```

!!! note "Nusxani faqat kerak bo'lsa oling"
    Katta ro'yxatdan nusxa olish vaqt va xotira talab qiladi. Asl ro'yxatni saqlab qolish haqiqatan kerak bo'lgandagina nusxa bering.

## Ro'yxat qaytaruvchi funksiyalar

Ko'pincha eng toza yo'l — kirgan ro'yxatga umuman tegmasdan, natijani **yangi ro'yxat** sifatida qaytarish. Bunday funksiyalarni bir-biriga ulab ishlatish mumkin:

```python
def juftlar(sonlar):
    natija = []
    for son in sonlar:
        if son % 2 == 0:
            natija.append(son)
    return natija

def kvadratlar(sonlar):
    return [son ** 2 for son in sonlar]

asl = [1, 2, 3, 4, 5, 6]
print(juftlar(asl))
print(kvadratlar(juftlar(asl)))
print(asl)
```

```output
[2, 4, 6]
[4, 16, 36]
[1, 2, 3, 4, 5, 6]
```

## Funksiyani argument sifatida berish

`sorted()`, `max()` va `min()` ga `key=` parametri orqali **funksiya** berish mumkin. Ular elementlarni shu funksiya qaytargan qiymat bo'yicha taqqoslaydi:

```python
sozlar = ["olma", "anor", "uzum", "qulupnay", "nok"]
print(sorted(sozlar, key=len))
print(max(sozlar, key=len))

def oxirgi_harf(soz):
    return soz[-1]

print(sorted(sozlar, key=oxirgi_harf))
```

```output
['nok', 'olma', 'anor', 'uzum', 'qulupnay']
qulupnay
['olma', 'nok', 'uzum', 'anor', 'qulupnay']
```

E'tibor bering: `key=len` — qavslarsiz! Biz funksiyani chaqirmayapmiz, balki uni `sorted()` ga **beryapmiz** — u har bir element uchun o'zi chaqiradi.

Kichik funksiyani alohida yozib o'tirmaslik uchun `lambda` — bir qatorli nomsiz funksiya ishlatiladi:

```python
natijalar = [("Aziza", 92), ("Bobur", 78), ("Dilnoza", 85)]
print(sorted(natijalar, key=lambda juft: juft[1], reverse=True))
```

```output
[('Aziza', 92), ('Dilnoza', 85), ('Bobur', 78)]
```

`lambda juft: juft[1]` — bu `def` bilan yozilgan quyidagi funksiyaning qisqa shakli: `def f(juft): return juft[1]`.

## Ehtiyot bo'ling: ro'yxat standart qiymat sifatida

Bu — tajribali dasturchilarni ham chalg'itadigan tuzoq:

```python
def qosh(element, royxat=[]):
    royxat.append(element)
    return royxat

print(qosh("olma"))
print(qosh("nok"))
```

```output
['olma']
['olma', 'nok']
```

Ikkinchi chaqiruvda yangi, bo'sh ro'yxat kutgan edik, lekin «olma» hali ham u yerda! Sababi: standart qiymat funksiya **yaratilganda bir marta** hisoblanadi va keyingi barcha chaqiruvlarda **o'sha bitta** ro'yxat ishlatiladi. To'g'ri usul — `None` dan foydalanish:

```python
def qosh(element, royxat=None):
    if royxat is None:
        royxat = []
    royxat.append(element)
    return royxat

print(qosh("olma"))
print(qosh("nok"))
```

```output
['olma']
['nok']
```

!!! warning "Qoida"
    Standart qiymat sifatida hech qachon o'zgaruvchan qiymat (`[]`, `{}`) bermang. Buning o'rniga `None` bering va funksiya ichida yangi ro'yxat yoki lug'at yarating.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f(r):
|     r.append(9)
| a = [1]
| f(a)
| print(a)
- `[1]`
+ `[1, 9]`
- `[9]`
- `None`
> Funksiyaga ro'yxatning o'zi berildi, shuning uchun o'zgarish asl ro'yxatda ham ko'rinadi.

? Bu kod nimani chiqaradi?
| def f(n):
|     n += 1
| x = 5
| f(x)
| print(x)
+ `5`
- `6`
- `None`
- Xato chiqadi
> Son o'zgarmas tur — funksiya ichidagi `n += 1` tashqaridagi `x` ga ta'sir qilmaydi.

? Bu kod nimani chiqaradi?
| def f(r):
|     r.append(9)
| a = [1]
| f(a[:])
| print(a)
+ `[1]`
- `[1, 9]`
- `[9]`
- Xato chiqadi
> Funksiyaga nusxa berildi — asl ro'yxat o'zgarmadi.

? Bu kod nimani chiqaradi?
| print(sorted(["ccc", "a", "bb"], key=len))
- `['ccc', 'bb', 'a']`
+ `['a', 'bb', 'ccc']`
- `['a', 'ccc', 'bb']`
- `[3, 1, 2]`

? Bu kod nimani chiqaradi?
| def f(x, r=[]):
|     r.append(x)
|     return r
| f(1)
| print(f(2))
- `[2]`
+ `[1, 2]`
- `[1]`
- `[]`
> Standart ro'yxat faqat bir marta yaratiladi va chaqiruvlar orasida saqlanib qoladi.

? `sorted(sozlar, key=len)` da nega `len` qavslarsiz yozilgan?
- Bu xato, `len()` deb yozish kerak
+ Funksiya chaqirilmayapti, balki `sorted()` ga berilyapti
- `len` — funksiya emas, o'zgaruvchi
- Qavslar ixtiyoriy
```

## Mashqlar

### 1. Katta harflar

`katta_harflar(ismlar)` funksiyasi ismlarning KATTA harfli nusxalaridan iborat **yangi** ro'yxat qaytarsin. Asl ro'yxat o'zgarmaganini tekshiring.

```solution
def katta_harflar(ismlar):
    return [ism.upper() for ism in ismlar]

sinf = ["Aziza", "Bobur", "Dilnoza"]
print(katta_harflar(sinf))
print(sinf)
```

### 2. Tozalash

Ikki xil funksiya yozing: `tozala(royxat)` — bo'sh satrlarni **asl ro'yxatning o'zidan** o'chiradi (hech narsa qaytarmaydi), `tozalangan(royxat)` esa bo'sh satrlarsiz **yangi** ro'yxat qaytaradi. Ikkalasini sinab, farqini ko'ring.

```solution
def tozala(royxat):
    while "" in royxat:
        royxat.remove("")

def tozalangan(royxat):
    return [x for x in royxat if x != ""]

javoblar = ["A", "", "C", "", "B"]
print(tozalangan(javoblar))
print(javoblar)
tozala(javoblar)
print(javoblar)
```

### 3. O'rtacha

`ortacha(sonlar)` funksiyasi ro'yxatdagi sonlarning o'rtachasini qaytarsin. Ro'yxat bo'sh bo'lsa, nolga bo'lish xatosi chiqmasin — funksiya `0` qaytarsin.

```solution
def ortacha(sonlar):
    if not sonlar:
        return 0
    return sum(sonlar) / len(sonlar)

print(ortacha([4, 5, 3, 5]))
print(ortacha([]))
```

### 4. Uzunlik bo'yicha

`["anor", "olma", "nok", "behi", "o'rik", "uzum"]` so'zlarini avval uzunligi bo'yicha, uzunligi bir xil bo'lsa — alifbo bo'yicha saralang. Ishora: `key` funksiyasi tuple qaytarsa, Python avval birinchi, keyin ikkinchi element bo'yicha taqqoslaydi: `key=lambda s: (len(s), s)`.

```solution
sozlar = ["anor", "olma", "nok", "behi", "o'rik", "uzum"]
print(sorted(sozlar, key=lambda s: (len(s), s)))
```

### 5. Tuzoqni tuzating

Bu funksiya har bir yangi o'quvchi uchun alohida baholar ro'yxati yaratishi kerak edi, lekin baholar aralashib ketyapti. Xatoni tuzating.

```python
def baho_qosh(baho, baholar=[]):
    baholar.append(baho)
    return baholar

aziza = baho_qosh(5)
bobur = baho_qosh(3)
print("Aziza:", aziza)
print("Bobur:", bobur)
```

```output
Aziza: [5, 3]
Bobur: [5, 3]
```

```solution
def baho_qosh(baho, baholar=None):
    if baholar is None:
        baholar = []
    baholar.append(baho)
    return baholar

aziza = baho_qosh(5)
bobur = baho_qosh(3)
print("Aziza:", aziza)
print("Bobur:", bobur)
```
