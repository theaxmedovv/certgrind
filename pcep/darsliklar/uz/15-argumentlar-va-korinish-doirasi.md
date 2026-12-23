---
title: Argumentlar va ko'rinish doirasi
section: 4.2
summary: Parametr va argument, pozitsion va kalit so'zli argumentlar, standart qiymatlar, lokal va global o'zgaruvchilar, global kalit so'zi
minutes: 15
---

Funksiya tashqi dunyo bilan ikki yo'l bilan bog'lanadi: **argumentlar** orqali qiymat oladi va **ko'rinish doirasi** (scope) orqali tashqi o'zgaruvchilarni ko'radi. Ikkala mavzuda ham imtihonda xato chiqaradigan kodlar ko'p uchraydi.

## Parametr va argument

**Parametr** — funksiya e'lonidagi nom (`def intro(name, age)` dagi `name` va `age`). **Argument** — chaqiruvda beriladigan qiymat (`intro("Ann", 15)` dagi `"Ann"` va `15`). Argumentlarni uch xil berish mumkin:

- **Pozitsion** — tartib bo'yicha: birinchi argument birinchi parametrga.
- **Kalit so'zli** (keyword) — nom bo'yicha: `age=16`. Tartib muhim emas.
- **Aralash** — avval pozitsionlar, keyin kalit so'zlilar.

```python
def intro(name, age):
    print(name, "is", age)

intro("Ann", 15)
intro(age=16, name="Bob")
intro("Cid", age=17)
```

```output
Ann is 15
Bob is 16
Cid is 17
```

## Argumentlar bilan bog'liq xatolar

Bitta parametrga ikki marta qiymat berib bo'lmaydi:

```python
def intro(name, age):
    print(name, "is", age)

intro("Ann", name="Bob")
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    intro("Ann", name="Bob")
    ~~~~~^^^^^^^^^^^^^^^^^^^
TypeError: intro() got multiple values for argument 'name'
```

Argument yetmasa yoki ortiqcha bo'lsa ham `TypeError` chiqadi:

```python
def add(a, b):
    return a + b

print(add(1))
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    print(add(1))
          ~~~^^^
TypeError: add() missing 1 required positional argument: 'b'
```

```python
def add(a, b):
    return a + b

print(add(1, 2, 3))
```

```output
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    print(add(1, 2, 3))
          ~~~^^^^^^^^^
TypeError: add() takes 2 positional arguments but 3 were given
```

Kalit so'zli argumentdan **keyin** pozitsion argument yozish esa sintaksis xatosi. Bunday kod umuman ishga tushmaydi:

```py
add(a=1, 2)          # SyntaxError
```

## Standart qiymatlar

Parametrga standart (default) qiymat berish mumkin. Argument berilmasa, shu qiymat ishlatiladi. Standart qiymatli parametrlar **oxirida** turishi kerak: `def f(a=1, b)` sintaksis xatosi.

```python
def power(base, exp=2):
    return base ** exp

print(power(3), power(3, 3), power(exp=0, base=5))
```

```output
9 27 1
```

## Ko'rinish doirasi: lokal va global

Funksiyadan tashqarida yaratilgan o'zgaruvchi **global**. Uni funksiya ichida **o'qish** mumkin:

```python
x = 10

def show():
    print("inside:", x)

show()
```

```output
inside: 10
```

Funksiya ichida nomga qiymat **berilsa**, u **lokal** o'zgaruvchi bo'ladi. U global o'zgaruvchini «yashiradi» (shadowing) va unga ta'sir qilmaydi:

```python
x = 10

def change():
    x = 99
    print("inside:", x)

change()
print("outside:", x)
```

```output
inside: 99
outside: 10
```

Lokal o'zgaruvchi funksiya tugagach yo'qoladi. Uni tashqarida ishlatib bo'lmaydi:

```python
def make():
    secret = 42

make()
print(secret)
```

```output
Traceback (most recent call last):
  File "<kod>", line 5, in <module>
    print(secret)
          ^^^^^^
NameError: name 'secret' is not defined
```

Parametrlar ham lokal o'zgaruvchilar. Parametr nomi global nom bilan bir xil bo'lsa, funksiya ichida parametr ishlatiladi:

```python
x = 1

def f(x):
    x = x + 5
    return x

print(f(10), x)
```

```output
15 1
```

## UnboundLocalError va global

Python funksiyani bajarishdan oldin nomlarni tekshiradi: funksiyaning **istalgan joyida** nomga qiymat berilsa, u butun funksiyada lokal hisoblanadi. Shuning uchun quyidagi kod xato beradi: o'ng tomondagi `count` ham lokal, lekin unga hali qiymat berilmagan.

```python
count = 0

def inc():
    count = count + 1

inc()
```

```output
Traceback (most recent call last):
  File "<kod>", line 6, in <module>
    inc()
    ~~~^^
  File "<kod>", line 4, in inc
    count = count + 1
            ^^^^^
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

Global o'zgaruvchini funksiya ichida **o'zgartirish** uchun `global` kalit so'zi ishlatiladi:

```python
count = 0

def inc():
    global count
    count += 1

inc()
inc()
print(count)
```

```output
2
```

## Ro'yxatni argument sifatida berish

Funksiyaga ro'yxat berilsa, parametr **xuddi o'sha ro'yxatga** qarab turadi. Funksiya ro'yxatni o'zgartirsa (`append`, `lst[i] = …`), o'zgarish tashqarida ham ko'rinadi. Parametrga **yangi** ro'yxat berish esa tashqaridagi ro'yxatga ta'sir qilmaydi:

```python
def add_item(items):
    items.append(4)

def replace(items):
    items = [0]

nums = [1, 2, 3]
add_item(nums)
replace(nums)
print(nums)
```

```output
[1, 2, 3, 4]
```

## Qanday yechiladi?

**Argument savollarida** jadval tuzing: avval pozitsion argumentlarni tartib bo'yicha joylang, keyin kalit so'zlilarni nomi bo'yicha, qolgan bo'sh joylarga standart qiymatlarni yozing. Biror parametr ikki marta to'lsa yoki bo'sh qolsa, javob `TypeError`.

```python
def f(a, b=3, c=5):
    return a + b * c

print(f(1), f(1, 2), f(1, c=0), f(c=1, a=2))
```

```output
16 11 1 5
```

| Chaqiruv | `a` | `b` | `c` | `a + b * c` |
|---|---|---|---|---|
| `f(1)` | 1 | 3 | 5 | 16 |
| `f(1, 2)` | 1 | 2 | 5 | 11 |
| `f(1, c=0)` | 1 | 3 | 0 | 1 |
| `f(c=1, a=2)` | 2 | 3 | 1 | 5 |

**Ko'rinish doirasi savollarida** har bir funksiya uchun so'rang: *«bu nomga funksiya ichida qiymat berilyaptimi?»* Berilsa va `global` bo'lmasa, nom butun funksiya bo'ylab lokal. Berilmasa, global o'zgaruvchi o'qiladi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Kalit so'zli argumentdan keyin pozitsion argument → `SyntaxError`.
    - Standart qiymatli parametrdan keyin standart qiymatsiz parametr → `SyntaxError`.
    - Bitta parametrga ikki marta qiymat berish → `TypeError`.
    - Funksiya ichida qiymat berilgan nom lokal. Undan oldin uni o'qishga urinish → `UnboundLocalError`.
    - Global o'zgaruvchini o'zgartirish uchun `global` kerak, o'qish uchun esa kerak emas.
    - Funksiya ichidagi `append` tashqaridagi ro'yxatni o'zgartiradi.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| def f(a, b=2):
|     return a * b
| print(f(b=3, a=2))
- `4`
+ `6`
- `5`
- `TypeError` xatosi
> Kalit so'zli argumentlarda tartib muhim emas: a = 2, b = 3, natija 6.

? Bu kod nimani chiqaradi?
| def f(lst):
|     lst[0] = 0
| a = [5, 6]
| f(a)
| print(a)
- `[5, 6]`
+ `[0, 6]`
- `[0, 5, 6]`
- `None`
> `lst` va `a` bitta ro'yxatga qarab turadi, shuning uchun o'zgarish tashqarida ham ko'rinadi.

? Bu kod nimani chiqaradi?
| x = 1
| def f():
|     x = 2
|     return x
| print(f(), x)
- `2 2`
+ `2 1`
- `1 1`
- `1 2`
> Funksiya ichidagi `x` lokal. Global `x` 1 bo'lib qoladi.

? Bu kod nimani chiqaradi?
| x = 1
| def f():
|     global x
|     x = 5
| f()
| print(x)
- `1`
+ `5`
- `None`
- `NameError` xatosi
> `global x` tufayli funksiya global o'zgaruvchini o'zgartiradi.

? Bu kod ishga tushirilsa, nima bo'ladi?
| def f(a, b):
|     return a - b
| print(f(b=1, 5))
- `4`
- `-4`
- `TypeError` xatosi
+ `SyntaxError`: kod umuman ishga tushmaydi
> Kalit so'zli argumentdan keyin pozitsion argument yozish mumkin emas. Bu sintaksis xatosi.

? Bu kod nimani chiqaradi?
| def f(a, b):
|     return a // b
| print(f(b=2, a=7))
- `0`
+ `3`
- `3.5`
- `2`
> a = 7, b = 2. 7 // 2 = 3.
```
