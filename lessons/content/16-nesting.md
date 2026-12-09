---
title: Ichma-ich ma'lumotlar (nesting)
part: lugat
summary: Lug'atlar ro'yxati, lug'at ichida ro'yxat, lug'at ichida lug'at, ro'yxatlar ichida ro'yxat va ular bilan ishlash
minutes: 24
---

Haqiqiy dasturlardagi ma'lumotlar ko'pincha murakkab bo'ladi: sinfda ko'p o'quvchi bor, har bir o'quvchining esa ismi, baholari, to'garaklari bor. Bunday ma'lumotlarni saqlash uchun ro'yxat va lug'atlar bir-birining ichiga joylashtiriladi. Bu **nesting** (ichma-ich joylashtirish) deyiladi.

## Lug'atlar ro'yxati

Har bir o'quvchi — lug'at, butun sinf esa shu lug'atlardan iborat ro'yxat:

```python
oquvchilar = [
    {"ism": "Aziza", "sinf": "7-A", "ball": 92},
    {"ism": "Bobur", "sinf": "7-B", "ball": 78},
    {"ism": "Dilnoza", "sinf": "7-A", "ball": 85},
]
for oquvchi in oquvchilar:
    print(f"{oquvchi['ism']} ({oquvchi['sinf']}) — {oquvchi['ball']} ball")
print(oquvchilar[1]["ism"])
```

```output
Aziza (7-A) — 92 ball
Bobur (7-B) — 78 ball
Dilnoza (7-A) — 85 ball
Bobur
```

`oquvchilar[1]["ism"]` ni chapdan o'ngga o'qing: ro'yxatning 1-elementini ol (bu lug'at), undan `"ism"` kalitining qiymatini ol.

Shart bilan kerakli elementlarni ajratib olish ham oson:

```python
oquvchilar = [
    {"ism": "Aziza", "sinf": "7-A", "ball": 92},
    {"ism": "Bobur", "sinf": "7-B", "ball": 78},
    {"ism": "Dilnoza", "sinf": "7-A", "ball": 85},
]
a_sinf = [o["ism"] for o in oquvchilar if o["sinf"] == "7-A"]
print(a_sinf)
eng_yaxshi = max(oquvchilar, key=lambda o: o["ball"])
print(eng_yaxshi["ism"])
```

```output
['Aziza', 'Dilnoza']
Aziza
```

`key=lambda o: o["ball"]` — `max()` ga lug'atlarni qanday taqqoslashni aytadi: «har bir `o` uchun uning `ball` qiymatiga qara». `lambda` — bir qatorli kichik funksiya; funksiyalar bilan keyingi bo'limda batafsil tanishamiz.

## Tsikl yordamida yaratish

Ko'p bir xil tuzilmali ma'lumotni tsikl bilan yaratib, keyin ayrimlarini o'zgartirish mumkin:

```python
robotlar = []
for raqam in range(1, 6):
    robot = {"nom": f"Robot-{raqam}", "rang": "kulrang", "quvvat": 100}
    robotlar.append(robot)

for robot in robotlar[:2]:
    robot["rang"] = "oltin"
    robot["quvvat"] = 150

for robot in robotlar:
    print(robot)
print("Jami robotlar:", len(robotlar))
```

```output
{'nom': 'Robot-1', 'rang': 'oltin', 'quvvat': 150}
{'nom': 'Robot-2', 'rang': 'oltin', 'quvvat': 150}
{'nom': 'Robot-3', 'rang': 'kulrang', 'quvvat': 100}
{'nom': 'Robot-4', 'rang': 'kulrang', 'quvvat': 100}
{'nom': 'Robot-5', 'rang': 'kulrang', 'quvvat': 100}
Jami robotlar: 5
```

## Lug'at ichida ro'yxat

Bitta kalitga bir nechta qiymat mos kelsa, qiymat sifatida ro'yxat saqlanadi:

```python
oquvchi = {
    "ism": "Aziza",
    "togaraklar": ["shaxmat", "robototexnika", "futbol"],
}
print(f"{oquvchi['ism']} quyidagi to'garaklarga qatnashadi:")
for togarak in oquvchi["togaraklar"]:
    print("-", togarak)
```

```output
Aziza quyidagi to'garaklarga qatnashadi:
- shaxmat
- robototexnika
- futbol
```

Har bir kalitning qiymati ro'yxat bo'lgan lug'at:

```python
sevimli_taomlar = {
    "Aziza": ["palov", "manti"],
    "Bobur": ["shashlik"],
    "Dilnoza": ["lag'mon", "somsa", "chuchvara"],
}
for ism, taomlar in sevimli_taomlar.items():
    print(f"{ism}: {', '.join(taomlar)}")
```

```output
Aziza: palov, manti
Bobur: shashlik
Dilnoza: lag'mon, somsa, chuchvara
```

## Lug'at ichida lug'at

Masalan, saytdagi foydalanuvchilar: kalit — login, qiymat — foydalanuvchi haqidagi lug'at:

```python
foydalanuvchilar = {
    "aziza_k": {"ism": "Aziza", "shahar": "Toshkent", "yosh": 13},
    "bobur07": {"ism": "Bobur", "shahar": "Namangan", "yosh": 14},
}
for login, malumot in foydalanuvchilar.items():
    print(f"{login}: {malumot['ism']}, {malumot['yosh']} yosh, {malumot['shahar']}")
print(foydalanuvchilar["bobur07"]["shahar"])
```

```output
aziza_k: Aziza, 13 yosh, Toshkent
bobur07: Bobur, 14 yosh, Namangan
Namangan
```

!!! tip "Bir xil tuzilma"
    Ichki lug'atlar bir xil kalitlarga ega bo'lsa, ular bilan tsiklda ishlash ancha oson. Bir foydalanuvchida `"shahar"`, boshqasida `"manzil"` deb yozilsa, kod chalkashib ketadi.

## Ro'yxat ichida ro'yxat

Jadval, o'yin taxtasi yoki matritsa — ro'yxatlar ro'yxati sifatida saqlanadi. Birinchi indeks — qator, ikkinchisi — ustun:

```python
jadval = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(jadval[1])
print(jadval[1][2])
for qator in jadval:
    for son in qator:
        print(son, end=" ")
    print()
```

```output
[4, 5, 6]
6
1 2 3
4 5 6
7 8 9
```

Har bir qator yig'indisini hisoblash ham oson:

```python
jadval = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for qator in jadval:
    print(qator, "->", sum(qator))
```

```output
[1, 2, 3] -> 6
[4, 5, 6] -> 15
[7, 8, 9] -> 24
```

## Chiroyli chiqarish: pprint

Murakkab tuzilma bitta qatorda chiqsa, o'qish qiyin. `pprint` (*pretty print*) moduli uni qatorlarga bo'lib, tartibli chiqaradi:

```python
from pprint import pprint

maktab = {
    "nomi": "12-maktab",
    "sinflar": {"7-A": ["Aziza", "Dilnoza"], "7-B": ["Bobur", "Jasur", "Kamola"]},
    "togaraklar": ["shaxmat", "robototexnika", "futbol", "rassomlik"],
}
pprint(maktab)
```

```output
{'nomi': '12-maktab',
 'sinflar': {'7-A': ['Aziza', 'Dilnoza'], '7-B': ['Bobur', 'Jasur', 'Kamola']},
 'togaraklar': ['shaxmat', 'robototexnika', 'futbol', 'rassomlik']}
```

## Amaliy misol: mini viktorina

Ichma-ich tuzilma bilan kichik test dasturini yozamiz. Savollar — lug'atlar ro'yxati:

```python
savollar = [
    {"savol": "5 * 6 = ?", "javob": "30"},
    {"savol": "O'zbekiston poytaxti?", "javob": "toshkent"},
    {"savol": "Ro'yxat qaysi qavsda yoziladi: ( yoki [ ?", "javob": "["},
]
togri = 0
for i, s in enumerate(savollar, 1):
    javob = input(f"{i}. {s['savol']} ")
    if javob.strip().lower() == s["javob"]:
        print("   To'g'ri!")
        togri += 1
    else:
        print(f"   Xato. To'g'ri javob: {s['javob']}")
print(f"Natija: {togri}/{len(savollar)}")
```

```stdin
30
Toshkent
(
```

```output
1. 5 * 6 = ? 30
   To'g'ri!
2. O'zbekiston poytaxti? Toshkent
   To'g'ri!
3. Ro'yxat qaysi qavsda yoziladi: ( yoki [ ? (
   Xato. To'g'ri javob: [
Natija: 2/3
```

Yangi savol qo'shish uchun kodni o'zgartirish shart emas — ro'yxatga yana bitta lug'at qo'shish kifoya. Ma'lumot va uni qayta ishlaydigan kodni shunday ajratish — yaxshi dasturlashning muhim tamoyili.

!!! warning "Haddan tashqari chuqurlashmang"
    Uch-to'rt darajadan chuqur ichma-ich tuzilmalar bilan ishlash qiyinlashadi: `maktab["sinflar"]["7-A"][0]["baholar"][2]` kabi yozuvlarda adashish oson. Tuzilma juda murakkablashsa, uni soddalashtirish yo'lini qidiring.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| d = {"a": [10, 20, 30]}
| print(d["a"][1])
- `10`
+ `20`
- `[10, 20, 30]`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| royxat = [{"x": 1}, {"x": 5}]
| print(royxat[1]["x"])
- `1`
+ `5`
- `{'x': 5}`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| m = [[1, 2], [3, 4]]
| print(m[1][0])
- `1`
- `2`
+ `3`
- `4`
> `m[1]` — ikkinchi qator `[3, 4]`, uning 0-elementi — `3`.

? Bu kod nimani chiqaradi?
| u = {"ali": {"yosh": 13, "sinf": "7-A"}}
| print(u["ali"]["sinf"])
- `ali`
- `13`
+ `7-A`
- `{'yosh': 13, 'sinf': '7-A'}`

? Bu kod nimani chiqaradi?
| print(len([[1, 2], [3, 4, 5]]))
+ `2`
- `5`
- `3`
- `[2, 3]`
> Tashqi ro'yxatda 2 ta element bor — ikkalasi ham ro'yxat.

? Har bir o'quvchining baholari ro'yxatini saqlash uchun qaysi tuzilma qulay?
- Bitta uzun ro'yxat
+ Lug'at: kalit — o'quvchi ismi, qiymat — baholar ro'yxati
- To'plam (set)
- Tuple
```

## Mashqlar

### 1. Uy hayvonlari

Uchta uy hayvoni haqida lug'at tuzing (nomi, turi, egasi) va ularni ro'yxatga joylang. Har biri haqida bitta gap chiqaring: `Momiq — mushuk, egasi: Aziza`.

```solution
hayvonlar = [
    {"nomi": "Momiq", "turi": "mushuk", "egasi": "Aziza"},
    {"nomi": "Bars", "turi": "it", "egasi": "Bobur"},
    {"nomi": "Qizg'ish", "turi": "to'tiqush", "egasi": "Dilnoza"},
]
for h in hayvonlar:
    print(f"{h['nomi']} — {h['turi']}, egasi: {h['egasi']}")
```

### 2. Sevimli joylar

Uch kishining sevimli joylarini lug'atga yozing (har biriga 1–3 ta joy). Har bir kishining ismi va joylarini chiroyli ko'rinishda chiqaring.

```solution
joylar = {
    "Aziza": ["Registon", "Chorvoq"],
    "Bobur": ["Ichan qal'a"],
    "Dilnoza": ["Minorai Kalon", "Shohimardon", "Zomin"],
}
for ism, royxat in joylar.items():
    print(f"{ism}ning sevimli joylari:")
    for joy in royxat:
        print("  -", joy)
```

### 3. Shaharlar

Uchta shahar nomini kalit qilib, har biri uchun lug'at yarating: qaysi viloyatda joylashgani va mashhur obidasi. Ma'lumotlarni chiqaring.

```solution
shaharlar = {
    "Samarqand": {"viloyat": "Samarqand viloyati", "obida": "Registon"},
    "Buxoro": {"viloyat": "Buxoro viloyati", "obida": "Minorai Kalon"},
    "Xiva": {"viloyat": "Xorazm viloyati", "obida": "Ichan qal'a"},
}
for shahar, info in shaharlar.items():
    print(f"{shahar} ({info['viloyat']}) — {info['obida']}")
```

### 4. Sinf jurnali

Har bir o'quvchining baholari ro'yxati berilgan. Har bir o'quvchi uchun o'rtacha bahoni (1 xona aniqlikda) va eng yuqori o'rtacha bahoga ega o'quvchini chiqaring.

```python
jurnal = {
    "Aziza": [5, 5, 4, 5],
    "Bobur": [4, 3, 4, 4],
    "Dilnoza": [5, 4, 5, 5],
}
```

```solution
jurnal = {
    "Aziza": [5, 5, 4, 5],
    "Bobur": [4, 3, 4, 4],
    "Dilnoza": [5, 4, 5, 5],
}
ortachalar = {}
for ism, baholar in jurnal.items():
    ortachalar[ism] = sum(baholar) / len(baholar)
    print(f"{ism}: {ortachalar[ism]:.1f}")
eng_yaxshi = max(ortachalar, key=ortachalar.get)
print("Eng yuqori o'rtacha:", eng_yaxshi)
```

### 5. X-O taxtasi

«X va O» o'yini taxtasi ro'yxatlar ro'yxati ko'rinishida berilgan. Uni quyidagicha chiqaring. Keyin markaziy katakka `X` qo'yib, taxtani qayta chiqaring.

```output
X | O | .
. | . | O
X | . | .
```

```solution
taxta = [
    ["X", "O", "."],
    [".", ".", "O"],
    ["X", ".", "."],
]
for qator in taxta:
    print(" | ".join(qator))

taxta[1][1] = "X"
print()
for qator in taxta:
    print(" | ".join(qator))
```
