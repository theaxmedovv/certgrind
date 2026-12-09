---
title: Funksiyalar
part: funksiyalar
summary: Funksiya yaratish va chaqirish, parametr va argument, pozitsion va nomli argumentlar, standart qiymatlar, docstring va ko'p uchraydigan xatolar
minutes: 24
---

Biz allaqachon ko'plab funksiyalardan foydalandik: `print()`, `len()`, `input()`, `sorted()`. Ularni kimdir yozib qo'ygan, biz esa faqat nomini aytib chaqiramiz. Endi o'z funksiyalarimizni yaratishni o'rganamiz.

## Funksiya nima?

**Funksiya** — nom berilgan kod bloki. Uni bir marta yozib, dasturning istalgan joyida istalgancha chaqirish mumkin. Funksiyalar:

- **takrorlanishdan qutqaradi** — bir xil kodni har safar qayta yozish shart emas;
- **dasturni tartibli qiladi** — katta masala kichik, tushunarli qismlarga bo'linadi;
- **o'zgartirishni osonlashtiradi** — xatoni bitta joyda tuzatsangiz, u hamma joyda tuzaladi.

## Funksiya yaratish: def

```python
def salomlash():
    """Ekranga salom chiqaradi."""
    print("Assalomu alaykum!")
    print("Darsimizga xush kelibsiz.")

salomlash()
salomlash()
```

```output
Assalomu alaykum!
Darsimizga xush kelibsiz.
Assalomu alaykum!
Darsimizga xush kelibsiz.
```

- `def` (*define* — aniqlash) — funksiya yaratilayotganini bildiradi;
- `salomlash` — funksiya nomi (o'zgaruvchilar kabi nomlanadi);
- `()` — qavslar, keyinroq ular ichiga parametrlar yoziladi;
- `:` va undan keyingi chekinishli qatorlar — funksiya **tanasi**;
- `"""..."""` — **docstring**: funksiya nima qilishini tushuntiruvchi matn.

Funksiya yaratilganda uning tanasi **bajarilmaydi** — faqat eslab qolinadi. Tanasi funksiya **chaqirilganda** bajariladi: `salomlash()`. Qavslarni unutmang: `salomlash` deb yozish funksiyani chaqirmaydi.

## Parametr va argument

Funksiyaga ma'lumot berish uchun qavs ichiga **parametr** yoziladi:

```python
def salomlash(ism):
    print(f"Salom, {ism}!")

salomlash("Aziza")
salomlash("Bobur")
```

```output
Salom, Aziza!
Salom, Bobur!
```

- **parametr** — funksiya ta'rifidagi o'zgaruvchi: `ism`;
- **argument** — chaqirishda beriladigan aniq qiymat: `"Aziza"`.

Funksiya chaqirilganda argument parametrga yoziladi va tana ichida undan foydalaniladi.

## Pozitsion argumentlar

Parametrlar bir nechta bo'lsa, argumentlar ular bilan **tartibi bo'yicha** moslashtiriladi. Shuning uchun tartib muhim:

```python
def tanishtir(ism, yosh):
    print(f"{ism} {yosh} yoshda.")

tanishtir("Aziza", 13)
tanishtir(14, "Bobur")
```

```output
Aziza 13 yoshda.
14 Bobur yoshda.
```

Ikkinchi chaqiruvda argumentlar o'rni almashib ketdi — natija kulgili chiqdi.

## Nomli argumentlar

Argumentni parametr nomi bilan bersangiz, tartib ahamiyatsiz bo'ladi. Bu kodni tushunarliroq ham qiladi:

```python
def tanishtir(ism, yosh):
    print(f"{ism} {yosh} yoshda.")

tanishtir(yosh=14, ism="Bobur")
tanishtir("Dilnoza", yosh=12)
```

```output
Bobur 14 yoshda.
Dilnoza 12 yoshda.
```

Pozitsion va nomli argumentlarni aralashtirish mumkin, lekin pozitsionlar **oldin** yozilishi kerak: `tanishtir(ism="Ali", 13)` — xato.

## Standart qiymatlar

Parametrga **standart qiymat** berish mumkin. Chaqirishda shu argument berilmasa, standart qiymat ishlatiladi:

```python
def buyurtma(taom, soni=1, ichimlik="choy"):
    print(f"{soni} ta {taom} va {ichimlik}")

buyurtma("somsa")
buyurtma("manti", 5)
buyurtma("palov", ichimlik="kompot")
```

```output
1 ta somsa va choy
5 ta manti va choy
1 ta palov va kompot
```

Standart qiymatli parametrlar oddiy parametrlardan **keyin** yozilishi shart:

```python
def buyurtma(soni=1, taom):
    print(soni, taom)
```

```output
  File "<kod>", line 1
    def buyurtma(soni=1, taom):
                         ^^^^
SyntaxError: parameter without a default follows parameter with a default
```

## Docstring

Docstring funksiyaning «qo'llanmasi»: u nima qilishini, qanday parametrlar kutishini tushuntiradi. Uni `funksiya.__doc__` orqali yoki `help(funksiya)` bilan o'qish mumkin, VS Code esa funksiya nomi ustiga sichqoncha olib borilganda ko'rsatadi.

```python
def kvadrat_chiz(n):
    """n x n o'lchamli kvadratni # belgisidan chizadi."""
    for _ in range(n):
        print("# " * n)

kvadrat_chiz(3)
print(kvadrat_chiz.__doc__)
```

```output
# # #
# # #
# # #
n x n o'lchamli kvadratni # belgisidan chizadi.
```

Tsikl o'zgaruvchisi kerak bo'lmasa, uni `_` deb atash odat: «bu yerda qiymat muhim emas» degani.

## Funksiyalar bilan tartibli kod

Funksiyalar boshqa funksiyalarni chaqirishi mumkin. Kichik yordamchi funksiyalardan kattaroqlari yig'iladi:

```python
def chiziq(uzunlik=30, belgi="-"):
    print(belgi * uzunlik)

def sarlavha(matn):
    chiziq(belgi="=")
    print(matn.upper().center(30))
    chiziq(belgi="=")

sarlavha("Kunlik menyu")
print("Osh ............ 25 000")
print("Manti .......... 18 000")
chiziq()
```

```output
==============================
         KUNLIK MENYU
==============================
Osh ............ 25 000
Manti .......... 18 000
------------------------------
```

`center(30)` — matnni 30 belgilik joyning o'rtasiga joylaydi.

## Ko'p uchraydigan xatolar

**Argument berilmasa** (yoki ortiqcha berilsa) — `TypeError`:

```python
def salomlash(ism):
    print(f"Salom, {ism}!")

salomlash()
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    salomlash()
    ~~~~~~~~~^^
TypeError: salomlash() missing 1 required positional argument: 'ism'
```

**Funksiya yaratilishidan oldin chaqirilsa** — `NameError`. Python kodni yuqoridan pastga o'qiydi, shuning uchun funksiyalar odatda dastur boshida yoziladi:

```python
salom()

def salom():
    print("Salom!")
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    salom()
    ^^^^^
NameError: name 'salom' is not defined
```

!!! tip "Yaxshi funksiya"
    Har bir funksiya **bitta aniq ish** qilsin va nomi shu ishni aytsin: `chiziq_chiz`, `ortacha_hisobla`, `oquvchi_qosh`. Funksiya juda uzun bo'lib ketsa (20–30 qatordan ko'p), uni kichikroq funksiyalarga bo'ling.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f():
|     print("A")
| f()
| f()
- `A`
+ `A` va yana `A` (ikki qator)
- Hech narsa
- Xato chiqadi

? `def salom(ism):` va `salom("Ali")` qatorlarida `"Ali"` nima deb ataladi?
- Parametr
+ Argument
- Docstring
- Funksiya nomi

? Bu kod nimani chiqaradi?
| def f(a, b=2):
|     print(a + b)
| f(3)
- `3`
+ `5`
- `32`
- Xato chiqadi
> `b` berilmadi, shuning uchun standart qiymat — `2` ishlatildi.

? Bu kod nimani chiqaradi?
| def f(a, b):
|     print(a - b)
| f(b=1, a=5)
- `-4`
+ `4`
- `51`
- Xato chiqadi
> Nomli argumentlar: `a = 5`, `b = 1`.

? Bu kod qanday natija beradi?
| def f(x):
|     print(x)
| f()
- `None`
- `x`
+ `TypeError` xatosi
- Hech narsa chiqmaydi
> `x` parametriga argument berilmadi.

? Funksiya tanasi qachon bajariladi?
- `def` qatori o'qilganda
+ Funksiya chaqirilganda
- Dastur tugaganda
- Faqat docstring bo'lsa
```

## Mashqlar

### 1. Chiziq

`chiziq(n)` funksiyasini yozing: u `n` ta `-` belgisidan iborat chiziq chiqarsin. Uni 5, 10 va 20 bilan chaqiring.

```solution
def chiziq(n):
    print("-" * n)

chiziq(5)
chiziq(10)
chiziq(20)
```

### 2. Tanishtiruv

`tanishtir(ism, yosh, shahar="Toshkent")` funksiyasini yozing: u `Aziza, 13 yosh, Toshkent` ko'rinishida chiqarsin. Uni uch xil usulda chaqiring: shaharsiz, shahar bilan va faqat nomli argumentlar bilan.

```solution
def tanishtir(ism, yosh, shahar="Toshkent"):
    print(f"{ism}, {yosh} yosh, {shahar}")

tanishtir("Aziza", 13)
tanishtir("Bobur", 14, "Namangan")
tanishtir(shahar="Nukus", ism="Dilnoza", yosh=12)
```

### 3. Ko'paytirish jadvali

`jadval(son, gacha=10)` funksiyasi `son` uchun 1 dan `gacha` gacha ko'paytirish jadvalini chiqarsin. `jadval(7)` va `jadval(12, 5)` deb chaqiring.

```solution
def jadval(son, gacha=10):
    for i in range(1, gacha + 1):
        print(f"{son} x {i} = {son * i}")

jadval(7)
jadval(12, 5)
```

### 4. Ramka

`ramka(matn, belgi="*")` funksiyasi matnni belgilardan iborat ramkaga olib chiqarsin:

```output
**********
* Salom! *
**********
```

Ramka uzunligi matn uzunligiga qarab o'zgarsin.

```solution
def ramka(matn, belgi="*"):
    uzunlik = len(matn) + 4
    print(belgi * uzunlik)
    print(f"{belgi} {matn} {belgi}")
    print(belgi * uzunlik)

ramka("Salom!")
ramka("Python zo'r til", "#")
```

### 5. Sevimli kitob

`sevimli_kitob(nomi, muallif)` funksiyasini yozing va uni nomli argumentlar bilan chaqiring. Natija: `Mening sevimli kitobim — «O'tkan kunlar», muallifi Abdulla Qodiriy.`

```solution
def sevimli_kitob(nomi, muallif):
    """Sevimli kitob haqida gap chiqaradi."""
    print(f"Mening sevimli kitobim — «{nomi}», muallifi {muallif}.")

sevimli_kitob(muallif="Abdulla Qodiriy", nomi="O'tkan kunlar")
```
