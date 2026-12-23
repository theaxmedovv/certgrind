---
title: Funksiyalar: def, return va None
section: 4.1
summary: Funksiya e'lon qilish va chaqirish, return va None, print bilan return farqi, bir nechta qiymat qaytarish, generatorlar va yield
minutes: 15
---

Funksiya — nomi bor kod bo'lagi. Uni bir marta yozib, istalgancha chaqirish mumkin. 4-modul imtihonning 28% ini tashkil qiladi, va uning katta qismi `return` bilan `print` farqiga hamda funksiya nima qaytarishiga bog'liq.

## Funksiya e'lon qilish va chaqirish

Funksiya `def` kalit so'zi bilan e'lon qilinadi: nomi, qavs ichida parametrlar va ikki nuqta. Tanasi chekinish bilan yoziladi. **E'lon qilish funksiyani ishga tushirmaydi**: uning tanasi faqat funksiya **chaqirilganda** bajariladi.

```python
def greet():
    print("Hello!")

greet()
greet()
```

```output
Hello!
Hello!
```

Python kodni yuqoridan pastga bajaradi, shuning uchun funksiyani **e'lon qilishdan oldin** chaqirib bo'lmaydi:

```python
show_menu()

def show_menu():
    print("menu")
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    show_menu()
    ^^^^^^^^^
NameError: name 'show_menu' is not defined
```

## return

`return` funksiya ishini **darhol tugatadi** va qiymatni chaqirilgan joyga qaytaradi. Chaqiruv ifodasi, masalan `square(4)`, shu qiymatga aylanadi. `return` dan keyingi qatorlar bajarilmaydi.

```python
def square(n):
    return n * n
    print("never printed")

print(square(4))
print(square(3) + square(2))
```

```output
16
13
```

## None — qaytarilmagan qiymat

Funksiyada `return` bo'lmasa yoki u qiymatsiz yozilsa (`return`), funksiya **`None`** qaytaradi:

```python
def no_return():
    x = 1

def bare_return():
    return

print(no_return(), bare_return())
```

```output
None None
```

Tsikl ichidagi `return` tsiklni ham, funksiyani ham to'xtatadi. Natija topilishi bilan funksiyadan chiqish uchun bu qulay:

```python
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
    return -1

print(first_even([3, 7, 8, 10]), first_even([1, 3]))
```

```output
8 -1
```

## print va return farqi

Bu imtihonning eng sevimli tuzog'i. `print` qiymatni **ekranga yozadi**, `return` esa uni **chaqiruvchiga qaytaradi**. Faqat `print` qiladigan funksiyaning natijasi `None` bo'ladi:

```python
def show(x):
    print("value:", x)

result = show(5)
print(result)
```

```output
value: 5
None
```

Natijani qaytarishni unutsangiz, keyinroq `None` bilan hisoblashga urinishda xato chiqadi:

```python
def half(n):
    n / 2

print(half(10) + 1)
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    print(half(10) + 1)
          ~~~~~~~~~^~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

## Bir nechta qiymat qaytarish

`return a, b` aslida **bitta tuple** qaytaradi. Uni darhol bir nechta o'zgaruvchiga yoyish mumkin:

```python
def min_max(a, b):
    if a < b:
        return a, b
    return b, a

print(min_max(7, 3))
low, high = min_max(7, 3)
print(low)
```

```output
(3, 7)
3
```

## Generatorlar va yield

Tanasida `yield` bo'lgan funksiya **generator** hisoblanadi. Uni chaqirganda tanasi darhol bajarilmaydi, buning o'rniga generator obyekti qaytadi. Undan qiymatlar **bittadan**, so'ralganda olinadi: `for` tsiklida yoki `list()` bilan. Har bir `yield` bitta qiymat beradi, keyin funksiya shu joyda «muzlab» turadi va keyingi so'rovda davom etadi.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x, end=" ")
print()
print(list(countdown(2)))
```

```output
3 2 1
[2, 1]
```

Generator **bir martalik**: qiymatlar tugagach, uni qayta aylanib bo'lmaydi.

```python
def numbers():
    print("start")
    yield 1
    print("middle")
    yield 2

gen = numbers()
print("created")
print(list(gen))
print(list(gen))
```

```output
created
start
middle
[1, 2]
[]
```

`numbers()` chaqirilganda hech narsa chiqmadi (`created` birinchi bo'ldi). Tana faqat `list(gen)` qiymatlarni so'raganda bajarildi. Ikkinchi `list(gen)` esa bo'sh, chunki generator tugagan.

## Qanday yechiladi?

Har bir chaqiruvni uch bosqichda hisoblang:

1. Argumentlarni parametrlarga bog'lang.
2. Tanani bajaring: nima **chop etiladi** (print), alohida yozib boring.
3. Chaqiruv o'rniga **qaytarilgan qiymatni** qo'ying (`return` bo'lmasa — `None`).

Ichma-ich chaqiruvlarda **ichkisi birinchi** hisoblanadi:

```python
def f(x):
    print(x, end=" ")
    return x * 2

print(f(f(1)))
```

```output
1 2 4
```

1. Ichki `f(1)`: `1 ` chop etiladi, 2 qaytadi.
2. Tashqi `f(2)`: `2 ` chop etiladi, 4 qaytadi.
3. `print(4)`: `4` va yangi qator. Hammasi bir qatorda: `1 2 4`.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - `return` siz funksiya `None` qaytaradi, hatto ichida `print` bo'lsa ham.
    - `return` dan keyingi kod bajarilmaydi.
    - `def` funksiyani faqat e'lon qiladi, chaqirmaydi.
    - Funksiyani e'lon qilishdan oldin chaqirsangiz, `NameError` chiqadi.
    - `return a, b` bitta tuple qaytaradi.
    - `yield` li funksiya chaqirilganda tanasi darhol bajarilmaydi, generator qaytadi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f(a):
|     a += 1
| print(f(1))
- `2`
+ `None`
- `1`
- `TypeError` xatosi
> Funksiyada `return` yo'q, shuning uchun u `None` qaytaradi.

? Bu kod nimani chiqaradi?
| def f():
|     return 1
|     return 2
| print(f() + f())
- `3`
+ `2`
- `4`
- `6`
> Birinchi `return` funksiyani tugatadi, ikkinchisiga navbat kelmaydi. 1 + 1 = 2.

? Bu kod nimani chiqaradi?
| def g(n):
|     for i in range(n):
|         if i == 2:
|             return i * 10
|     return -1
| print(g(5), g(2))
- `20 20`
+ `20 -1`
- `-1 -1`
- `40 -1`
> `g(5)` da `i` 2 ga yetadi va 20 qaytadi. `g(2)` da `i` faqat 0 va 1 bo'ladi, shuning uchun −1 qaytadi.

? Bu kod nimani chiqaradi?
| def gen():
|     yield 1
|     yield 2
| print(sum(gen()))
- `1`
- `2`
+ `3`
- `TypeError` xatosi
> Generator 1 va 2 ni beradi, `sum()` ularni qo'shadi.

? Bu kod nimani chiqaradi?
| def f(x):
|     print(x)
| f(f(3))
- `3` va `3`
+ `3` va `None`
- Faqat `3`
- `None` va `3`
> Ichki `f(3)` 3 ni chop etadi va `None` qaytaradi. Tashqi `f(None)` `None` ni chop etadi.

? Qaysi kalit so'z funksiyani generatorga aylantiradi?
+ `yield`
- `return`
- `def`
- `lambda`
> Tanasida `yield` bo'lgan har qanday funksiya generator hisoblanadi.
```
