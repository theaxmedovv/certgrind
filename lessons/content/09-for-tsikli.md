---
title: For tsikli
part: ozgaruvchilar
summary: Ro'yxat va satr bo'ylab aylanish, chekinish qoidalari, range(), yig'indi hisoblash, enumerate(), zip() va ro'yxat generatori
minutes: 24
---

Tasavvur qiling, sinfdagi 30 nafar o'quvchining har biriga xabar yozish kerak. 30 ta `print()` yozasizmi? Yo'q — buning uchun **tsikl** bor. Tsikl bir xil amalni ro'yxatdagi har bir element uchun takrorlaydi.

## Birinchi tsikl

```python
ismlar = ["Aziza", "Bobur", "Dilnoza"]
for ism in ismlar:
    print(f"Salom, {ism}!")
```

```output
Salom, Aziza!
Salom, Bobur!
Salom, Dilnoza!
```

`for ism in ismlar:` qatori shunday o'qiladi: *«`ismlar` ro'yxatidagi har bir element uchun — uni `ism` deb atab — quyidagini bajar»*. Python birinchi elementni oladi, uni `ism` ga yozadi va ichkaridagi kodni bajaradi. So'ng ikkinchi elementni oladi va hokazo — elementlar tugaguncha.

Tsiklning umumiy ko'rinishi:

```py
for element in ketma_ketlik:
    # har bir element uchun bajariladigan kod
    # (qator boshida 4 ta bo'sh joy)
```

- qator oxiridagi **ikki nuqta** `:` majburiy;
- takrorlanadigan qatorlar **4 ta bo'sh joy** ichkariga suriladi (chekinish);
- tsikl o'zgaruvchisining nomini o'zingiz tanlaysiz: `ism`, `son`, `fan`... Ro'yxat ko'plikda, element birlikda atalsa, kod oson o'qiladi.

## Tsikl tanasi va undan keyingi kod

Chekinish bilan yozilgan barcha qatorlar tsiklga tegishli — ular har safar takrorlanadi. Chekinishsiz qator esa tsikl **tugagandan keyin** bir marta bajariladi.

```python
ismlar = ["Aziza", "Bobur", "Dilnoza"]
for ism in ismlar:
    print(f"{ism}, uy vazifasini bajardingmi?")
    print("Ertaga ko'rishguncha!\n")
print("Hammaga xabar yuborildi.")
```

```output
Aziza, uy vazifasini bajardingmi?
Ertaga ko'rishguncha!

Bobur, uy vazifasini bajardingmi?
Ertaga ko'rishguncha!

Dilnoza, uy vazifasini bajardingmi?
Ertaga ko'rishguncha!

Hammaga xabar yuborildi.
```

## Chekinish xatolari

Python'da chekinish — dastur mantig'ining bir qismi. Shuning uchun undagi xatolar ko'p uchraydi.

**Chekinish unutilsa**, Python tsikl tanasi qayerda ekanini bilmaydi:

```python
ismlar = ["Aziza", "Bobur"]
for ism in ismlar:
print(ism)
```

```output
  File "<kod>", line 3
    print(ism)
    ^^^^^
IndentationError: expected an indented block after 'for' statement on line 2
```

**Ikki nuqta unutilsa**:

```python
for ism in ["Aziza", "Bobur"]
    print(ism)
```

```output
  File "<kod>", line 1
    for ism in ["Aziza", "Bobur"]
                                 ^
SyntaxError: expected ':'
```

**Mantiqiy xato** — eng ayyori: dastur ishlaydi, lekin noto'g'ri. Bir marta bajarilishi kerak bo'lgan qator xato bilan tsikl ichiga surib qo'yilgan:

```python
ismlar = ["Aziza", "Bobur", "Dilnoza"]
for ism in ismlar:
    print(f"Salom, {ism}!")
    print("Hammaga salom yo'llandi.")
```

```output
Salom, Aziza!
Hammaga salom yo'llandi.
Salom, Bobur!
Hammaga salom yo'llandi.
Salom, Dilnoza!
Hammaga salom yo'llandi.
```

Oxirgi qatorning chekinishini olib tashlasangiz, u faqat bir marta, tsikldan keyin chiqadi. Sinab ko'ring!

## range() — sonlar ketma-ketligi

`range()` sonlar ketma-ketligini hosil qiladi va `for` bilan juda ko'p ishlatiladi:

| Yozuv | Hosil bo'ladigan sonlar |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 6)` | 1, 2, 3, 4, 5 |
| `range(0, 21, 5)` | 0, 5, 10, 15, 20 |
| `range(10, 0, -3)` | 10, 7, 4, 1 |

Oxirgi son natijaga **kirmaydi**: `range(1, 6)` 6 gacha boradi, lekin 6 ni olmaydi.

```python
for i in range(5):
    print(i, end=" ")
print()
for i in range(1, 6):
    print(i, end=" ")
print()
for i in range(0, 21, 5):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
```

```output
0 1 2 3 4
1 2 3 4 5
0 5 10 15 20
10 7 4 1
```

`range()` amalni ma'lum marta takrorlash uchun ham qulay:

```python
for son in range(1, 6):
    print(f"{son} x {son} = {son * son}")
```

```output
1 x 1 = 1
2 x 2 = 4
3 x 3 = 9
4 x 4 = 16
5 x 5 = 25
```

## Yig'indi va ko'paytma

Tsikldagi eng mashhur usullardan biri — natijani asta-sekin **to'plab borish**. Tsikldan oldin «hisob» o'zgaruvchisi yaratiladi, tsikl ichida esa unga har bir element qo'shiladi:

```python
narxlar = [12000, 4500, 30000, 8000]
jami = 0
for narx in narxlar:
    jami += narx
print("Jami:", jami)
```

```output
Jami: 54500
```

1 dan 100 gacha sonlar yig'indisini ikki usulda hisoblaymiz:

```python
yigindi = 0
for son in range(1, 101):
    yigindi += son
print(yigindi)
print(sum(range(1, 101)))
```

```output
5050
5050
```

Ko'paytma uchun boshlang'ich qiymat `0` emas, `1` bo'lishi kerak (aks holda natija doim 0 bo'ladi). Masalan, 5 ning faktoriali (1 · 2 · 3 · 4 · 5):

```python
n = 5
kopaytma = 1
for i in range(1, n + 1):
    kopaytma *= i
print(f"{n}! = {kopaytma}")
```

```output
5! = 120
```

## Satr bo'ylab aylanish

`for` istalgan ketma-ketlik bo'ylab yura oladi — jumladan, satrdagi harflar bo'ylab ham:

```python
for harf in "Salom":
    print(harf)
```

```output
S
a
l
o
m
```

## Ro'yxatni tsikl bilan to'ldirish

Bo'sh ro'yxat yaratib, tsiklda unga `append()` bilan element qo'shib borish — yana bir ko'p uchraydigan usul:

```python
kvadratlar = []
for son in range(1, 6):
    kvadratlar.append(son ** 2)
print(kvadratlar)
```

```output
[1, 4, 9, 16, 25]
```

## enumerate() — tartib raqami bilan

Elementning o'zi bilan birga uning tartib raqami ham kerak bo'lsa, `enumerate()` ishlatiladi. Ikkinchi argument — sanoq nechadan boshlanishi:

```python
fanlar = ["matematika", "fizika", "kimyo"]
for i, fan in enumerate(fanlar, 1):
    print(f"{i}. {fan}")
```

```output
1. matematika
2. fizika
3. kimyo
```

## zip() — ikki ro'yxat bir vaqtda

`zip()` bir nechta ro'yxatni «tugmadek» birlashtiradi: har qadamda har biridan bittadan element olinadi.

```python
ismlar = ["Aziza", "Bobur", "Dilnoza"]
ballar = [95, 87, 78]
for ism, ball in zip(ismlar, ballar):
    print(f"{ism}: {ball} ball")
```

```output
Aziza: 95 ball
Bobur: 87 ball
Dilnoza: 78 ball
```

## Ro'yxat generatori

Yuqoridagi «bo'sh ro'yxat + tsikl + append» usulini bitta qatorda yozish mumkin. Bu **ro'yxat generatori** (*list comprehension*) deyiladi:

```python
kvadratlar = [son ** 2 for son in range(1, 6)]
print(kvadratlar)
katta = [soz.upper() for soz in ["olma", "nok"]]
print(katta)
```

```output
[1, 4, 9, 16, 25]
['OLMA', 'NOK']
```

Uni chapdan o'ngga shunday o'qing: *«`son ** 2` ni yig', bunda `son` — `range(1, 6)` dagi har bir son»*.

## Ichma-ich tsikllar

Tsikl ichida boshqa tsikl ham bo'lishi mumkin. Ichki tsikl tashqi tsiklning **har bir** qadamida boshidan oxirigacha to'liq aylanadi:

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}", end="   ")
    print()
```

```output
1 x 1 = 1   1 x 2 = 2   1 x 3 = 3
2 x 1 = 2   2 x 2 = 4   2 x 3 = 6
3 x 1 = 3   3 x 2 = 6   3 x 3 = 9
```

!!! tip "Tsiklni qadamma-qadam kuzating"
    Tsikl qanday ishlayotganini tushunish uchun uning ichiga yordamchi `print()` qo'shing — masalan, `print("i =", i, "jami =", jami)`. Har qadamda o'zgaruvchilar qanday o'zgarayotgani ko'rinib turadi.

## O'zingizni tekshiring

```quiz
? Bu kod qanday sonlarni chiqaradi?
| for i in range(3):
|     print(i)
- 1, 2, 3
+ 0, 1, 2
- 0, 1, 2, 3
- 3
> `range(3)` 0 dan boshlanadi va 3 ning o'zini olmaydi.

? `list(range(2, 10, 3))` nimaga teng?
- `[2, 3, 4, 5, 6, 7, 8, 9]`
+ `[2, 5, 8]`
- `[2, 5, 8, 11]`
- `[3, 6, 9]`

? Bu kod nimani chiqaradi?
| s = 0
| for x in [1, 2, 3]:
|     s += x
| print(s)
- `0`
- `3`
+ `6`
- `123`

? Bu kod nimani chiqaradi?
| for harf in "abc":
|     print(harf, end="")
- `a b c`
+ `abc`
- `a`, `b`, `c` alohida qatorlarda
- `"abc"`

? Bu kod nimani chiqaradi?
| print([x * 2 for x in [1, 2, 3]])
- `[1, 2, 3, 1, 2, 3]`
+ `[2, 4, 6]`
- `[x * 2]`
- `12`

? Tsikl tanasidagi qator chekinishsiz yozilsa, qanday xato chiqadi?
- `NameError`
- `ValueError`
+ `IndentationError`
- Xato chiqmaydi
```

## Mashqlar

### 1. Juft sonlar yig'indisi

`range()` dan foydalanib, 1 dan 100 gacha bo'lgan **juft** sonlar yig'indisini hisoblang. To'g'ri javob: `2550`.

```solution
yigindi = 0
for son in range(2, 101, 2):
    yigindi += son
print(yigindi)
```

### 2. Ko'paytirish jadvali

Foydalanuvchi kiritgan son uchun 1 dan 10 gacha ko'paytirish jadvalini chiqaring: `7 x 1 = 7`, `7 x 2 = 14`, ...

```python
son = int(input("Son: "))
```

```stdin
7
```

```solution
son = int(input("Son: "))
for i in range(1, 11):
    print(f"{son} x {i} = {son * i}")
```

```stdin
7
```

### 3. Jurnal

Sinfdoshlaringiz ismlari ro'yxatini tuzing va `enumerate()` yordamida ularni tartib raqami bilan, KATTA harflarda chiqaring.

```solution
ismlar = ["Aziza", "Bobur", "Dilnoza", "Jasur"]
for raqam, ism in enumerate(ismlar, 1):
    print(f"{raqam}. {ism.upper()}")
```

### 4. Yulduzli uchburchak

Tsikl yordamida quyidagi shaklni chiqaring. Keyin uni teskari aylantirib ko'ring (5 tadan 1 tagacha).

```output
*
**
***
****
*****
```

```solution
for i in range(1, 6):
    print("*" * i)

for i in range(5, 0, -1):
    print("*" * i)
```

### 5. Kvadratlar yig'indisi

Ro'yxat generatori bilan 1 dan 10 gacha sonlarning kvadratlari ro'yxatini tuzing, uni va uning yig'indisini chiqaring. Yig'indi `385` bo'lishi kerak.

```solution
kvadratlar = [son ** 2 for son in range(1, 11)]
print(kvadratlar)
print(sum(kvadratlar))
```
