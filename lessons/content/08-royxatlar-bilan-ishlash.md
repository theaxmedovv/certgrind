---
title: Ro'yxatlar bilan ishlash
part: ozgaruvchilar
summary: Saralash (sort, sorted), teskari tartib, sum/min/max, kesish, to'g'ri nusxa olish, foydali metodlar va o'zgarmas ro'yxat — tuple
minutes: 22
---

Ro'yxat yaratish va to'ldirishni o'rgandik. Endi ro'yxatlarni saralash, ulardan bir qismini ajratib olish, nusxalash va hisob-kitob qilishni ko'ramiz. Dars oxirida ro'yxatning «o'zgarmas qarindoshi» — **tuple** bilan tanishamiz.

## Saralash: sort()

`sort()` metodi ro'yxatni joyida — **butunlay** saralaydi: sonlarni o'sish tartibida, matnlarni alifbo bo'yicha. `reverse=True` berilsa, teskari tartibda.

```python
shaharlar = ["Samarqand", "Buxoro", "Andijon", "Xiva", "Termiz"]
shaharlar.sort()
print(shaharlar)
shaharlar.sort(reverse=True)
print(shaharlar)
```

```output
['Andijon', 'Buxoro', 'Samarqand', 'Termiz', 'Xiva']
['Xiva', 'Termiz', 'Samarqand', 'Buxoro', 'Andijon']
```

## Vaqtincha saralash: sorted()

`sorted()` funksiyasi esa asl ro'yxatga tegmaydi — saralangan **yangi** ro'yxat qaytaradi:

```python
ballar = [78, 95, 62, 88, 100]
print(sorted(ballar))
print(sorted(ballar, reverse=True))
print(ballar)
```

```output
[62, 78, 88, 95, 100]
[100, 95, 88, 78, 62]
[78, 95, 62, 88, 100]
```

!!! warning "sort() hech narsa qaytarmaydi"
    `yangi = ballar.sort()` deb yozish ko'p uchraydigan xato: `sort()` ro'yxatni joyida o'zgartiradi va `None` (hech narsa) qaytaradi. Saralangan nusxa kerak bo'lsa — `sorted(ballar)`.

Katta harflar kichik harflardan **oldin** saralanadi. Harflar kattaligiga qaramay saralash uchun `key=str.lower` beriladi:

```python
sozlar = ["banan", "Olma", "anor"]
print(sorted(sozlar))
print(sorted(sozlar, key=str.lower))
```

```output
['Olma', 'anor', 'banan']
['anor', 'banan', 'Olma']
```

## Teskari tartib: reverse()

`reverse()` ro'yxatni saralamaydi — shunchaki elementlar tartibini teskari aylantiradi. Kesish bilan `[::-1]` esa teskari **nusxa** olinadi.

```python
navbat = ["Ali", "Vali", "Gulnora"]
navbat.reverse()
print(navbat)
print(navbat[::-1])
```

```output
['Gulnora', 'Vali', 'Ali']
['Ali', 'Vali', 'Gulnora']
```

## Sonli ro'yxatlar: sum, min, max

```python
baholar = [5, 4, 5, 3, 5, 4]
print(sum(baholar))
print(min(baholar))
print(max(baholar))
print(round(sum(baholar) / len(baholar), 2))
```

```output
26
3
5
4.33
```

Oxirgi qatorda o'rtacha qiymat hisoblandi: yig'indi elementlar soniga bo'lindi.

## Ro'yxatni kesish

Satrlardagi kabi ro'yxatdan ham bir qismini kesib olish mumkin: `royxat[boshi:oxiri:qadam]`. Natija — yangi ro'yxat.

```python
harflar = ["a", "b", "c", "d", "e", "f"]
print(harflar[1:4])
print(harflar[:3])
print(harflar[-2:])
print(harflar[::2])
```

```output
['b', 'c', 'd']
['a', 'b', 'c']
['e', 'f']
['a', 'c', 'e']
```

Saralash va kesishni birlashtirib, masalan, eng yuqori uchta natijani olish mumkin:

```python
ballar = [78, 95, 62, 88, 100]
top3 = sorted(ballar, reverse=True)[:3]
print(top3)
```

```output
[100, 95, 88]
```

## Ro'yxatdan nusxa olish

Bu juda muhim mavzu. `b = a` deb yozilganda **yangi ro'yxat yaratilmaydi** — bitta ro'yxatga ikkinchi nom beriladi, xolos. Shuning uchun `b` o'zgarsa, `a` ham «o'zgaradi»:

```python
asl = ["non", "sut"]
boshqa_nom = asl
boshqa_nom.append("choy")
print(asl)
```

```output
['non', 'sut', 'choy']
```

Haqiqiy nusxa uchun `copy()` metodi yoki to'liq kesish `[:]` ishlatiladi:

```python
asl = ["non", "sut"]
nusxa = asl.copy()     # yoki: nusxa = asl[:]
nusxa.append("choy")
print(asl)
print(nusxa)
```

```output
['non', 'sut']
['non', 'sut', 'choy']
```

## Boshqa foydali metodlar

| Metod / amal | Nima qiladi |
|---|---|
| `a.extend(b)` | `b` ning barcha elementlarini `a` oxiriga qo'shadi |
| `a + b` | ikki ro'yxatni birlashtirib, yangi ro'yxat qaytaradi |
| `a * n` | ro'yxatni `n` marta takrorlaydi |
| `a.index(x)` | `x` qaysi indeksda turganini topadi |
| `a.count(x)` | `x` necha marta uchrashini sanaydi |
| `a.clear()` | ro'yxatni bo'shatadi |

```python
a = [1, 2, 3]
b = [4, 5]
a.extend(b)
print(a)
print(a + [6])
print([0] * 5)
print(a.index(3))
print([1, 2, 2, 3, 2].count(2))
a.clear()
print(a)
```

```output
[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5, 6]
[0, 0, 0, 0, 0]
2
3
[]
```

## Satr va ro'yxat

`split()` satrni ro'yxatga, `join()` esa ro'yxatni satrga aylantiradi. Ikkalasi birga matnni qayta ishlashda juda qo'l keladi:

```python
gap = "Python sodda va kuchli til"
sozlar = gap.split()
print(len(sozlar))
sozlar.sort()
print(", ".join(sozlar))
```

```output
5
Python, kuchli, sodda, til, va
```

## Tuple — o'zgarmas ro'yxat

**Tuple** (kortej) — ro'yxatga o'xshaydi, lekin yaratilgandan keyin uni **o'zgartirib bo'lmaydi**. U oddiy qavslar `( )` bilan yoziladi. Indeks, kesish, `len()`, `in` — hammasi ro'yxatdagidek ishlaydi.

```python
nuqta = (3, 5)
print(nuqta[0])
print(len(nuqta))
x, y = nuqta
print(f"x = {x}, y = {y}")
```

```output
3
2
x = 3, y = 5
```

`x, y = nuqta` — **yoyish** (unpacking): tuple elementlari navbat bilan o'zgaruvchilarga taqsimlanadi. Tuple'ni o'zgartirishga urinish xato beradi:

```python
hafta_kunlari = ("dushanba", "seshanba", "chorshanba")
hafta_kunlari[0] = "yakshanba"
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    hafta_kunlari[0] = "yakshanba"
    ~~~~~~~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
```

Bitta elementli tuple yozishda vergul shart — usiz qavslar oddiy matematik qavs bo'lib qoladi:

```python
a = (5)
b = (5,)
print(type(a))
print(type(b))
```

```output
<class 'int'>
<class 'tuple'>
```

!!! info "Tuple qachon kerak?"
    O'zgarmasligi kerak bo'lgan ma'lumotlar uchun: nuqta koordinatalari, rang (`(255, 165, 0)`), hafta kunlari, sozlamalar. Tuple dasturda qiymat tasodifan o'zgarib qolishidan himoya qiladi. Kerak bo'lsa, `list(t)` bilan ro'yxatga, `tuple(r)` bilan esa yana tuple'ga aylantirish mumkin.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| a = [3, 1, 2]
| print(a.sort())
- `[1, 2, 3]`
- `[3, 1, 2]`
+ `None`
- Xato chiqadi
> `sort()` ro'yxatni joyida saralaydi va `None` qaytaradi.

? Bu kod nimani chiqaradi?
| a = [1, 2, 3]
| b = a
| b.append(4)
| print(a)
- `[1, 2, 3]`
+ `[1, 2, 3, 4]`
- `[4]`
- Xato chiqadi
> `b = a` nusxa yaratmaydi: `a` va `b` — bitta ro'yxatning ikki nomi.

? Bu kod nimani chiqaradi?
| print([1, 2, 3, 4, 5][1:4])
- `[1, 2, 3, 4]`
+ `[2, 3, 4]`
- `[2, 3, 4, 5]`
- `[1, 2, 3]`

? Bu kod nimani chiqaradi?
| print(sum([2, 4, 6]) / 3)
- `4`
+ `4.0`
- `12`
- `12.0`

? Tuple'ni ro'yxatdan nima farqlaydi?
- Tuple'da faqat sonlar saqlanadi
- Tuple'dagi elementlarni indeks bilan olib bo'lmaydi
+ Tuple yaratilgandan keyin o'zgartirilmaydi
- Tuple'ning uzunligini bilib bo'lmaydi

? `sorted(ballar)` va `ballar.sort()` ning farqi nima?
+ `sorted()` yangi ro'yxat qaytaradi, `sort()` asl ro'yxatni o'zgartiradi
- `sort()` yangi ro'yxat qaytaradi, `sorted()` asl ro'yxatni o'zgartiradi
- Farqi yo'q
- `sorted()` faqat sonlarni saralaydi
```

## Mashqlar

### 1. Baholar statistikasi

`[5, 3, 4, 5, 5, 2, 4, 5, 4, 3]` baholaridan: o'sish va kamayish tartibida saralangan ro'yxatlarni, eng past va eng yuqori bahoni hamda o'rtacha bahoni (2 xona aniqlikda) chiqaring. Asl ro'yxat o'zgarmasin.

```solution
baholar = [5, 3, 4, 5, 5, 2, 4, 5, 4, 3]
print("O'sish:", sorted(baholar))
print("Kamayish:", sorted(baholar, reverse=True))
print("Eng past:", min(baholar), "Eng yuqori:", max(baholar))
print("O'rtacha:", round(sum(baholar) / len(baholar), 2))
print("Asl ro'yxat:", baholar)
```

### 2. Sovrindorlar

Olimpiada natijalaridan eng yuqori uchta ballni va eng past ikkita ballni ajratib chiqaring.

```python
ballar = [67, 92, 85, 41, 99, 73, 88]
```

```solution
ballar = [67, 92, 85, 41, 99, 73, 88]
saralangan = sorted(ballar)
print("Sovrindorlar:", saralangan[::-1][:3])
print("Eng past:", saralangan[:2])
```

### 3. To'g'ri nusxa

Haftalik dars jadvalingizdan ro'yxat tuzing va uning nusxasini oling. Nusxaga yangi fan qo'shing va birinchi fanni o'chiring. Ikkala ro'yxatni chiqarib, asl ro'yxat o'zgarmaganini tekshiring.

```solution
jadval = ["matematika", "tarix", "biologiya"]
nusxa = jadval.copy()
nusxa.append("informatika")
del nusxa[0]
print("Asl:", jadval)
print("Nusxa:", nusxa)
```

### 4. Rang

Apelsin rangi `(255, 165, 0)` tuple ko'rinishida berilgan. Uni uchta o'zgaruvchiga yoying va `Qizil: 255, Yashil: 165, Ko'k: 0` ko'rinishida chiqaring.

```solution
rang = (255, 165, 0)
qizil, yashil, kok = rang
print(f"Qizil: {qizil}, Yashil: {yashil}, Ko'k: {kok}")
```

### 5. So'zlar

Foydalanuvchi gap kiritadi. Gapda nechta so'z borligini va so'zlarni alifbo tartibida (katta-kichik harfga qaramay) ` - ` bilan ajratib chiqaring.

```solution
gap = input("Gap: ")
sozlar = gap.split()
print("So'zlar soni:", len(sozlar))
print(" - ".join(sorted(sozlar, key=str.lower)))
```

```stdin
Bugun Python darsida ro'yxatlarni o'rgandik
```
