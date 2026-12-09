---
title: Qiymat qaytaruvchi funksiyalar
part: funksiyalar
summary: return, print va return farqi, ixtiyoriy argumentlar, bir nechta qiymat va lug'at qaytarish, funksiya va while, o'zgaruvchilar ko'rinish sohasi
minutes: 24
---

O'tgan darsdagi funksiyalarimiz natijani faqat ekranga chiqardi. Ko'pincha esa funksiya biror narsani **hisoblab, natijani qaytarishi** kerak — shunda natijadan dasturning boshqa joyida foydalanish mumkin. `len()` ham, `input()` ham shunday: ular qiymat qaytaradi.

## return

`return` funksiya ishini tugatadi va ko'rsatilgan qiymatni chaqirilgan joyga qaytaradi:

```python
def kvadrat(son):
    return son * son

natija = kvadrat(7)
print(natija)
print(kvadrat(3) + kvadrat(4))
```

```output
49
25
```

`kvadrat(7)` ifodasi o'rniga go'yo `49` qo'yiladi. Shuning uchun natijani o'zgaruvchiga yozish, boshqa hisoblashlarda ishlatish yoki boshqa funksiyaga berish mumkin.

## print va return farqi

Bu ikkisini adashtirish — boshlovchilarning eng ko'p uchraydigan xatosi:

```python
def chiqar(x):
    print(x * 2)

def qaytar(x):
    return x * 2

a = chiqar(5)
b = qaytar(5)
print("a =", a)
print("b =", b)
```

```output
10
a = None
b = 10
```

`chiqar()` natijani ekranga yozdi, lekin hech narsa qaytarmadi — `return` bo'lmagan funksiya `None` (hech narsa) qaytaradi. `qaytar()` esa natijani ekranga yozmadi, lekin uni qaytardi va biz uni `b` ga saqladik.

!!! tip "Qaysi biri kerak?"
    Natija **ko'rsatish** uchun bo'lsa — `print()`. Natija **keyinroq ishlatilishi** kerak bo'lsa — `return`. Odatda hisoblovchi funksiyalar natijani qaytaradi, uni ekranga chiqarish esa funksiyani chaqirgan kodning ishi.

## return funksiyani to'xtatadi

`return` bajarilishi bilan funksiya darhol tugaydi — undan keyingi qatorlar bajarilmaydi. Bundan shartlarda foydalanish qulay:

```python
def baho_matni(baho):
    if baho == 5:
        return "a'lo"
    if baho == 4:
        return "yaxshi"
    if baho == 3:
        return "qoniqarli"
    return "qoniqarsiz"

for b in [5, 3, 2]:
    print(b, "-", baho_matni(b))
```

```output
5 - a'lo
3 - qoniqarli
2 - qoniqarsiz
```

## Ixtiyoriy argumentlar

Ba'zi ma'lumot har doim ham bo'lavermaydi. Bunday parametrga bo'sh standart qiymat beriladi va funksiya ichida tekshiriladi:

```python
def toliq_ism(ism, familiya, otasining_ismi=""):
    if otasining_ismi:
        return f"{familiya} {ism} {otasining_ismi}"
    return f"{familiya} {ism}"

print(toliq_ism("Aziza", "Karimova"))
print(toliq_ism("Bobur", "Aliyev", "Rustamovich"))
```

```output
Karimova Aziza
Aliyev Bobur Rustamovich
```

## Bir nechta qiymat qaytarish

`return` dan keyin vergul bilan bir nechta qiymat yozilsa, funksiya ularni **tuple** ko'rinishida qaytaradi. Natijani darhol bir nechta o'zgaruvchiga yoyish mumkin:

```python
def min_max(sonlar):
    return min(sonlar), max(sonlar)

eng_kichik, eng_katta = min_max([7, 2, 9, 4])
print(eng_kichik, eng_katta)
print(min_max([1, 5]))
```

```output
2 9
(1, 5)
```

## Lug'at qaytarish

Funksiya istalgan turdagi qiymatni — ro'yxat, lug'at va boshqalarni qaytarishi mumkin:

```python
def oquvchi_yarat(ism, sinf, ball=None):
    oquvchi = {"ism": ism, "sinf": sinf}
    if ball is not None:
        oquvchi["ball"] = ball
    return oquvchi

print(oquvchi_yarat("Aziza", "7-A"))
print(oquvchi_yarat("Bobur", "7-B", ball=88))
```

```output
{'ism': 'Aziza', 'sinf': '7-A'}
{'ism': 'Bobur', 'sinf': '7-B', 'ball': 88}
```

`None` — «qiymat yo'q» degan maxsus qiymat. `ball is not None` — «ball berilganmi?» degan tekshiruv. Bu yerda `if ball:` yozish xato bo'lardi: unda `0` ball ham «berilmagan» deb hisoblanib qolardi.

## Funksiya va while tsikli

Funksiyalarni avvalgi darslarda o'rgangan hamma narsa bilan birga ishlatish mumkin:

```python
def salomlash(ism):
    return f"Salom, {ism.title()}! Klubimizga xush kelibsiz."

while True:
    ism = input("Ismingiz (chiqish: q): ")
    if ism == "q":
        break
    print(salomlash(ism))
```

```stdin
aziza
bobur
q
```

```output
Ismingiz (chiqish: q): aziza
Salom, Aziza! Klubimizga xush kelibsiz.
Ismingiz (chiqish: q): bobur
Salom, Bobur! Klubimizga xush kelibsiz.
Ismingiz (chiqish: q): q
```

## Funksiyadan funksiya chaqirish

Qaytarilgan qiymat boshqa funksiyaga argument bo'lishi mumkin. Masalan, to'g'ri burchakli uchburchakning gipotenuzasi:

```python
def kvadrat(x):
    return x * x

def gipotenuza(a, b):
    return (kvadrat(a) + kvadrat(b)) ** 0.5

print(gipotenuza(3, 4))
```

```output
5.0
```

`** 0.5` — kvadrat ildiz olishning yana bir usuli.

## O'zgaruvchilar ko'rinish sohasi

Funksiya **ichida** yaratilgan o'zgaruvchi faqat shu funksiya ichida mavjud — u **lokal** o'zgaruvchi. Funksiya tugashi bilan u yo'qoladi:

```python
def hisobla():
    natija = 42
    print("Ichkarida:", natija)

hisobla()
print(natija)
```

```output
Ichkarida: 42
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    print(natija)
          ^^^^^^
NameError: name 'natija' is not defined
```

Funksiyadan **tashqarida** yaratilgan (**global**) o'zgaruvchini funksiya ichida o'qish mumkin:

```python
BONUS = 10

def yakuniy_ball(ball):
    return ball + BONUS

print(yakuniy_ball(80))
```

```output
90
```

Lekin global o'zgaruvchiga funksiya ichida qiymat berib bo'lmaydi — Python uni yangi lokal o'zgaruvchi deb tushunadi va xato beradi:

```python
hisob = 0

def oshir():
    hisob = hisob + 1

oshir()
```

```output
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    oshir()
    ~~~~~^^
  File "<kod>", line 4, in oshir
    hisob = hisob + 1
            ^^^^^
UnboundLocalError: cannot access local variable 'hisob' where it is not associated with a value
```

To'g'ri yo'l — qiymatni parametr orqali berib, natijani qaytarish: `def oshir(hisob): return hisob + 1` va `hisob = oshir(hisob)`.

!!! info "global kalit so'zi"
    Funksiya ichida `global hisob` deb yozilsa, global o'zgaruvchini o'zgartirish mumkin bo'ladi. Lekin bu usuldan qochgan ma'qul: qaysi funksiya qaysi o'zgaruvchini o'zgartirayotganini kuzatish qiyinlashadi. Ma'lumotni parametr orqali bering va `return` bilan qaytaring.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f():
|     return 5
| print(f() + 1)
- `5`
+ `6`
- `51`
- `None`

? Bu kod nimani chiqaradi?
| def f():
|     print("A")
| x = f()
| print(x)
- `A` va `A`
+ `A` va `None`
- Faqat `None`
- Xato chiqadi
> `f()` ekranga `A` ni chiqardi, lekin hech narsa qaytarmadi — `x` ga `None` yozildi.

? Bu kod nimani chiqaradi?
| def f():
|     return 1
|     print("B")
| print(f())
+ `1`
- `B` va `1`
- `1` va `B`
- `None`
> `return` dan keyingi qator hech qachon bajarilmaydi.

? Bu kod nimani chiqaradi?
| def f():
|     return 1, 2
| a, b = f()
| print(b)
- `1`
+ `2`
- `(1, 2)`
- Xato chiqadi

? Bu kod nimani chiqaradi?
| x = 5
| def f():
|     x = 10
| f()
| print(x)
+ `5`
- `10`
- `None`
- Xato chiqadi
> Funksiya ichidagi `x = 10` — yangi lokal o'zgaruvchi; global `x` o'zgarmadi.

? `return` ko'rsatilmagan funksiya nima qaytaradi?
- `0`
- `""`
+ `None`
- `False`
```

## Mashqlar

### 1. Juftmi?

`juftmi(n)` funksiyasi son juft bo'lsa `True`, toq bo'lsa `False` qaytarsin. Uni `[4, 7, 10, 13]` ro'yxatidagi sonlar bilan sinang.

```solution
def juftmi(n):
    return n % 2 == 0

for son in [4, 7, 10, 13]:
    print(son, juftmi(son))
```

### 2. Eng kattasi

`max()` dan foydalanmasdan, uchta sonning eng kattasini qaytaradigan `eng_kattasi(a, b, c)` funksiyasini yozing.

```solution
def eng_kattasi(a, b, c):
    natija = a
    if b > natija:
        natija = b
    if c > natija:
        natija = c
    return natija

print(eng_kattasi(3, 9, 5))
print(eng_kattasi(-1, -7, -3))
```

### 3. Baho

`baho(ball)` funksiyasi 100 ballik natijani 5 ballik bahoga aylantirib qaytarsin: 86+ → 5, 71–85 → 4, 56–70 → 3, qolgani → 2. Funksiyani `[95, 72, 56, 30]` ballari bilan sinab ko'ring.

```solution
def baho(ball):
    if ball >= 86:
        return 5
    if ball >= 71:
        return 4
    if ball >= 56:
        return 3
    return 2

for b in [95, 72, 56, 30]:
    print(f"{b} ball -> {baho(b)}")
```

### 4. Statistika

`statistika(sonlar)` funksiyasi ro'yxatdagi eng kichik, eng katta va o'rtacha qiymatni (2 xona aniqlikda) qaytarsin. Natijani uchta o'zgaruvchiga yoyib, chiqaring.

```solution
def statistika(sonlar):
    ortacha = round(sum(sonlar) / len(sonlar), 2)
    return min(sonlar), max(sonlar), ortacha

kichik, katta, ortacha = statistika([12, 7, 25, 18, 3])
print("Eng kichik:", kichik)
print("Eng katta:", katta)
print("O'rtacha:", ortacha)
```

### 5. Faktorial

`faktorial(n)` funksiyasi `n!` ni (1 · 2 · ... · n) tsikl yordamida hisoblab qaytarsin. `0! = 1` ekanini unutmang. 0 dan 6 gacha sonlarning faktorialini chiqaring.

```solution
def faktorial(n):
    natija = 1
    for i in range(2, n + 1):
        natija *= i
    return natija

for n in range(7):
    print(f"{n}! = {faktorial(n)}")
```

### 6. Palindrom

`palindrommi(soz)` funksiyasi so'z ikki tomondan bir xil o'qilsa `True` qaytarsin: `kiyik`, `Anna`, `qozoq` — palindrom. Katta-kichik harf farqlanmasin.

```solution
def palindrommi(soz):
    soz = soz.lower()
    return soz == soz[::-1]

for soz in ["kiyik", "Anna", "qozoq", "kitob"]:
    print(soz, palindrommi(soz))
```
