---
title: Moslashuvchan funksiyalar (*args, **kwargs)
part: funksiyalar
summary: Istalgan sondagi argumentlarni qabul qilish: *args va **kwargs, parametrlar tartibi, faqat nomli argumentlar va * hamda ** bilan yoyish
minutes: 24
---

Ba'zan funksiyaga nechta argument berilishini oldindan bilib bo'lmaydi. `print()` ni eslang: unga bitta, uchta yoki o'nta qiymat berish mumkin — hammasini chiqaradi. Bu darsda xuddi shunday **moslashuvchan** funksiyalar yozishni o'rganamiz.

## Muammo

Ikki sonni qo'shadigan funksiya yozish oson:

```python
def yigindi(a, b):
    return a + b

print(yigindi(2, 3))
```

```output
5
```

Lekin uchta, beshta yoki o'nta sonni qo'shish kerak bo'lsa-chi? Har bir holat uchun alohida funksiya yozib bo'lmaydi.

## *args — istalgancha pozitsion argument

Parametr nomi oldiga yulduzcha `*` qo'yilsa, funksiya istalgan sondagi pozitsion argumentni qabul qiladi. Ularning hammasi bitta **tuple**ga yig'iladi:

```python
def yigindi(*sonlar):
    print("Kelgan:", sonlar)
    jami = 0
    for son in sonlar:
        jami += son
    return jami

print(yigindi(2, 3))
print(yigindi(1, 2, 3, 4, 5))
print(yigindi())
```

```output
Kelgan: (2, 3)
5
Kelgan: (1, 2, 3, 4, 5)
15
Kelgan: ()
0
```

Bunday parametr ko'pincha `*args` (*arguments*) deb ataladi, lekin ma'noli nom — `*sonlar`, `*ismlar` — kodni tushunarliroq qiladi. Muhimi nom emas, yulduzcha.

## Oddiy parametrlar bilan birga

`*args` oddiy parametrlar bilan birga ishlatilsa, u **oxirida** yoziladi. Python avval oddiy parametrlarni to'ldiradi, qolgan barcha argumentlarni esa `*args` ga yig'adi:

```python
def buyurtma(ichimlik, *qoshimchalar):
    print(f"Ichimlik: {ichimlik}")
    if qoshimchalar:
        for q in qoshimchalar:
            print("  +", q)
    else:
        print("  (qo'shimchasiz)")

buyurtma("choy")
buyurtma("kofe", "sut", "shakar", "doljin")
```

```output
Ichimlik: choy
  (qo'shimchasiz)
Ichimlik: kofe
  + sut
  + shakar
  + doljin
```

## **kwargs — istalgancha nomli argument

Ikkita yulduzcha `**` qo'yilsa, funksiya istalgan sondagi **nomli** argumentni qabul qiladi. Ular **lug'at**ga yig'iladi: argument nomi — kalit, qiymati — qiymat.

```python
def korsat(**malumot):
    print(malumot)

korsat(rang="ko'k", olcham=42)
korsat()
```

```output
{'rang': "ko'k", 'olcham': 42}
{}
```

Bu, masalan, majburiy va ixtiyoriy ma'lumotlardan profil yasashda qulay:

```python
def profil(ism, familiya, **malumot):
    natija = {"ism": ism, "familiya": familiya}
    for kalit, qiymat in malumot.items():
        natija[kalit] = qiymat
    return natija

print(profil("Aziza", "Karimova", shahar="Samarqand", sinf="7-A"))
print(profil("Bobur", "Aliyev"))
```

```output
{'ism': 'Aziza', 'familiya': 'Karimova', 'shahar': 'Samarqand', 'sinf': '7-A'}
{'ism': 'Bobur', 'familiya': 'Aliyev'}
```

Odatda bu parametr `**kwargs` (*keyword arguments*) deb ataladi.

## Parametrlar tartibi

Hammasi birga ishlatilsa, parametrlar quyidagi tartibda yoziladi:

1. oddiy parametrlar: `a`;
2. standart qiymatli parametrlar: `b=2`;
3. `*args`;
4. faqat nom bilan beriladigan parametrlar: `c=3`;
5. `**kwargs`.

```python
def misol(a, b=2, *args, c=3, **kwargs):
    print(a, b, args, c, kwargs)

misol(1)
misol(1, 5, 6, 7, c=8, d=9, e=10)
```

```output
1 2 () 3 {}
1 5 (6, 7) 8 {'d': 9, 'e': 10}
```

## Faqat nomli argumentlar

`*args` dan keyin yozilgan parametrlarga argument **faqat nomi bilan** berilishi mumkin. `*args` kerak bo'lmasa-yu, shunday parametrlar kerak bo'lsa, yolg'iz `*` yoziladi:

```python
def ulashish(matn, *, kimga, nusxa=False):
    print(f"«{matn}» -> {kimga} (nusxa: {nusxa})")

ulashish("Uy vazifasi", kimga="Aziza")
ulashish("Jadval", kimga="Bobur", nusxa=True)
ulashish("Rasm", "Dilnoza")
```

```output
«Uy vazifasi» -> Aziza (nusxa: False)
«Jadval» -> Bobur (nusxa: True)
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    ulashish("Rasm", "Dilnoza")
    ~~~~~~~~^^^^^^^^^^^^^^^^^^^
TypeError: ulashish() takes 1 positional argument but 2 were given
```

Bu chalkashlikning oldini oladi: `ulashish("Jadval", "Bobur", True)` dagi `True` nimani bildirishini taxmin qilish qiyin, `nusxa=True` esa o'z-o'zidan tushunarli.

## Yoyish: * va **

Yulduzchalar **chaqirishda** ham ishlatiladi — teskari vazifada: ro'yxatni alohida pozitsion argumentlarga, lug'atni esa nomli argumentlarga **yoyadi**:

```python
def perimetr(a, b, c):
    return a + b + c

tomonlar = [3, 4, 5]
print(perimetr(*tomonlar))

olchamlar = {"a": 6, "b": 8, "c": 10}
print(perimetr(**olchamlar))

mevalar = ["olma", "nok", "uzum"]
print(*mevalar, sep=", ")
```

```output
12
24
olma, nok, uzum
```

`perimetr(*tomonlar)` — bu `perimetr(3, 4, 5)` bilan bir xil. `print(*mevalar)` esa `print("olma", "nok", "uzum")` ga teng.

Yoyish yangi ro'yxat va lug'atlarni yig'ishda ham qulay:

```python
a = [1, 2]
b = [3, 4]
print([*a, *b, 5])

asosiy = {"til": "o'zbek", "mavzu": "yorug'"}
tanlangan = {"mavzu": "tungi"}
print({**asosiy, **tanlangan})
```

```output
[1, 2, 3, 4, 5]
{'til': "o'zbek", 'mavzu': 'tungi'}
```

## Amaliy misol

Dasturlarda ko'p uchraydigan vazifa — turli xabarlarni bir xil ko'rinishda yozib borish (jurnal). Xabar bir nechta bo'lakdan iborat bo'lishi mumkin, sozlamalar esa nomli argument bilan beriladi:

```python
def xabar(daraja, *qismlar, ajratuvchi=" "):
    matn = ajratuvchi.join([str(q) for q in qismlar])
    print(f"[{daraja.upper()}] {matn}")

xabar("info", "Foydalanuvchi", "Aziza", "tizimga kirdi")
xabar("xato", "Fayl topilmadi:", "baholar.txt")
xabar("info", 2026, 12, 9, ajratuvchi="-")
```

```output
[INFO] Foydalanuvchi Aziza tizimga kirdi
[XATO] Fayl topilmadi: baholar.txt
[INFO] 2026-12-9
```

!!! tip "Qachon ishlatish kerak?"
    `*args` va `**kwargs` — kuchli vosita, lekin ularni har joyda ishlatmang. Argumentlar soni aniq bo'lsa, oddiy parametrlar kodni tushunarliroq qiladi. Moslashuvchanlik haqiqatan kerak bo'lganda — masalan, `print()` yoki `max()` kabi istalgancha qiymat bilan ishlaydigan funksiyalarda — ulardan foydalaning.

## Tabriklaymiz! 🎉

Siz Python dasturlash asoslari kursini tugatdingiz: o'zgaruvchilar va ma'lumot turlari, ro'yxat va lug'atlar, shartlar, tsikllar va funksiyalar — bular har qanday dasturning poydevori. Keyingi qadamlar:

- **modullar** — funksiyalarni alohida fayllarga ajratish va `import` qilish;
- **fayllar** bilan ishlash — ma'lumotlarni saqlash va o'qish;
- **sinflar** (OOP) — o'z ma'lumot turlaringizni yaratish;
- **kutubxonalar** — tayyor vositalar: o'yinlar uchun `pygame`, botlar uchun `aiogram`, saytlar uchun `django`.

Bilimingizni sinash uchun platformamizdagi **PCEP** bo'limidagi testlarni yechib ko'ring. Qo'shimcha o'qish uchun: [python.sariq.dev](https://python.sariq.dev/), [w3schools.com/python](https://www.w3schools.com/python/) va rasmiy qo'llanma — [docs.python.org](https://docs.python.org/3/tutorial/).

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f(*a):
|     print(len(a))
| f(1, 2, 3)
- `1`
+ `3`
- `6`
- Xato chiqadi

? `*args` parametriga kelgan argumentlar qanday turda saqlanadi?
- `list`
+ `tuple`
- `dict`
- `set`

? Bu kod nimani chiqaradi?
| def f(**k):
|     print(k)
| f(x=1, y=2)
- `(1, 2)`
- `['x', 'y']`
+ `{'x': 1, 'y': 2}`
- `x=1, y=2`

? Bu kod nimani chiqaradi?
| def f(a, b, c):
|     print(a + b + c)
| f(*[1, 2, 3])
- `[1, 2, 3]`
+ `6`
- `123`
- Xato chiqadi
> `*` ro'yxatni uchta alohida argumentga yoydi: `f(1, 2, 3)`.

? Bu kod qanday natija beradi?
| def f(a, *, b):
|     print(a, b)
| f(1, 2)
- `1 2`
- `1 None`
+ `TypeError` xatosi
- `(1, 2)`
> `b` ga argument faqat nomi bilan berilishi mumkin: `f(1, b=2)`.

? Bu kod nimani chiqaradi?
| print(*[1, 2, 3], sep="-")
- `[1, 2, 3]`
+ `1-2-3`
- `1 2 3`
- `-1-2-3-`
```

## Mashqlar

### 1. O'rtacha

`ortacha(*sonlar)` funksiyasi istalgancha sonning o'rtachasini qaytarsin. Hech qanday son berilmasa — `0`.

```solution
def ortacha(*sonlar):
    if not sonlar:
        return 0
    return sum(sonlar) / len(sonlar)

print(ortacha(5, 4, 5))
print(ortacha(2, 3))
print(ortacha())
```

### 2. Eng uzun so'z

`eng_uzun(*sozlar)` funksiyasi berilgan so'zlarning eng uzunini qaytarsin. So'z berilmasa — bo'sh satr.

```solution
def eng_uzun(*sozlar):
    if not sozlar:
        return ""
    return max(sozlar, key=len)

print(eng_uzun("olma", "qulupnay", "nok"))
print(repr(eng_uzun()))
```

### 3. Xarid cheki

`xarid_cheki(**mahsulotlar)` funksiyasi nomli argumentlar ko'rinishida berilgan mahsulot va narxlarni chiqarsin, oxirida jami summani yozsin:

```output
non: 4000 so'm
sut: 13000 so'm
choy: 25000 so'm
Jami: 42000 so'm
```

```solution
def xarid_cheki(**mahsulotlar):
    jami = 0
    for nomi, narx in mahsulotlar.items():
        print(f"{nomi}: {narx} so'm")
        jami += narx
    print(f"Jami: {jami} so'm")

xarid_cheki(non=4000, sut=13000, choy=25000)
```

### 4. Kitob kartochkasi

`kitob(nomi, muallif, **qoshimcha)` funksiyasi kitob haqidagi lug'atni qaytarsin. Ixtiyoriy ma'lumotlar (janri, o'qilganmi va boshqalar) nomli argument bilan berilsin. Ikki xil kitob uchun sinab ko'ring.

```solution
def kitob(nomi, muallif, **qoshimcha):
    karta = {"nomi": nomi, "muallif": muallif}
    karta.update(qoshimcha)
    return karta

print(kitob("O'tkan kunlar", "Abdulla Qodiriy", janr="roman"))
print(kitob("Sariq devni minib", "Xudoyberdi To'xtaboyev", janr="sarguzasht", oqilgan=True))
```

### 5. Yoyish

`sana(kun, oy, yil)` funksiyasi sanani `09.12.2026` ko'rinishida qaytarsin (kun va oy ikki xonali bo'lsin). Uni uch usulda chaqiring: oddiy, `[9, 12, 2026]` ro'yxatini `*` bilan yoyib va `{"kun": 1, "oy": 9, "yil": 1991}` lug'atini `**` bilan yoyib.

```solution
def sana(kun, oy, yil):
    return f"{kun:02d}.{oy:02d}.{yil}"

print(sana(25, 12, 2026))
print(sana(*[9, 12, 2026]))
print(sana(**{"kun": 1, "oy": 9, "yil": 1991}))
```
