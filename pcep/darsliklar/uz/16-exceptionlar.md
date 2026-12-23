---
title: Exception'lar: try, except va xatolar ierarxiyasi
section: 4.3
summary: try/except/else/finally, bir nechta except va ularning tartibi, o'rnatilgan exception'lar ierarxiyasi, xatoning tarqalishi, raise va assert
minutes: 18
---

**Exception** (istisno) — dastur ishlayotganda yuz bergan xato: nolga bo'lish, mavjud bo'lmagan indeks, noto'g'ri tur va hokazo. Ushlanmagan exception dasturni to'xtatadi. `try … except` esa uni «ushlab», dasturni davom ettirishga imkon beradi. Imtihon savollari asosan **qaysi `except` ishlashi** va **nima chop etilishi** haqida.

## try va except

Xato chiqishi mumkin bo'lgan kod `try` blokiga yoziladi. Xato chiqsa, `try` ning **qolgan qismi tashlab ketiladi** va mos `except` bloki bajariladi. Keyin dastur `try` dan keyingi koddan davom etadi:

```python
try:
    n = int("abc")
    print("converted")
except ValueError:
    print("not a number")
print("program continues")
```

```output
not a number
program continues
```

`print("converted")` bajarilmadi: xato undan oldingi qatorda chiqdi.

## Bir nechta except

`except` lar **yuqoridan pastga** tekshiriladi va **birinchi mos keladigani** bajariladi. Bitta `except` da bir nechta xato turini tuple bilan berish mumkin. Turi ko'rsatilmagan `except:` istalgan xatoni ushlaydi va **oxirida** turishi kerak.

```python
def check(value):
    try:
        print(10 / value)
    except ZeroDivisionError:
        print("division by zero")
    except (TypeError, ValueError):
        print("bad type")
    except:
        print("something else")

check(5)
check(0)
check("x")
```

```output
2.0
division by zero
bad type
```

## else va finally

- `else` — `try` blokida **xato chiqmagan** bo'lsa bajariladi.
- `finally` — **har doim** bajariladi: xato chiqsa ham, chiqmasa ham, xato ushlanmasa ham.

```python
for value in ["5", "five"]:
    try:
        n = int(value)
    except ValueError:
        print("error")
    else:
        print("ok", n)
    finally:
        print("done")
```

```output
ok 5
done
error
done
```

## Exception'lar ierarxiyasi

O'rnatilgan exception'lar daraxt ko'rinishida tuzilgan: har bir xato turi o'zidan yuqoridagi turning «bolasi».

```text
BaseException
 ├── SystemExit
 ├── KeyboardInterrupt
 └── Exception
      ├── ArithmeticError
      │    ├── ZeroDivisionError
      │    └── OverflowError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── TypeError
      ├── ValueError
      ├── NameError
      └── AssertionError
```

Asosiy qoida: **«ota» turdagi `except` uning barcha «bolalari»ni ham ushlaydi.** `except ArithmeticError` `ZeroDivisionError` ni, `except LookupError` esa `IndexError` va `KeyError` ni ushlaydi. Shuning uchun `except` lar tartibi muhim: «ota» birinchi tursa, undan keyingi «bola» `except` hech qachon ishlamaydi.

```python
try:
    print([1, 2][5])
except LookupError:
    print("LookupError caught it")
except IndexError:
    print("IndexError caught it")
```

```output
LookupError caught it
```

Qarindoshlikni `issubclass()` bilan tekshirish mumkin:

```python
print(issubclass(ZeroDivisionError, ArithmeticError))
print(issubclass(KeyError, LookupError), issubclass(ValueError, LookupError))
print(issubclass(KeyboardInterrupt, Exception))
```

```output
True
True False
False
```

`KeyboardInterrupt` (Ctrl+C) va `SystemExit` `Exception` ning bolasi **emas**, ular to'g'ridan-to'g'ri `BaseException` dan keladi. Shuning uchun `except Exception` ularni ushlamaydi, lekin oddiy xatolarning hammasini ushlaydi:

```python
try:
    x = {"a": 1}["b"]
except Exception:
    print("caught by Exception")
```

```output
caught by Exception
```

## Xatoning tarqalishi

Funksiya ichida chiqqan xato o'sha yerda ushlanmasa, u **chaqiruvchiga o'tadi**, undan keyingisiga va hokazo, toki uni biror `except` ushlaguncha yoki dastur to'xtaguncha. Bu xatoni funksiyadan **tashqarida** ushlash imkonini beradi:

```python
def divide(a, b):
    return a / b

def calc():
    print(divide(4, 0))
    print("not printed")

try:
    calc()
except ZeroDivisionError:
    print("handled outside")
```

```output
handled outside
```

## raise

`raise` bilan xatoni o'zingiz chiqarishingiz mumkin. `except … as e` esa xato obyektini o'zgaruvchiga oladi: uni chop etsangiz, xato matni chiqadi.

```python
def set_age(age):
    if age < 0:
        raise ValueError("age must be positive")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Error:", e)
```

```output
Error: age must be positive
```

`except` ichidagi argumentsiz `raise` ushlangan xatoni **qayta chiqaradi**, ya'ni uni yuqoriroqqa uzatadi:

```python
try:
    try:
        1 / 0
    except ZeroDivisionError:
        print("inner")
        raise
except ArithmeticError:
    print("outer")
```

```output
inner
outer
```

## assert

`assert shart` shart rost ekanini tekshiradi. Shart yolg'on bo'lsa, `AssertionError` chiqadi:

```python
x = 5
assert x > 0
print("passed")
assert x > 10
```

```output
passed
Traceback (most recent call last):
  File "<kod>", line 4, in <module>
    assert x > 10
           ^^^^^^
AssertionError
```

## Qanday yechiladi?

`try` li kodni quyidagi algoritm bilan bajaring:

1. `try` ni qatorma-qator bajaring. Xato chiqqan qatorda **to'xtang**: `try` ning qolgan qismi bajarilmaydi.
2. Xato turiga mos **birinchi** `except` ni toping. Ierarxiyani hisobga oling: ota tur bolasini ham ushlaydi.
3. Xato bo'lmasa — `else`. Har qanday holatda — `finally`.
4. Xato ushlanmagan bo'lsa, `finally` dan keyin u yuqoriga tarqaladi va dastur to'xtaydi.

```python
try:
    print("A")
    x = 1 / 0
    print("B")
except ValueError:
    print("C")
finally:
    print("D")
print("E")
```

```output
A
D
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    x = 1 / 0
        ~~^~~
ZeroDivisionError: division by zero
```

`A` chiqdi, keyin xato. `B` tashlab ketildi. `ValueError` mos emas, shuning uchun `C` yo'q. `finally` baribir ishladi (`D`). Xato ushlanmagani uchun dastur to'xtadi va `E` chiqmadi.

## Tuzoqlar

!!! warning "Ko'p uchraydigan xatolar"
    - Xatodan keyin `try` ning qolgan qismi bajarilmaydi, dastur esa xato chiqqan qatorga qaytmaydi.
    - Faqat **birinchi** mos `except` bajariladi. Ota tur oldin tursa, bola turdagi `except` ishlamaydi.
    - Turi ko'rsatilmagan `except:` oxirida turishi shart, aks holda bu sintaksis xatosi.
    - `else` faqat xato bo'lmaganda, `finally` esa har doim bajariladi.
    - `KeyboardInterrupt` va `SystemExit` `Exception` emas, `BaseException` ning bolalari.
    - `IndexError` va `KeyError` — `LookupError`, `ZeroDivisionError` esa `ArithmeticError`.

## O'zingizni tekshiring

```quiz
? Bu kod nimani chiqaradi?
| try:
|     print(int("7") + int("x"))
| except ValueError:
|     print("V")
| except:
|     print("E")
- `7`
+ `V`
- `E`
- `V` va `E`
> `int("x")` `ValueError` beradi. Birinchi mos `except` ishlaydi, qolganlari tekshirilmaydi.

? Bu kod nimani chiqaradi?
| try:
|     x = [1, 2, 3][3]
| except LookupError:
|     print("L")
| except IndexError:
|     print("I")
- `I`
+ `L`
- `L` va `I`
- `IndexError` xatosi
> `IndexError` — `LookupError` ning bolasi. Birinchi `except` uni ushlaydi.

? Bu kod nimani chiqaradi?
| try:
|     print("1")
| except:
|     print("2")
| else:
|     print("3")
| finally:
|     print("4")
- `1` va `4`
+ `1`, `3` va `4`
- `1`, `2`, `3` va `4`
- `1`, `2` va `4`
> Xato bo'lmadi: `except` o'tkazib yuboriladi, `else` va `finally` bajariladi.

? Qaysi exception `Exception` sinfining bolasi **emas**?
- `ZeroDivisionError`
- `KeyError`
+ `KeyboardInterrupt`
- `ValueError`
> `KeyboardInterrupt` to'g'ridan-to'g'ri `BaseException` dan keladi.

? Bu kod nimani chiqaradi?
| def f():
|     return 1 / 0
| try:
|     f()
| except ArithmeticError:
|     print("A")
| except ZeroDivisionError:
|     print("Z")
- `Z`
+ `A`
- `A` va `Z`
- `ZeroDivisionError` xatosi
> Xato funksiyadan tashqariga tarqaladi. `ArithmeticError` birinchi turibdi va u `ZeroDivisionError` ni ham ushlaydi.

? Bu kod nimani chiqaradi?
| try:
|     raise TypeError("t")
| except ValueError:
|     print("v")
| finally:
|     print("f")
- `v` va `f`
- Faqat `f`
+ `f`, keyin `TypeError` xatosi
- `TypeError` xatosi, `f` chiqmaydi
> `except ValueError` mos emas, xato ushlanmaydi. Lekin `finally` baribir bajariladi, keyin xato dasturni to'xtatadi.
```
