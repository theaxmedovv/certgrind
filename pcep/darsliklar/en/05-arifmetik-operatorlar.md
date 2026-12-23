---
title: Arithmetic operators and priorities
section: 1.4
summary: The + - * / // % ** operators, floor division with negative numbers, priorities, shortcut operators, string operations and type casting
minutes: 15
---

Operators are the trickiest part of the exam. The questions look simple (`print(-7 // 2)`), but there is a trap inside. This lesson covers the arithmetic operators, their priorities and type casting. Relational, Boolean and bitwise operators are in the next lesson.

## Arithmetic operators

| Operator | Operation | Example | Result |
|---|---|---|---|
| `+` | addition | `7 + 2` | `9` |
| `-` | subtraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division | `7 / 2` | `3.5` |
| `//` | floor (integer) division | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | exponentiation | `7 ** 2` | `49` |

The most important rules:

- `/` **always returns a float**, even if the numbers divide evenly: `6 / 3` → `2.0`.
- `//` and `%` return an int if both operands are ints. If one of them is a float, the result is a float too: `7.0 // 2` → `3.0`.
- `**` also works with negative and fractional exponents: `2 ** -1` → `0.5`, `4 ** 0.5` → `2.0`.

```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)
print(6 / 3, 7.0 // 2, 2 ** -1, 4 ** 0.5)
```

```output
3.5 3 1 8
2.0 3.0 0.5 2.0
```

If an expression mixes ints and floats, the result is a float:

```python
print(2 + 3.0, 3 * 1.0, 10 - 2.5)
```

```output
5.0 3.0 7.5
```

## // and % with negative numbers

This is a favourite exam topic. `//` rounds the result **down**, towards minus infinity, not towards zero. So `-7 // 2` is not `-3` but `-4`: the nearest integer below −3.5 is −4.

`%` is computed like this: `a % b = a - (a // b) * b`. The sign of the result is always the same as the sign of the **divisor** (`b`).

```python
print(-7 // 2, 7 // -2, -7 % 3, 7 % -3)
```

```output
-4 -4 2 -2
```

Let's check: `-7 % 3` = −7 − (−7 // 3) · 3 = −7 − (−3) · 3 = −7 + 9 = **2**.

Dividing by zero (with `/`, `//` or `%`) raises a `ZeroDivisionError`.

## Priorities and binding

When an expression has several operators, they are evaluated in order of **priority**:

| Priority | Operators | Direction |
|---|---|---|
| 1 (highest) | `**` | right to left |
| 2 | `+x`, `-x` (unary plus and minus) | — |
| 3 | `*`, `/`, `//`, `%` | left to right |
| 4 (lowest) | `+`, `-` (binary) | left to right |

Parentheses `( )` are always evaluated first. Three important consequences:

1. `**` binds **from right to left**: `2 ** 3 ** 2` = `2 ** 9` = 512, not 64.
2. `**` is stronger than unary minus: `-2 ** 2` = `-(2 ** 2)` = −4. With parentheses, `(-2) ** 2` = 4.
3. Operators with the same priority are evaluated from left to right: `10 - 4 - 3` = 3, `100 / 10 / 5` = 2.0.

```python
print(2 ** 3 ** 2, -2 ** 2, (-2) ** 2)
print(10 - 4 - 3, 100 / 10 / 5, 2 + 3 * 4 ** 2)
```

```output
512 -4 4
3 2.0 50
```

## Shortcut operators

`x = x + 1` can be written more briefly as `x += 1`. There are also `-=`, `*=`, `/=`, `//=`, `%=` and `**=`. An important trap: the right-hand side is **fully evaluated first**. `x *= 2 + 1` means `x = x * (2 + 1)`, not `x = x * 2 + 1`.

```python
x = 4
x *= 2 + 1
print(x)
x //= 5
print(x)
x **= 3
print(x)
```

```output
12
2
8
```

## + and * with strings

For strings, `+` **joins** two strings (concatenation), and `*` with an integer **repeats** a string. Multiplying a string by 0 gives an empty string:

```python
print("Py" + "thon", "ha" * 3, 3 * "-", "ab" * 0 + "!")
```

```output
Python hahaha --- !
```

You cannot multiply a string by a string, or add a number to a string: that is a `TypeError`.

```python
print("5" * "5")
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("5" * "5")
          ~~~~^~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

## Type casting

| Function | What it does | Examples |
|---|---|---|
| `int()` | converts to an integer, **dropping** the fractional part | `int(3.99)` → `3`, `int(-3.99)` → `-3`, `int(" 7 ")` → `7` |
| `float()` | converts to a floating-point number | `float("2.5")` → `2.5`, `float(2)` → `2.0` |
| `str()` | converts to a string | `str(10)` → `"10"` |
| `bool()` | converts to a Boolean value | `0`, `0.0`, `""` → `False`, everything else `True` |

```python
print(int(3.99), int(-3.99), int(" 7 "), float("2.5"), str(10) + "1")
print(bool(0), bool(""), bool("0"), bool(-1), bool(0.0))
```

```output
3 -3 7 2.5 101
False False True True False
```

`int()` cannot convert a string that contains a decimal point:

```python
print(int("3.5"))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print(int("3.5"))
          ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```

## The accuracy of floats

A computer stores floating-point numbers in binary, so numbers like `0.1` are stored **approximately**. This leads to surprises:

```python
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(1 / 3)
```

```output
0.30000000000000004 False
0.3333333333333333
```

If the exam asks about this, there is one answer: **comparing floats with `==` is unreliable**.

## How to solve it

Evaluate the expression step by step. At each step find the operator with the **highest priority** and replace that part with its value:

```python
print(2 ** 2 ** 3 // 10 % 7 - 1)
```

```output
3
```

1. `**` is the strongest and goes from the right: `2 ** 3` = 8, then `2 ** 8` = 256.
2. `//` and `%` have the same level, left to right: `256 // 10` = 25, then `25 % 7` = 4.
3. The subtraction comes last: `4 - 1` = **3**.

Keep an eye on the type of the result too. Even one `/` in an expression makes the result a float:

```python
x = 1 + 2 * 3 / 2
print(x)
```

```output
4.0
```

`2 * 3` = 6 → `6 / 2` = 3.0 (a float!) → `1 + 3.0` = **4.0**.

## Common traps

!!! warning "Frequent mistakes"
    - `/` always gives a float: `4 / 2` → `2.0`.
    - `-7 // 2` → `-4`, because `//` rounds down. But `int(-3.5)` is `-3`, because `int()` simply drops the fractional part.
    - The sign of a `%` result follows the divisor: `-7 % 3` → `2`.
    - `2 ** 3 ** 2` → `512`, because `**` is evaluated from right to left.
    - `-2 ** 2` → `-4`, because `**` comes before unary minus.
    - `x *= 2 + 1` means `x = x * 3`.
    - `"5" * 3` → `"555"`, but `"5" + 3` is a `TypeError`.

## Check yourself

```quiz
? What is the output of the following code?
| print(-11 // 4)
- `-2`
+ `-3`
- `-2.75`
- `3`
> −11 / 4 = −2.75. `//` rounds down, so the answer is −3.

? What is the output of the following code?
| print(-11 % 4)
- `-3`
- `3`
+ `1`
- `-1`
> −11 − (−11 // 4) · 4 = −11 − (−3) · 4 = −11 + 12 = 1. The sign follows the divisor (4).

? What is the output of the following code?
| print(2 ** 3 ** 2 // 100)
- `0`
+ `5`
- `5.12`
- `6`
> `3 ** 2` = 9, `2 ** 9` = 512, `512 // 100` = 5. If `**` went from the left, it would be (2 ** 3) ** 2 = 64 and the answer would be 0.

? What is the output of the following code?
| x = 10
| x -= 2 * 3
| print(x)
- `24`
+ `4`
- `-4`
- `16`
> The right-hand side is evaluated first: 2 * 3 = 6, then x = 10 − 6 = 4.

? What is the output of the following code?
| print(int("12") + float("1.5"))
- `13`
+ `13.5`
- `121.5`
- The code raises `TypeError`
> `int("12")` = 12 and `float("1.5")` = 1.5. int + float = float: 13.5.

? What is the output of the following code?
| print(-2 ** 2 + 10 / 5)
- `6.0`
- `-2`
+ `-2.0`
- `2.0`
> `-2 ** 2` = −4 (`**` goes first) and `10 / 5` = 2.0 (a float). −4 + 2.0 = −2.0.
```
