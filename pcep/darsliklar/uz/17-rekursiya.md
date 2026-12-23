---
title: Rekursiya
section: 4.3
summary: O'zini chaqiradigan funksiyalar: asos holat, chaqiruvlar zanjiri, print tartibi, RecursionError va rekursiv kodni qo'lda hisoblash
minutes: 12
---

**Rekursiya** — funksiyaning o'zini o'zi chaqirishi. Katta masala shu masalaning kichikroq nusxasi orqali yechiladi: masalan, 5! = 5 · 4!. Imtihonda rekursiv funksiyani qo'lda hisoblash va cheksiz rekursiyani tanib olish so'raladi. Bu mavzu exception'lar bilan bitta bo'limda (4.3), chunki rekursiya noto'g'ri yozilsa, `RecursionError` chiqadi.

## Rekursiya qanday ishlaydi

Har qanday to'g'ri rekursiv funksiyada ikki qism bor:

1. **Asos holat** (base case) — funksiya o'zini chaqirmasdan javob qaytaradigan shart.
2. **Rekursiv qadam** — funksiya o'zini **kichikroq** argument bilan chaqiradi va shu bilan asos holatga yaqinlashadi.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
```

```output
120
```

## Chaqiruvlar zanjiri

`factorial(4)` ni hisoblaganda chaqiruvlar «pastga» tushadi, keyin natijalar «yuqoriga» qaytadi:

```text
factorial(4) = 4 * factorial(3)
                   factorial(3) = 3 * factorial(2)
                                      factorial(2) = 2 * factorial(1)
                                                         factorial(1) = 1
                                      factorial(2) = 2 * 1 = 2
                   factorial(3) = 3 * 2 = 6
factorial(4) = 4 * 6 = 24
```

Har bir chaqiruv o'z `n` ini saqlaydi va ichki chaqiruv tugashini kutadi.

## print qayerda turishi muhim

Rekursiv chaqiruvdan **oldin** chop etilgan narsa chaqiruvlar «pastga» tushayotganda chiqadi:

```python
def count_down(n):
    if n == 0:
        print("go!")
        return
    print(n)
    count_down(n - 1)

count_down(3)
```

```output
3
2
1
go!
```

Rekursiv chaqiruvdan **keyin** chop etilgan narsa esa chaqiruvlar «yuqoriga» qaytayotganda, ya'ni **teskari tartibda** chiqadi:

```python
def show(n):
    if n > 0:
        show(n - 1)
        print(n, end=" ")

show(4)
print()
```

```output
1 2 3 4
```

## Bir nechta rekursiv chaqiruv

Funksiya o'zini bir necha marta chaqirishi mumkin. Mashhur misol — Fibonachchi sonlari: har bir son oldingi ikkitasining yig'indisi.

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(8)])
```

```output
[0, 1, 1, 2, 3, 5, 8, 13]
```

Bu chiroyli, lekin sekin: `fib(n)` bir xil qiymatlarni qayta-qayta hisoblaydi.

Har qanday rekursiyani tsikl bilan ham yozish mumkin. Sonning raqamlari yig'indisi:

```python
def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)

print(digit_sum(2024))
```

```output
8
```

```python
def total_rec(n):
    if n == 0:
        return 0
    return n + total_rec(n - 1)

def total_loop(n):
    s = 0
    for i in range(1, n + 1):
        s += i
    return s

print(total_rec(10), total_loop(10))
```

```output
55 55
```

## RecursionError

Asos holat bo'lmasa yoki unga hech qachon yetib bo'lmasa, funksiya o'zini cheksiz chaqiradi. Python chaqiruvlar chuqurligini cheklaydi (odatda taxminan 1000 ta) va chegaradan oshganda `RecursionError` chiqaradi:

```python
def forever(n):
    return forever(n + 1)

forever(1)
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    forever(1)
    ~~~~~~~^^^
  File "<kod>", line 2, in forever
    return forever(n + 1)
  File "<kod>", line 2, in forever
    return forever(n + 1)
  File "<kod>", line 2, in forever
    return forever(n + 1)
  [Previous line repeated 995 more times]
RecursionError: maximum recursion depth exceeded
```

`RecursionError` ham oddiy exception, uni `try … except` bilan ushlash mumkin:

```python
def forever(n):
    return forever(n + 1)

try:
    forever(1)
except RecursionError:
    print("too deep")
```

```output
too deep
```

## Qanday yechiladi?

**Almashtirish usuli:** chaqiruvni uning ta'rifi bilan almashtirib, asos holatga yetguncha yozib boring. Keyin natijani hisoblang.

```python
def f(n):
    if n == 0:
        return 0
    return n + f(n - 2)

print(f(6))
```

```output
12
```

f(6) = 6 + f(4) = 6 + 4 + f(2) = 6 + 4 + 2 + f(0) = 6 + 4 + 2 + 0 = **12**.

Har doim tekshiring: **asos holatga yetib boriladimi?** Shu funksiyaga toq son bersangiz, `n` 1, −1, −3 … bo'lib ketadi va hech qachon 0 ga teng bo'lmaydi:

```python
def f(n):
    if n == 0:
        return 0
    return n + f(n - 2)

print(f(5))
```

```output
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    print(f(5))
          ~^^^
  File "<kod>", line 4, in f
    return n + f(n - 2)
               ~^^^^^^^
  File "<kod>", line 4, in f
    return n + f(n - 2)
               ~^^^^^^^
  File "<kod>", line 4, in f
    return n + f(n - 2)
               ~^^^^^^^
  [Previous line repeated 995 more times]
RecursionError: maximum recursion depth exceeded
```

Yana bir tuzoq — rekursiv chaqiruv natijasini `return` qilishni unutish:

```python
def total(n):
    if n == 0:
        return 0
    n + total(n - 1)

print(total(3))
```

```output
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    print(total(3))
          ~~~~~^^^
  File "<kod>", line 4, in total
    n + total(n - 1)
        ~~~~~^^^^^^^
  File "<kod>", line 4, in total
    n + total(n - 1)
    ~~^~~~~~~~~~~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'
```

Oxirgi qatorda `return` yo'q. `total(1)` 1 + 0 ni hisoblaydi, lekin natijani qaytarmaydi, ya'ni `None` qaytaradi. Keyin `total(2)` `2 + None` ni hisoblamoqchi bo'ladi va `TypeError` chiqadi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Asos holat bo'lmasa yoki unga yetib bo'lmasa, `RecursionError` chiqadi.
    - Rekursiv chaqiruvdan oldingi `print` to'g'ri tartibda, keyingisi esa teskari tartibda chiqadi.
    - Rekursiv natija `return` qilinmasa, funksiya `None` qaytaradi.
    - `RecursionError` — exception, uni ushlash mumkin.
    - Har bir chaqiruv o'z lokal o'zgaruvchilariga ega.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f(n):
|     if n == 1:
|         return 1
|     return n * f(n - 1)
| print(f(4))
- `10`
+ `24`
- `4`
- `RecursionError` xatosi
> 4 · 3 · 2 · 1 = 24.

? Bu kod nimani chiqaradi?
| def f(n):
|     if n <= 0:
|         return 0
|     return n + f(n - 3)
| print(f(7))
- `7`
- `11`
+ `12`
- `RecursionError` xatosi
> f(7) = 7 + f(4) = 7 + 4 + f(1) = 7 + 4 + 1 + f(−2) = 12 + 0 = 12.

? Bu kod nimani chiqaradi?
| def f(n):
|     if n > 0:
|         print(n, end="")
|         f(n - 1)
| f(3)
+ `321`
- `123`
- `3210`
- `3`
> `print` rekursiv chaqiruvdan oldin turibdi, shuning uchun sonlar kamayish tartibida chiqadi.

? Bu kod nimani chiqaradi?
| def f(n):
|     if n > 0:
|         f(n - 1)
|         print(n, end="")
| f(3)
- `321`
+ `123`
- `0123`
- `3`
> `print` chaqiruvdan keyin turibdi: eng ichki chaqiruv birinchi chop etadi.

? Bu kod nimani chiqaradi?
| def f(n):
|     return f(n - 1) + 1
| print(f(3))
- `3`
- `4`
- `0`
+ `RecursionError` xatosi
> Asos holat yo'q: funksiya o'zini cheksiz chaqiradi.

? Har bir to'g'ri rekursiv funksiyada nima bo'lishi shart?
+ Asos holat: rekursiyani to'xtatadigan shart
- Kamida ikkita parametr
- `return` ichida `print`
- Global o'zgaruvchi
> Asos holat bo'lmasa, funksiya o'zini cheksiz chaqiradi va `RecursionError` chiqadi.
```
