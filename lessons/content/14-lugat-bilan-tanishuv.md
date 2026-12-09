---
title: Lug'at (dictionary) bilan tanishuv
part: lugat
summary: Kalit va qiymat juftliklari, qiymatni olish, qo'shish, o'zgartirish, o'chirish, get() metodi va kalitlar haqidagi qoidalar
minutes: 18
---

Ro'yxatda elementlarga tartib raqami (indeks) orqali murojaat qilinadi. Lekin ko'pincha ma'lumotni **nomi** bilan topish qulayroq: o'quvchining *ismi*, *yoshi*, *sinfi*. Buning uchun Python'da **lug'at** (`dict`, *dictionary*) bor.

## Lug'at nima?

Oddiy lug'atni eslang: har bir so'zga uning ma'nosi mos keladi. Python lug'ati ham shunday: har bir **kalit**ga (`key`) bitta **qiymat** (`value`) mos keladi. Lug'at jingalak qavslar `{ }` ichida yoziladi, kalit va qiymat orasiga ikki nuqta qo'yiladi:

```python
oquvchi = {"ism": "Aziza", "yosh": 13, "sinf": "7-A"}
print(oquvchi)
print(oquvchi["ism"])
print(oquvchi["yosh"])
```

```output
{'ism': 'Aziza', 'yosh': 13, 'sinf': '7-A'}
Aziza
13
```

| Kalit | Qiymat |
|---|---|
| `"ism"` | `"Aziza"` |
| `"yosh"` | `13` |
| `"sinf"` | `"7-A"` |

Qiymatni olish uchun kvadrat qavsda indeks emas, **kalit** yoziladi: `oquvchi["ism"]`. Uni boshqa qiymatlar kabi ishlatish mumkin:

```python
oquvchi = {"ism": "Aziza", "yosh": 13, "sinf": "7-A"}
print(f"{oquvchi['ism']} {oquvchi['sinf']} sinfda o'qiydi.")
print("Besh yildan keyin:", oquvchi["yosh"] + 5)
```

```output
Aziza 7-A sinfda o'qiydi.
Besh yildan keyin: 18
```

!!! note "Qo'shtirnoqlarga e'tibor bering"
    f-string qo'shaloq qo'shtirnoqda bo'lsa, uning ichidagi kalitni yakka qo'shtirnoqda yozing: `f"{oquvchi['ism']}"`. Shunda Python qaysi qo'shtirnoq qayerda tugashini adashtirmaydi.

## Yangi juftlik qo'shish

Lug'atga yangi kalit-qiymat juftligini qo'shish uchun unga shunchaki qiymat beriladi:

```python
oquvchi = {"ism": "Aziza", "yosh": 13}
oquvchi["sinf"] = "7-A"
oquvchi["sevimli_fan"] = "informatika"
print(oquvchi)
```

```output
{'ism': 'Aziza', 'yosh': 13, 'sinf': '7-A', 'sevimli_fan': 'informatika'}
```

Ko'pincha bo'sh lug'atdan boshlab, uni asta-sekin to'ldirib boriladi:

```python
tarjima = {}
tarjima["apple"] = "olma"
tarjima["book"] = "kitob"
tarjima["school"] = "maktab"
print(tarjima)
print(len(tarjima))
```

```output
{'apple': 'olma', 'book': 'kitob', 'school': 'maktab'}
3
```

`len()` lug'atdagi juftliklar sonini beradi.

## Qiymatni o'zgartirish

Mavjud kalitga yangi qiymat bersangiz, eski qiymat almashtiriladi:

```python
oyinchi = {"nom": "Burgut", "daraja": 1, "ochko": 0}
oyinchi["ochko"] += 150
oyinchi["daraja"] = 2
print(oyinchi)
```

```output
{'nom': 'Burgut', 'daraja': 2, 'ochko': 150}
```

## Juftlikni o'chirish

`del` juftlikni butunlay o'chiradi, `pop()` esa o'chirib, qiymatni qaytaradi:

```python
mahsulot = {"nomi": "daftar", "narx": 4500, "rang": "ko'k", "eski_narx": 5000}
del mahsulot["eski_narx"]
rang = mahsulot.pop("rang")
print(rang)
print(mahsulot)
```

```output
ko'k
{'nomi': 'daftar', 'narx': 4500}
```

## Mavjud bo'lmagan kalit va get()

Lug'atda yo'q kalitga murojaat qilinsa, `KeyError` chiqadi:

```python
oquvchi = {"ism": "Aziza", "yosh": 13}
print(oquvchi["telefon"])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(oquvchi["telefon"])
          ~~~~~~~^^^^^^^^^^^
KeyError: 'telefon'
```

Kalit bo'lmasligi mumkin bo'lgan hollarda `get()` metodi ishlatiladi. Kalit topilmasa, u xato bermaydi: `None` (hech narsa) yoki siz bergan **standart qiymat**ni qaytaradi:

```python
oquvchi = {"ism": "Aziza", "yosh": 13}
print(oquvchi.get("telefon"))
print(oquvchi.get("telefon", "ko'rsatilmagan"))
print(oquvchi.get("ism", "noma'lum"))
```

```output
None
ko'rsatilmagan
Aziza
```

## Kalit bormi? — in

`in` lug'atda bunday **kalit** bor-yo'qligini tekshiradi (qiymatlarni emas!):

```python
narxlar = {"non": 4000, "sut": 12000}
print("non" in narxlar)
print("choy" in narxlar)
print(4000 in narxlar)
```

```output
True
False
False
```

```python
narxlar = {"non": 4000, "sut": 12000}
mahsulot = input("Mahsulot: ")
if mahsulot in narxlar:
    print(f"{mahsulot} narxi: {narxlar[mahsulot]} so'm")
else:
    print("Bunday mahsulot yo'q")
```

```stdin
sut
```

```output
Mahsulot: sut
sut narxi: 12000 so'm
```

## Kalitlar haqida qoidalar

**Kalitlar takrorlanmaydi.** Bir xil kalit ikki marta yozilsa, oxirgi qiymat qoladi:

```python
d = {"a": 1, "b": 2, "a": 3}
print(d)
```

```output
{'a': 3, 'b': 2}
```

**Kalit o'zgarmas turda bo'lishi kerak**: satr, son, tuple. Ro'yxat kalit bo'la olmaydi. Qiymat esa istalgan turda bo'lishi mumkin — hatto boshqa ro'yxat yoki lug'at ham.

```python
xonalar = {101: "informatika", 205: "kimyo"}
print(xonalar[205])
xarita = {(0, 0): "markaz", (1, 2): "xazina"}
print(xarita[(1, 2)])
```

```output
kimyo
xazina
```

## Uzun lug'atlarni yozish

Juftliklar ko'p bo'lsa, ularni alohida qatorlarga yozish o'qishni osonlashtiradi. Oxirgi juftlikdan keyin ham vergul qo'yish mumkin — keyin yangi qator qo'shish qulay bo'ladi:

```python
sozlamalar = {
    "til": "o'zbek",
    "mavzu": "tungi",
    "ovoz": True,
    "shrift_olchami": 16,
}
print(sozlamalar["mavzu"])
```

```output
tungi
```

!!! tip "Ro'yxat yoki lug'at?"
    Bir xil turdagi narsalar **tartibi** muhim bo'lsa — ro'yxat (`["Aziza", "Bobur", "Dilnoza"]`). Bitta narsa haqidagi **turli ma'lumotlar** nomi bilan saqlansa — lug'at (`{"ism": "Aziza", "yosh": 13}`).

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| d = {"a": 1, "b": 2}
| print(d["b"])
- `1`
+ `2`
- `b`
- `{'b': 2}`

? Bu kod nimani chiqaradi?
| d = {"a": 1}
| print(d.get("c", 0))
- `None`
+ `0`
- `1`
- `KeyError` xatosi
> `c` kaliti yo'q, shuning uchun `get()` standart qiymat — `0` ni qaytardi.

? Bu kod nimani chiqaradi?
| d = {"x": 1}
| d["y"] = 2
| print(len(d))
- `1`
+ `2`
- `3`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| print({"x": 1, "x": 2})
- `{'x': 1, 'x': 2}`
- `{'x': 1}`
+ `{'x': 2}`
- Xato chiqadi
> Kalitlar takrorlanmaydi — oxirgi qiymat qoladi.

? Bu kod nimani chiqaradi?
| print(1 in {"a": 1})
- `True`
+ `False`
- `1`
- Xato chiqadi
> `in` faqat kalitlarni tekshiradi, `1` esa qiymat.

? Quyidagilardan qaysi biri lug'at **kaliti** bo'la olmaydi?
- `"ism"`
- `42`
- `(1, 2)`
+ `[1, 2]`
> Ro'yxat o'zgaruvchan tur, shuning uchun kalit bo'la olmaydi.
```

## Mashqlar

### 1. Do'stim haqida

Do'stingiz haqidagi ma'lumotlarni lug'atga yozing: ism, familiya, yosh, shahar. So'ng ular yordamida bitta gap chiqaring.

```solution
dost = {"ism": "Jasur", "familiya": "Rahimov", "yosh": 14, "shahar": "Andijon"}
print(f"{dost['ism']} {dost['familiya']} {dost['yosh']} yoshda, {dost['shahar']}da yashaydi.")
```

### 2. Tarjimon

5 ta inglizcha so'z va ularning tarjimasidan lug'at tuzing. Foydalanuvchi so'z kiritadi — dastur tarjimasini chiqaradi, so'z lug'atda bo'lmasa `Bu so'z lug'atda yo'q` deydi. `get()` dan foydalaning.

```python
tarjima = {"apple": "olma", "book": "kitob"}
```

```stdin
book
```

```solution
tarjima = {
    "apple": "olma",
    "book": "kitob",
    "school": "maktab",
    "friend": "do'st",
    "water": "suv",
}
soz = input("Inglizcha so'z: ").strip().lower()
print(tarjima.get(soz, "Bu so'z lug'atda yo'q"))
```

```stdin
Friend
```

### 3. Do'kon

`{"non": 4000, "sut": 12000, "tuxum": 1500}` narxlar lug'ati berilgan. Sut 13 000 so'mga qimmatladi, do'konga 25 000 so'mlik choy keldi, tuxum esa tugadi. Lug'atni shunga mos o'zgartiring va chiqaring.

```solution
narxlar = {"non": 4000, "sut": 12000, "tuxum": 1500}
narxlar["sut"] = 13000
narxlar["choy"] = 25000
del narxlar["tuxum"]
print(narxlar)
```

### 4. Ballar

O'yinchining ma'lumotlari `{"nom": "Lochin", "ochko": 0, "jon": 3}`. U 3 ta tanga terdi (har biri 10 ochko) va bitta jonini yo'qotdi. Lug'atni yangilang va `Lochin: 30 ochko, 2 ta jon` ko'rinishida chiqaring.

```solution
oyinchi = {"nom": "Lochin", "ochko": 0, "jon": 3}
oyinchi["ochko"] += 3 * 10
oyinchi["jon"] -= 1
print(f"{oyinchi['nom']}: {oyinchi['ochko']} ochko, {oyinchi['jon']} ta jon")
```
