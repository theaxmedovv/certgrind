---
title: While tsikli
part: while
summary: Shart bajarilguncha takrorlash, foydalanuvchi bilan muloqot, bayroq, break va continue, cheksiz tsikldan qochish va «Sonni top» o'yini
minutes: 24
---

`for` tsikli ro'yxatdagi elementlar soniga qarab ma'lum marta takrorlanadi. Lekin ba'zan takrorlashlar soni oldindan noma'lum bo'ladi: «foydalanuvchi to'g'ri javob bermaguncha so'rayver», «o'yinchining joni tugamaguncha o'yinni davom ettir». Buning uchun **while** (*toki*) tsikli ishlatiladi.

## while qanday ishlaydi

`while` dan keyingi shart `True` ekan, tsikl tanasi qayta-qayta bajarilaveradi:

```python
son = 1
while son <= 5:
    print(son)
    son += 1
print("Tamom!")
```

```output
1
2
3
4
5
Tamom!
```

Qadamma-qadam: Python shartni tekshiradi (`1 <= 5` — `True`), tanani bajaradi (`1` ni chiqaradi, `son` ni `2` ga oshiradi), yana shartni tekshiradi... `son` `6` bo'lganda shart `False` bo'ladi va tsikl tugaydi.

!!! tip "for yoki while?"
    Takrorlashlar soni yoki aylanadigan to'plam ma'lum bo'lsa — `for`. Tsikl qachon tugashi biror **shartga** bog'liq bo'lsa (foydalanuvchi javobi, o'yin holati) — `while`.

## Foydalanuvchi to'xtatguncha

`while` ning eng ko'p qo'llanilishi — foydalanuvchi bilan muloqot. Dastur foydalanuvchi maxsus so'z yozmaguncha ishlayveradi:

```python
xabar = ""
while xabar != "chiqish":
    xabar = input("Xabar yozing (to'xtatish uchun: chiqish): ")
    if xabar != "chiqish":
        print("Siz yozdingiz:", xabar)
print("Xayr!")
```

```stdin
Salom
Qalaysan?
chiqish
```

```output
Xabar yozing (to'xtatish uchun: chiqish): Salom
Siz yozdingiz: Salom
Xabar yozing (to'xtatish uchun: chiqish): Qalaysan?
Siz yozdingiz: Qalaysan?
Xabar yozing (to'xtatish uchun: chiqish): chiqish
Xayr!
```

!!! info "Bu sahifada input() bilan tsikl"
    Bu yerda dastur javoblarni «Kiritiladigan qiymatlar» maydonidan navbat bilan oladi. Javoblar tugab qolsa va dastur yana so'rasa, `EOFError` chiqadi — maydonga ko'proq qator qo'shing. O'z kompyuteringizda esa dastur har safar to'xtab, javobingizni kutadi.

## Bayroq

Tsiklni to'xtatish uchun bir nechta sabab bo'lishi mumkin. Bunday hollarda bitta mantiqiy o'zgaruvchi — **bayroq** (*flag*) ishlatish qulay: u `True` ekan, tsikl davom etadi.

```python
faol = True
jami = 0
while faol:
    matn = input("Son (tugatish uchun: q): ")
    if matn == "q":
        faol = False
    else:
        jami += int(matn)
print("Yig'indi:", jami)
```

```stdin
10
25
7
q
```

```output
Son (tugatish uchun: q): 10
Son (tugatish uchun: q): 25
Son (tugatish uchun: q): 7
Son (tugatish uchun: q): q
Yig'indi: 42
```

## break — tsikldan darhol chiqish

`break` tsiklni shu zahoti to'xtatadi — shart qanday bo'lishidan qat'i nazar. Ko'pincha `while True:` (cheksiz tsikl) bilan birga ishlatiladi: tsikl faqat `break` orqali tugaydi.

```python
while True:
    shahar = input("Qaysi shaharga borgansiz? (tugatish: q) ")
    if shahar == "q":
        break
    print(f"{shahar.title()} — ajoyib shahar!")
```

```stdin
samarqand
xiva
q
```

```output
Qaysi shaharga borgansiz? (tugatish: q) samarqand
Samarqand — ajoyib shahar!
Qaysi shaharga borgansiz? (tugatish: q) xiva
Xiva — ajoyib shahar!
Qaysi shaharga borgansiz? (tugatish: q) q
```

`break` `for` tsiklida ham ishlaydi — masalan, kerakli element topilishi bilan qidiruvni to'xtatish uchun:

```python
sonlar = [4, 8, 15, 16, 23, 42]
for son in sonlar:
    if son % 2 == 1:
        print("Birinchi toq son:", son)
        break
```

```output
Birinchi toq son: 15
```

## continue — keyingi qadamga o'tish

`continue` tsiklning **joriy** qadamini to'xtatib, darhol keyingisiga o'tadi. Masalan, 3 ga bo'linadigan sonlarni tashlab ketamiz:

```python
son = 0
while son < 10:
    son += 1
    if son % 3 == 0:
        continue
    print(son, end=" ")
```

```output
1 2 4 5 7 8 10
```

## Cheksiz tsikldan ehtiyot bo'ling

Shart hech qachon `False` bo'lmasa, tsikl **cheksiz** davom etadi. Eng ko'p uchraydigan sabab — o'zgaruvchini o'zgartirishni unutish:

```py
x = 1
while x <= 5:
    print(x)
    # x += 1 unutilgan — x doim 1, tsikl hech qachon tugamaydi!
```

Bu sahifada dastur 10 soniyadan ko'p ishlasa, avtomatik to'xtatiladi. Terminalda cheksiz tsiklni to'xtatish uchun `Ctrl + C` bosiladi.

!!! warning "Tekshiring"
    Har bir `while` uchun o'zingizdan so'rang: «Tsikl ichida shartni `False` ga aylantiradigan narsa bormi?» `while True:` bo'lsa — «`break` ga albatta yetib boriladimi?»

## Ma'lumotni tekshirib olish

`while True` va `break` yordamida foydalanuvchi to'g'ri ma'lumot kiritmaguncha qayta so'rash mumkin:

```python
while True:
    matn = input("Yoshingiz: ")
    if matn.isdigit():
        yosh = int(matn)
        break
    print("Iltimos, faqat raqam kiriting!")
print(f"Rahmat! Siz {yosh} yoshdasiz.")
```

```stdin
o'n uch
13
```

```output
Yoshingiz: o'n uch
Iltimos, faqat raqam kiriting!
Yoshingiz: 13
Rahmat! Siz 13 yoshdasiz.
```

## O'yin: Sonni top

O'rganganlarimizni birlashtirib, o'yin yozamiz. Kompyuter 1 dan 20 gacha son «o'ylaydi», siz topishga harakat qilasiz. `random` modulidagi `randint(a, b)` funksiyasi `a` dan `b` gacha tasodifiy butun son qaytaradi.

```python
import random

sir = random.randint(1, 20)
urinish = 0
while True:
    taxmin = int(input("1 dan 20 gacha son: "))
    urinish += 1
    if taxmin < sir:
        print("Kattaroq son ayting")
    elif taxmin > sir:
        print("Kichikroq son ayting")
    else:
        print(f"Topdingiz! Son {sir} edi. Urinishlar: {urinish}")
        break
```

```stdin
10
5
15
3
8
13
18
1
2
4
6
7
9
11
12
14
16
17
19
20
```

Bu sahifada taxminlar oldindan yoziladi (maydonda 1 dan 20 gacha barcha sonlar bor, shuning uchun son albatta topiladi). Haqiqiy o'yin uchun kodni kompyuteringizda ishga tushiring va maslahatlarga qarab o'ynang. Eng yaxshi strategiya — har safar qolgan oraliqning o'rtasini aytish: shunda 5 ta urinish doim yetadi!

## O'zingizni tekshiring

```quiz
? Bu kod qanday sonlarni chiqaradi?
| i = 1
| while i < 4:
|     print(i)
|     i += 1
- 1, 2, 3, 4
+ 1, 2, 3
- 0, 1, 2, 3
- Cheksiz chiqaraveradi

? Bu kod nimani chiqaradi?
| x = 10
| while x > 0:
|     x -= 3
| print(x)
- `0`
- `1`
+ `-2`
- `10`
> x: 10 → 7 → 4 → 1 → -2. `-2 > 0` — `False`, tsikl tugaydi.

? Bu kod nimani chiqaradi?
| for i in range(5):
|     if i == 3:
|         break
|     print(i, end="")
+ `012`
- `0123`
- `0124`
- `01234`
> `i` 3 bo'lganda tsikl butunlay to'xtaydi.

? Bu kod nimani chiqaradi?
| for i in range(5):
|     if i == 3:
|         continue
|     print(i, end="")
- `012`
- `0123`
+ `0124`
- `34`
> `continue` faqat 3 ni tashlab ketadi, tsikl davom etadi.

? Bu kod nimani chiqaradi?
| x = 0
| while x > 5:
|     print("salom")
| print("tamom")
- `salom` va `tamom`
- `salom` cheksiz marta
+ Faqat `tamom`
- Hech narsa
> Shart boshidanoq `False` — tsikl tanasi bir marta ham bajarilmaydi.

? Qaysi tsikl **cheksiz** bo'ladi?
- `while x < 5:` — ichida `x += 1` bor
+ `while True:` — ichida `break` yo'q
- `for i in range(1000):`
- `while royxat:` — ichida `royxat.pop()` bor
```

## Mashqlar

### 1. Teskari sanoq

`while` yordamida 10 dan 1 gacha teskari sanang, oxirida `Start! 🚀` deb yozing.

```solution
son = 10
while son >= 1:
    print(son)
    son -= 1
print("Start! 🚀")
```

### 2. Nolgacha yig'indi

Foydalanuvchi sonlar kiritadi, `0` kiritilganda to'xtaydi. Kiritilgan sonlar yig'indisini va nechta son kiritilganini (0 dan tashqari) chiqaring.

```python
jami = 0
soni = 0
```

```stdin
12
8
30
0
```

```solution
jami = 0
soni = 0
while True:
    son = int(input("Son (0 — tugatish): "))
    if son == 0:
        break
    jami += son
    soni += 1
print(f"{soni} ta son, yig'indisi: {jami}")
```

```stdin
12
8
30
0
```

### 3. Uchta urinish

Maxfiy so'zni topish uchun foydalanuvchiga 3 ta urinish beriladi. Topsa — `Topdingiz!`, uchala urinish ham xato bo'lsa — `Urinishlar tugadi`.

```solution
MAXFIY = "kungaboqar"
urinish = 0
topdi = False
while urinish < 3 and not topdi:
    soz = input("Maxfiy so'z: ")
    urinish += 1
    if soz == MAXFIY:
        topdi = True
if topdi:
    print("Topdingiz!")
else:
    print("Urinishlar tugadi")
```

```stdin
olma
lola
kungaboqar
```

### 4. Raqamlar yig'indisi

Kiritilgan butun sonning raqamlari yig'indisini `while`, `%` va `//` yordamida toping: `2026` → `10`. Ishora: `son % 10` — oxirgi raqam, `son // 10` — oxirgi raqamsiz son.

```solution
son = int(input("Son: "))
yigindi = 0
while son > 0:
    yigindi += son % 10
    son //= 10
print("Raqamlar yig'indisi:", yigindi)
```

```stdin
2026
```

### 5. Kollats jumbog'i

Istalgan musbat sonni oling: juft bo'lsa — 2 ga bo'ling, toq bo'lsa — 3 ga ko'paytirib, 1 qo'shing. Shu amalni son 1 ga teng bo'lguncha takrorlang. Ketma-ketlikni va qadamlar sonini chiqaring: `6` → `6 3 10 5 16 8 4 2 1`, 8 qadam. (Qiziq fakt: bu jarayon har doim 1 ga kelishini hali hech kim isbotlay olmagan!)

```solution
son = int(input("Son: "))
qadam = 0
print(son, end=" ")
while son != 1:
    if son % 2 == 0:
        son //= 2
    else:
        son = son * 3 + 1
    qadam += 1
    print(son, end=" ")
print()
print("Qadamlar:", qadam)
```

```stdin
6
```
