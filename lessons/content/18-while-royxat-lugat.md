---
title: While, ro'yxatlar va lug'atlar
part: while
summary: Tsikl davomida ro'yxatni o'zgartirish, elementlarni bir ro'yxatdan boshqasiga o'tkazish, qiymatni hamma joydan o'chirish, lug'atni input bilan to'ldirish, navbat va stek
minutes: 20
---

Ro'yxat va lug'atlar `while` tsikli bilan birga juda kuchli vosita bo'ladi: ma'lumotlarni yig'ish, saqlash va qayta ishlashni tartibli bajarish mumkin. Bu darsda shunday amaliy usullarni ko'rib chiqamiz.

## Nega for emas?

`for` tsikli ro'yxat bo'ylab yurayotganda o'sha ro'yxatni o'zgartirish xavfli. Python ro'yxatdagi o'rnini indeks bilan kuzatadi, element o'chirilganda esa qolganlari surilib, ba'zilari tashlab ketiladi:

```python
sonlar = [1, 2, 3, 4, 5, 6]
for son in sonlar:
    sonlar.remove(son)
print(sonlar)
```

```output
[2, 4, 6]
```

Hammasini o'chirmoqchi edik, lekin yarmi qoldi! Tsikl davomida ro'yxatni o'zgartirish kerak bo'lsa — `while` dan foydalaning yoki yangi ro'yxat yarating.

## Bir ro'yxatdan boshqasiga o'tkazish

Masalan, ustoz uy vazifalarini tekshiryapti: tekshirilmaganlar ro'yxatidan bittadan olib, tekshirilganlar ro'yxatiga o'tkazadi. Bo'sh bo'lmagan ro'yxat `True` bo'lgani uchun `while tekshirilmagan:` — «ro'yxatda element bor ekan» degani:

```python
tekshirilmagan = ["Aziza", "Bobur", "Dilnoza"]
tekshirilgan = []
while tekshirilmagan:
    oquvchi = tekshirilmagan.pop(0)
    print(f"{oquvchi}ning uy vazifasi tekshirilmoqda...")
    tekshirilgan.append(oquvchi)
print("Tekshirilganlar:", tekshirilgan)
print("Qolganlar:", tekshirilmagan)
```

```output
Azizaning uy vazifasi tekshirilmoqda...
Boburning uy vazifasi tekshirilmoqda...
Dilnozaning uy vazifasi tekshirilmoqda...
Tekshirilganlar: ['Aziza', 'Bobur', 'Dilnoza']
Qolganlar: []
```

## Qiymatni barcha joydan o'chirish

`remove()` faqat birinchi uchragan qiymatni o'chiradi. Hammasini o'chirish uchun uni `while` ichida qiymat qolmaguncha takrorlaymiz:

```python
javoblar = ["A", "-", "C", "-", "B", "-"]
while "-" in javoblar:
    javoblar.remove("-")
print(javoblar)
```

```output
['A', 'C', 'B']
```

Xuddi shu ishni ro'yxat generatori bilan ham qilish mumkin — u keraksiz elementlarsiz **yangi** ro'yxat yaratadi: `[j for j in javoblar if j != "-"]`.

## Lug'atni foydalanuvchi bilan to'ldirish

Kichik so'rovnoma o'tkazamiz: dastur har bir ishtirokchining ismi va sevimli fanini so'raydi va natijalarni lug'atga yig'adi.

```python
sorovnoma = {}
while True:
    ism = input("Ismingiz (tugatish: q): ")
    if ism == "q":
        break
    fan = input("Sevimli faningiz: ")
    sorovnoma[ism] = fan

print("\n--- So'rovnoma natijalari ---")
for ism, fan in sorovnoma.items():
    print(f"{ism}: {fan}")
```

```stdin
Aziza
informatika
Bobur
matematika
q
```

```output
Ismingiz (tugatish: q): Aziza
Sevimli faningiz: informatika
Ismingiz (tugatish: q): Bobur
Sevimli faningiz: matematika
Ismingiz (tugatish: q): q

--- So'rovnoma natijalari ---
Aziza: informatika
Bobur: matematika
```

## Navbat: birinchi kelgan — birinchi ketadi

**Navbat** (*queue*) da elementlar oxiriga qo'shiladi (`append`), boshidan olinadi (`pop(0)`) — xuddi do'kondagi navbat kabi:

```python
navbat = ["Anvar", "Barno", "Davron"]
navbat.append("Elnora")
while navbat:
    mijoz = navbat.pop(0)
    print(f"{mijoz} qabul qilindi. Navbatda: {len(navbat)} kishi")
```

```output
Anvar qabul qilindi. Navbatda: 3 kishi
Barno qabul qilindi. Navbatda: 2 kishi
Davron qabul qilindi. Navbatda: 1 kishi
Elnora qabul qilindi. Navbatda: 0 kishi
```

## Stek: oxirgi kelgan — birinchi ketadi

**Stek** (*stack*) da elementlar oxiriga qo'shiladi va **oxiridan** olinadi (`pop()`) — xuddi bir-birining ustiga qo'yilgan likopchalar kabi. Brauzerdagi «Orqaga» tugmasi aynan shunday ishlaydi:

```python
tarix = []
for sahifa in ["bosh sahifa", "darslar", "9-dars", "test"]:
    tarix.append(sahifa)
    print("Ochildi:", sahifa)
while len(tarix) > 1:
    yopilgan = tarix.pop()
    print(f"Orqaga: {yopilgan} -> {tarix[-1]}")
```

```output
Ochildi: bosh sahifa
Ochildi: darslar
Ochildi: 9-dars
Ochildi: test
Orqaga: test -> 9-dars
Orqaga: 9-dars -> darslar
Orqaga: darslar -> bosh sahifa
```

!!! info "Katta navbatlar uchun"
    Juda uzun ro'yxatlarda `pop(0)` sekin ishlaydi, chunki qolgan barcha elementlar bir pog'ona suriladi. Bunday hollarda `collections` modulidagi `deque` ishlatiladi: uning `popleft()` metodi navbat boshidan tez oladi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| a = [1, 2, 3]
| while a:
|     a.pop()
| print(a)
+ `[]`
- `[1]`
- `[1, 2, 3]`
- Cheksiz tsikl
> Har qadamda bitta element olinadi; ro'yxat bo'shaganda shart `False` bo'ladi.

? Bu kod nimani chiqaradi?
| a = ["x", "y", "x", "x"]
| while "x" in a:
|     a.remove("x")
| print(a)
- `['y', 'x', 'x']`
+ `['y']`
- `[]`
- `['x', 'y']`

? Bu kod nimani chiqaradi?
| a = [1, 2, 3]
| print(a.pop(0), a.pop())
+ `1 3`
- `3 1`
- `1 2`
- `3 3`

? Navbatda (queue) element qayerdan olinadi?
+ Boshidan — `pop(0)`
- Oxiridan — `pop()`
- O'rtasidan
- Tasodifiy joydan

? Ro'yxat bo'ylab `for` yurganda undan elementlarni o'chirish nega xavfli?
- Python bunga umuman ruxsat bermaydi
+ Elementlar surilib, ba'zilari tekshirilmay qolib ketadi
- Ro'yxat tuple'ga aylanib qoladi
- Tsikl doim cheksiz bo'lib qoladi
```

## Mashqlar

### 1. Buyurtmalar

Oshxonaga buyurtmalar ro'yxati keldi: `["palov", "manti", "lag'mon", "somsa"]`. Oshpaz ularni navbat bilan tayyorlaydi: har birini ro'yxatdan olib, `... tayyor!` deb yozadi va `tayyor` ro'yxatiga qo'shadi. Oxirida tayyor taomlar ro'yxatini chiqaring.

```solution
buyurtmalar = ["palov", "manti", "lag'mon", "somsa"]
tayyor = []
while buyurtmalar:
    taom = buyurtmalar.pop(0)
    print(f"{taom.title()} tayyor!")
    tayyor.append(taom)
print("Tayyor taomlar:", tayyor)
```

### 2. Bo'sh javoblar

Test javoblari ro'yxatida bo'sh satrlar (`""`) bor — o'quvchi ba'zi savollarga javob bermagan. Avval nechta savol javobsiz qolganini sanang, so'ng `while` bilan barcha bo'sh satrlarni o'chiring.

```python
javoblar = ["A", "", "C", "D", "", "B", ""]
```

```solution
javoblar = ["A", "", "C", "D", "", "B", ""]
print("Javobsiz:", javoblar.count(""))
while "" in javoblar:
    javoblar.remove("")
print(javoblar)
```

### 3. Sevimli rang

Ishtirokchilardan ismi va sevimli rangini `tamom` deb yozilmaguncha so'rang. Oxirida har bir kishining javobini va har bir rangni nechta kishi tanlaganini chiqaring.

```solution
javoblar = {}
while True:
    ism = input("Ism (tugatish: tamom): ")
    if ism == "tamom":
        break
    javoblar[ism] = input("Sevimli rang: ").lower()

sanoq = {}
for ism, rang in javoblar.items():
    print(f"{ism}: {rang}")
    sanoq[rang] = sanoq.get(rang, 0) + 1
print(sanoq)
```

```stdin
Aziza
ko'k
Bobur
yashil
Dilnoza
Ko'k
tamom
```

### 4. Matn muharriri

Foydalanuvchi so'zlarni birma-bir kiritadi. `ortga` buyrug'i oxirgi qo'shilgan so'zni o'chiradi (agar so'z bo'lsa), `tamom` esa dasturni tugatadi. Oxirida hosil bo'lgan matnni chiqaring. Stekdan foydalaning.

```solution
sozlar = []
while True:
    soz = input("> ")
    if soz == "tamom":
        break
    elif soz == "ortga":
        if sozlar:
            sozlar.pop()
    else:
        sozlar.append(soz)
print(" ".join(sozlar))
```

```stdin
Men
Python
yomon
ortga
yaxshi
ko'raman
tamom
```
