---
title: O'zgaruvchilar
part: ozgaruvchilar
summary: Ma'lumotni nom bilan saqlash, nomlash qoidalari, qiymatni yangilash, ma'lumot turlari va input()
minutes: 18
---

Dastur ishlashi davomida ma'lumotni eslab qolish kerak bo'ladi: o'quvchining ismi, o'yindagi ochko, xarid summasi. Buning uchun **o'zgaruvchilar** ishlatiladi.

## O'zgaruvchi nima?

O'zgaruvchini ustiga nom yozilgan qutiga o'xshatish mumkin: qutiga qiymat solamiz va keyin uni nomi orqali topamiz.

```python
ism = "Aziza"
yosh = 13
print(ism)
print(yosh)
```

```output
Aziza
13
```

`ism = "Aziza"` qatori shunday o'qiladi: *«`ism` nomli o'zgaruvchiga `"Aziza"` qiymatini ber»*. Bu yerdagi `=` matematikadagi «teng» emas, balki **qiymat berish** (o'zlashtirish) belgisi: o'ng tomondagi qiymat chap tomondagi nomga bog'lanadi.

O'zgaruvchini matn va boshqa qiymatlar bilan birga ishlatish mumkin:

```python
ism = "Aziza"
sinf = "7-A"
print("Salom,", ism)
print(ism, sinf, "sinfda o'qiydi")
```

```output
Salom, Aziza
Aziza 7-A sinfda o'qiydi
```

## Qiymatni o'zgartirish

O'zgaruvchi shuning uchun ham «o'zgaruvchi»: unga istalgan payt yangi qiymat berish mumkin. Eski qiymat unutiladi.

```python
ball = 10
print(ball)
ball = 25
print(ball)
ball = ball + 5
print(ball)
```

```output
10
25
30
```

`ball = ball + 5` qatoriga e'tibor bering: Python avval o'ng tomonni hisoblaydi (`25 + 5 = 30`), keyin natijani yana `ball` ga yozadi. Buni qisqaroq yozish ham mumkin:

```python
ball = 30
ball += 5    # ball = ball + 5 bilan bir xil
ball -= 2    # ball = ball - 2
print(ball)
```

```output
33
```

## Nomlash qoidalari

O'zgaruvchi nomi:

- faqat harflar, raqamlar va pastki chiziq `_` dan iborat bo'ladi;
- **raqam bilan boshlanmaydi**: `sinf7` — to'g'ri, `7sinf` — xato;
- bo'sh joy saqlamaydi: `ism familiya` — xato, `ism_familiya` — to'g'ri;
- katta-kichik harfni farqlaydi: `yosh`, `Yosh` va `YOSH` — uch xil o'zgaruvchi;
- Python'ning maxsus so'zlari bo'la olmaydi: `if`, `for`, `while`, `class`, `True`, `None` va boshqalar.

| Yaxshi nom | Yomon nom | Nega yomon |
|---|---|---|
| `yosh` | `y` | nima ekani tushunarsiz |
| `oylik_maosh` | `oylikMaosh` | Python'da so'zlar `_` bilan ajratiladi |
| `talabalar_soni` | `7sinf` | raqam bilan boshlanib bo'lmaydi |
| `narx` | `print` | tayyor funksiya nomini «yopib qo'yadi» |

```python
7sinf = "A"
```

```output
  File "<kod>", line 1
    7sinf = "A"
    ^
SyntaxError: invalid decimal literal
```

!!! tip "Nom — kichik hujjat"
    Yaxshi tanlangan nom kodni izohsiz ham tushunarli qiladi. `x = 45000` dan ko'ra `daftar_narxi = 45000` ancha aniq. Python'da nomlar kichik harflar bilan, so'zlar orasiga `_` qo'yib yoziladi (*snake_case*).

## Bir nechta o'zgaruvchi

Bitta qatorda bir nechta o'zgaruvchiga qiymat berish mumkin:

```python
x, y, z = 1, 2, 3
print(x, y, z)
a = b = 0
print(a, b)
```

```output
1 2 3
0 0
```

Shu usulda ikki o'zgaruvchining qiymatini almashtirish juda oson:

```python
chap = "olma"
ong = "nok"
chap, ong = ong, chap
print(chap, ong)
```

```output
nok olma
```

## Ma'lumot turlari

Har bir qiymatning **turi** bor. Hozircha to'rttasi bilan tanishamiz:

| Tur | Nomi | Misol |
|---|---|---|
| `str` | matn (string) | `"Salom"`, `'7-A'` |
| `int` | butun son (integer) | `13`, `-5`, `2026` |
| `float` | o'nli son | `3.14`, `0.5`, `-2.0` |
| `bool` | mantiqiy qiymat | `True`, `False` |

Qiymat turini `type()` funksiyasi aytib beradi:

```python
print(type("Aziza"))
print(type(13))
print(type(4.5))
print(type(True))
```

```output
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

Python'da o'zgaruvchining turi oldindan e'lon qilinmaydi: unga qanday qiymat bersangiz, o'zgaruvchi shu turda bo'ladi.

!!! note "O'nli sonlarda nuqta qo'yiladi"
    Python'da o'nli kasr **nuqta** bilan yoziladi: `4.5`. `4,5` deb yozsangiz, Python buni ikkita alohida son (`4` va `5`) deb tushunadi.

## Konstantalar

Dastur davomida o'zgarmasligi kerak bo'lgan qiymatlar (**konstantalar**) nomini KATTA harflar bilan yozish odat tusiga kirgan. Python buni taqiqlamaydi, lekin boshqa dasturchiga «bu qiymatni o'zgartirmang» degan ishora bo'ladi.

```python
MAKSIMAL_BALL = 100
mening_ballim = 87
print("Natija:", mening_ballim, "/", MAKSIMAL_BALL)
```

```output
Natija: 87 / 100
```

## Foydalanuvchidan ma'lumot olish: input()

Hozirgacha qiymatlarni kodning o'zida yozdik. `input()` funksiyasi esa dastur ishlayotganda foydalanuvchidan ma'lumot so'raydi: qavs ichidagi matnni ko'rsatadi, foydalanuvchi yozgan javobni qaytaradi.

```python
ism = input("Ismingiz nima? ")
fan = input("Sevimli faningiz? ")
print("Salom,", ism + "!", fan, "ajoyib fan.")
```

```stdin
Bobur
matematika
```

```output
Ismingiz nima? Bobur
Sevimli faningiz? matematika
Salom, Bobur! matematika ajoyib fan.
```

!!! info "Bu sahifada input() qanday ishlaydi?"
    Kodda `input()` bo'lsa, kod ostida **«Kiritiladigan qiymatlar»** maydoni paydo bo'ladi. Har bir javobni alohida qatorga yozing — dastur ularni navbat bilan oladi. O'z kompyuteringizda esa dastur to'xtab, javobni klaviaturadan kutadi.

`input()` har doim **matn** (`str`) qaytaradi — foydalanuvchi son yozgan bo'lsa ham. Matnni songa aylantirishni «Sonlar» darsida o'rganamiz.

## Ko'p uchraydigan xato

Qiymat berilmagan yoki nomi xato yozilgan o'zgaruvchiga murojaat qilsangiz, `NameError` chiqadi:

```python
shahar = "Samarqand"
print(Shahar)
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(Shahar)
          ^^^^^^
NameError: name 'Shahar' is not defined. Did you mean: 'shahar'?
```

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| x = 5
| x = x + 2
| print(x)
- `5`
+ `7`
- `x + 2`
- `52`

? Qaysi nom o'zgaruvchi uchun **to'g'ri**?
- `2-sinf`
- `ism familiya`
+ `ism_familiya`
- `for`
> Nomda faqat harf, raqam va `_` bo'ladi, raqam bilan boshlanmaydi va maxsus so'z bo'lmaydi.

? `type(3.0)` nimani qaytaradi?
- `<class 'int'>`
+ `<class 'float'>`
- `<class 'str'>`
- `3`

? Bu kod nimani chiqaradi?
| a, b = 1, 2
| a, b = b, a
| print(a, b)
- `1 2`
+ `2 1`
- `2 2`
- `1 1`

? `input()` foydalanuvchi `15` deb yozganda qanday turdagi qiymat qaytaradi?
- `int`
- `float`
+ `str`
- `bool`
> `input()` doim matn qaytaradi: `"15"`.

? Bu kod nimani chiqaradi?
| narx = 1000
| narx *= 3
| print(narx)
- `1000`
- `1003`
+ `3000`
- `10003`
> `narx *= 3` — bu `narx = narx * 3` ning qisqa yozilishi.
```

## Mashqlar

### 1. Tanishtiruv

`ism`, `yosh` va `shahar` o'zgaruvchilarini yarating va ular yordamida `Mening ismim ..., men ... yoshdaman va ... shahrida yashayman.` gapini chiqaring.

```solution
ism = "Dilnoza"
yosh = 12
shahar = "Buxoro"
print("Mening ismim", ism + ", men", yosh, "yoshdaman va", shahar, "shahrida yashayman.")
```

### 2. Suhbatdosh dastur

Foydalanuvchidan ismini va sevimli taomini so'rang, keyin `... ning sevimli taomi — ...` ko'rinishida javob bering.

```python
ism = input("Ismingiz: ")
```

```stdin
Sardor
palov
```

```solution
ism = input("Ismingiz: ")
taom = input("Sevimli taomingiz: ")
print(ism + "ning sevimli taomi —", taom)
```

```stdin
Sardor
palov
```

### 3. O'rin almashtirish

`a = 10` va `b = 20` berilgan. Ularning qiymatlarini almashtiring: avval uchinchi yordamchi o'zgaruvchi bilan, keyin esa `a, b = b, a` usulida.

```solution
a = 10
b = 20
vaqtincha = a
a = b
b = vaqtincha
print(a, b)

a, b = b, a
print(a, b)
```

### 4. Xarid

Bitta kitob narxi va kitoblar sonini o'zgaruvchilarga yozing, umumiy summani alohida o'zgaruvchida hisoblang va chiqaring. Keyin narxni 10 000 so'mga oshiring (`+=`) va summani qayta hisoblang.

```solution
kitob_narxi = 35000
soni = 3
jami = kitob_narxi * soni
print("Jami:", jami)

kitob_narxi += 10000
jami = kitob_narxi * soni
print("Narx oshgandan keyin:", jami)
```
