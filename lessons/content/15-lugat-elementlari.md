---
title: Lug'at elementlari bilan ishlash
part: lugat
summary: items(), keys() va values() orqali aylanish, saralash, sanash, update(), lug'at generatori va to'plamlar (set)
minutes: 22
---

Lug'at yaratish va undagi qiymatlarni o'zgartirishni o'rgandik. Endi lug'atdagi barcha juftliklar bo'ylab tsikl bilan yurishni, ularni saralash va sanashni o'rganamiz. Dars oxirida takrorlanmas qiymatlar to'plami — **set** bilan tanishamiz.

## Juftliklar bo'ylab: items()

`items()` metodi lug'atdagi barcha kalit-qiymat juftliklarini beradi. `for` da ikkita o'zgaruvchi ishlatiladi — biri kalit, biri qiymat uchun:

```python
baholar = {"Aziza": 5, "Bobur": 4, "Dilnoza": 5, "Jasur": 3}
for ism, baho in baholar.items():
    print(f"{ism}: {baho}")
```

```output
Aziza: 5
Bobur: 4
Dilnoza: 5
Jasur: 3
```

O'zgaruvchilar nomini o'zingiz tanlaysiz: `for kalit, qiymat in ...` yoki, yaxshisi, ma'nosiga qarab — `for ism, baho in ...`.

## Faqat kalitlar: keys()

`keys()` faqat kalitlarni beradi. Lug'at bo'ylab oddiy `for` ham aynan kalitlar bo'ylab yuradi, shuning uchun `keys()` ni ko'pincha yozishmaydi:

```python
baholar = {"Aziza": 5, "Bobur": 4, "Dilnoza": 5, "Jasur": 3}
for ism in baholar:
    print(ism.upper())
print(list(baholar.keys()))
```

```output
AZIZA
BOBUR
DILNOZA
JASUR
['Aziza', 'Bobur', 'Dilnoza', 'Jasur']
```

## Faqat qiymatlar: values()

`values()` faqat qiymatlarni beradi. Ular bilan `sum()`, `max()`, `min()` kabi funksiyalar ishlaydi:

```python
baholar = {"Aziza": 5, "Bobur": 4, "Dilnoza": 5, "Jasur": 3}
print(sum(baholar.values()))
print(max(baholar.values()))
print(round(sum(baholar.values()) / len(baholar), 2))
```

```output
17
5
4.25
```

## Tartib va saralash

Lug'at juftliklarni **qo'shilgan tartibda** saqlaydi. Boshqa tartib kerak bo'lsa, `sorted()` ishlatiladi. Lug'atga qo'llanganda u saralangan **kalitlar ro'yxatini** qaytaradi:

```python
baholar = {"Jasur": 3, "Aziza": 5, "Dilnoza": 5, "Bobur": 4}
for ism in sorted(baholar):
    print(ism, baholar[ism])
```

```output
Aziza 5
Bobur 4
Dilnoza 5
Jasur 3
```

Qiymat bo'yicha saralash uchun `key=baholar.get` beriladi — shunda Python kalitlarni ularning qiymatiga qarab taqqoslaydi. `max()` bilan ham shunday: eng yuqori bahoga ega o'quvchini topish mumkin.

```python
baholar = {"Jasur": 3, "Aziza": 5, "Dilnoza": 5, "Bobur": 4}
for ism in sorted(baholar, key=baholar.get, reverse=True):
    print(ism, baholar[ism])
print("Birinchi a'lochi:", max(baholar, key=baholar.get))
```

```output
Aziza 5
Dilnoza 5
Bobur 4
Jasur 3
Birinchi a'lochi: Aziza
```

## Sanash

Lug'atlarning eng foydali qo'llanilishlaridan biri — nimanidir **sanash**. Har bir so'z matnda necha marta uchraganini hisoblaymiz:

```python
matn = "olma nok olma uzum nok olma"
sanoq = {}
for soz in matn.split():
    sanoq[soz] = sanoq.get(soz, 0) + 1
print(sanoq)
```

```output
{'olma': 3, 'nok': 2, 'uzum': 1}
```

Bu yerda `get(soz, 0)` juda qo'l keldi: so'z birinchi marta uchraganda lug'atda hali yo'q, shuning uchun `0` olinadi va unga `1` qo'shiladi.

## Lug'atlarni birlashtirish: update()

`update()` boshqa lug'atdagi juftliklarni qo'shadi. Bir xil kalit bo'lsa, qiymat yangilanadi:

```python
narxlar = {"non": 4000, "sut": 12000}
yangi = {"sut": 13000, "choy": 25000}
narxlar.update(yangi)
print(narxlar)
```

```output
{'non': 4000, 'sut': 13000, 'choy': 25000}
```

Ikki lug'atdan yangi, uchinchisini yasash uchun `|` amali ishlatiladi: `a | b`.

## Lug'at generatori

Ro'yxat generatori kabi, lug'atni ham bitta qatorda yasash mumkin:

```python
kvadratlar = {son: son ** 2 for son in range(1, 6)}
print(kvadratlar)

baholar = {"Aziza": 5, "Bobur": 4, "Dilnoza": 5, "Jasur": 3}
alochilar = {ism: baho for ism, baho in baholar.items() if baho == 5}
print(alochilar)
```

```output
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
{'Aziza': 5, 'Dilnoza': 5}
```

## To'plam (set)

**To'plam** (`set`) — faqat **takrorlanmas** qiymatlardan iborat kolleksiya. U ham jingalak qavslarda yoziladi, lekin juftliklarsiz. Takrorlangan qiymatlar avtomatik olib tashlanadi:

```python
ranglar = {"qizil", "yashil", "qizil", "ko'k"}
print(len(ranglar))
print("yashil" in ranglar)

sonlar = [3, 1, 3, 2, 1, 3]
noyob = set(sonlar)
print(sorted(noyob))
```

```output
3
True
[1, 2, 3]
```

!!! warning "To'plamda tartib yo'q"
    To'plam elementlarni ma'lum tartibda saqlamaydi va indeks bilan olib bo'lmaydi. Uni chiqarishda elementlar har safar boshqacha tartibda chiqishi mumkin — shuning uchun yuqorida `sorted()` ishlatdik. Bo'sh to'plam `set()` deb yoziladi: `{}` — bu bo'sh **lug'at**.

Element qo'shish — `add()`, o'chirish — `discard()` (element bo'lmasa ham xato bermaydi):

```python
mevalar = {"olma", "nok"}
mevalar.add("uzum")
mevalar.add("olma")
mevalar.discard("nok")
print(sorted(mevalar))
```

```output
['olma', 'uzum']
```

To'plamlarning asosiy kuchi — matematikadagi to'plamlar amallari:

```python
fizika = {"Aziza", "Bobur", "Jasur"}
matematika = {"Bobur", "Dilnoza", "Jasur"}
print(sorted(fizika | matematika))
print(sorted(fizika & matematika))
print(sorted(fizika - matematika))
```

```output
['Aziza', 'Bobur', 'Dilnoza', 'Jasur']
['Bobur', 'Jasur']
['Aziza']
```

- `a | b` — **birlashma**: hech bo'lmaganda bitta to'garakka qatnashadiganlar;
- `a & b` — **kesishma**: ikkalasiga ham qatnashadiganlar;
- `a - b` — **ayirma**: fizikaga qatnashadigan, lekin matematikaga qatnashmaydiganlar.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| d = {"a": 1, "b": 2}
| for x in d:
|     print(x)
+ `a` va `b`
- `1` va `2`
- `a 1` va `b 2`
- Xato chiqadi
> Lug'at bo'ylab `for` kalitlarni beradi.

? Bu kod nimani chiqaradi?
| d = {"x": 1, "y": 2}
| print(sum(d.values()))
- `xy`
+ `3`
- `2`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| print(len(set([1, 1, 2, 2, 2])))
- `5`
+ `2`
- `3`
- `1`

? Bu kod nimani chiqaradi?
| s = {}
| for h in "aba":
|     s[h] = s.get(h, 0) + 1
| print(s)
- `{'a': 1, 'b': 1}`
+ `{'a': 2, 'b': 1}`
- `{'aba': 1}`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| print(sorted({1, 2} & {2, 3}))
- `[1, 2, 3]`
+ `[2]`
- `[1, 3]`
- `[]`
> `&` — kesishma: ikkala to'plamda ham bor elementlar.

? `type({})` nimani qaytaradi?
+ `<class 'dict'>`
- `<class 'set'>`
- `<class 'list'>`
- `<class 'tuple'>`
> Bo'sh jingalak qavslar — bo'sh lug'at. Bo'sh to'plam `set()` deb yoziladi.
```

## Mashqlar

### 1. Jurnal

`{"Aziza": 92, "Bobur": 78, "Dilnoza": 85, "Jasur": 64}` ballaridan: har bir o'quvchi va uning ballini, o'rtacha ballni va eng yuqori ball olgan o'quvchini chiqaring.

```solution
ballar = {"Aziza": 92, "Bobur": 78, "Dilnoza": 85, "Jasur": 64}
for ism, ball in ballar.items():
    print(f"{ism}: {ball}")
print("O'rtacha:", sum(ballar.values()) / len(ballar))
eng_yaxshi = max(ballar, key=ballar.get)
print("Eng yuqori ball:", eng_yaxshi, ballar[eng_yaxshi])
```

### 2. So'zlar chastotasi

Foydalanuvchi gap kiritadi. Har bir so'z necha marta uchraganini alifbo tartibida chiqaring. Katta-kichik harf farqlanmasin.

```solution
gap = input("Gap: ").lower()
sanoq = {}
for soz in gap.split():
    sanoq[soz] = sanoq.get(soz, 0) + 1
for soz in sorted(sanoq):
    print(soz, "—", sanoq[soz])
```

```stdin
Men kitob o'qiyman va men kitobni yaxshi ko'raman Men
```

### 3. Noyob harflar

Kiritilgan so'zda qaysi harflar ishlatilganini (takrorlarsiz, alifbo tartibida) va ularning sonini chiqaring: `assalomu` → `almosu`, 6 ta.

```solution
soz = input("So'z: ")
harflar = sorted(set(soz))
print("".join(harflar))
print(len(harflar), "ta")
```

```stdin
assalomu
```

### 4. Narxlar

Ikki do'konning narxlari berilgan. Ikkinchi do'kondagi narxlar yangiroq. `update()` bilan ularni birlashtiring va har bir mahsulotni `non — 4 000 so'm` ko'rinishida (minglar bo'sh joy bilan ajratilgan holda) chiqaring.

```python
dokon1 = {"non": 4000, "sut": 12000, "guruch": 18000}
dokon2 = {"sut": 13000, "shakar": 14000}
```

```solution
dokon1 = {"non": 4000, "sut": 12000, "guruch": 18000}
dokon2 = {"sut": 13000, "shakar": 14000}
dokon1.update(dokon2)
for nomi, narx in dokon1.items():
    print(f"{nomi} — {narx:,} so'm".replace(",", " "))
```

### 5. Teskari lug'at

`{"olma": "apple", "kitob": "book", "maktab": "school"}` o'zbekcha-inglizcha lug'atidan lug'at generatori yordamida inglizcha-o'zbekcha lug'at yasang.

```solution
uz_en = {"olma": "apple", "kitob": "book", "maktab": "school"}
en_uz = {en: uz for uz, en in uz_en.items()}
print(en_uz)
```
