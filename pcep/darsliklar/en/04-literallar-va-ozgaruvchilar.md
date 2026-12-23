---
title: Literals, numeral systems and variables
section: 1.3
summary: int, float, str, bool and None literals, binary/octal/hexadecimal numbers, and the rules for naming variables
minutes: 15
---

A **literal** is a value written directly in the code: `42`, `3.14`, `"hello"`, `True`, `None`. The exam often asks you to identify the type of a literal, convert a number from another numeral system to decimal, and pick a legal variable name.

## Types of literals

Every value has a **type**. The `type()` function shows it:

```python
print(type(42), type(3.14), type("42"), type(True), type(None))
```

```output
<class 'int'> <class 'float'> <class 'str'> <class 'bool'> <class 'NoneType'>
```

| Type | Name | Examples |
|---|---|---|
| `int` | integer | `7`, `-3`, `0`, `1_000_000`, `0x1F` |
| `float` | floating-point number | `3.14`, `.5`, `5.`, `2e3`, `1E-3` |
| `str` | string (text) | `"hello"`, `'42'`, `""` |
| `bool` | Boolean value | `True`, `False` |
| `NoneType` | "no value" | `None` |

Note: `"42"` is in quotes, so it is not a number but a **string**.

## Integers and numeral systems

In Python an integer has no size limit. To make a long number easier to read, you can put `_` between the digits: `1_000_000`.

An integer can also be written in other numeral systems, using special prefixes:

| Prefix | System | Digits | Example | In decimal |
|---|---|---|---|---|
| `0b` or `0B` | binary | 0–1 | `0b101` | 5 |
| `0o` or `0O` | octal | 0–7 | `0o17` | 15 |
| `0x` or `0X` | hexadecimal | 0–9, A–F | `0x1F` | 31 |

`print()` always shows numbers in **decimal**. For the opposite direction there are the `bin()`, `oct()` and `hex()` functions. They return strings:

```python
print(0b101, 0o17, 0x1F, 1_000_000)
print(bin(10), oct(8), hex(255))
```

```output
5 15 31 1000000
0b1010 0o10 0xff
```

## Floating-point numbers (float)

A number with a decimal point is a `float`. One side of the point may be empty: `.5` is 0.5 and `5.` is 5.0. Very large or very small numbers are written in **scientific notation**: `3e2` = 3 × 10² = 300.0. This notation **always gives a float**, even when the result is a whole number:

```python
print(.5, 5., 3e2, 1E-3, 0.0000001)
```

```output
0.5 5.0 300.0 0.001 1e-07
```

Look at the last value: Python printed a very small number in scientific notation by itself.

## Strings, Boolean values and None

A **string** is written inside single (`'...'`) or double (`"..."`) quotes. If you need an apostrophe inside a string, use double quotes, and the other way round. Adding strings with `+` is different from adding numbers:

```python
print("It's", 'He said "Hi"')
print("42" + "8", 42 + 8)
```

```output
It's He said "Hi"
428 50
```

There are only two **Boolean values**: `True` and `False`. In fact `bool` is a "child" of `int`: `True` equals 1 and `False` equals 0. That is why you can do arithmetic with them:

```python
print(True + True, True * 10, False == 0)
print(type(True + 1))
```

```output
2 10 True
<class 'int'>
```

**None** means "no value". It is the only value of its own type:

```python
x = None
print(x, type(x))
```

```output
None <class 'NoneType'>
```

## Variables

A variable is created with `=`: the value on the right is bound to the name on the left. In Python you do not declare a variable in advance or write its type. The same variable can hold a number first and a string later:

```python
value = 5
print(type(value))
value = "five"
print(type(value))
```

```output
<class 'int'>
<class 'str'>
```

You can assign several variables in one line and swap them:

```python
a, b = 1, 2
a, b = b, a
print(a, b)
x = y = 10
y = y + 5
print(x, y)
```

```output
2 1
10 15
```

**Naming rules:**

1. A name may contain letters, digits and `_`.
2. A name **cannot start with a digit**: `2name` is illegal, `name2` is fine.
3. A name cannot contain spaces or symbols like `-`, `$`, `@`: `my-var` and `my var` are illegal.
4. A name cannot be a keyword: `for`, `if` and `None` are illegal.
5. Case matters: `Age` and `age` are two different variables.

```python
Age = 15
age = 16
print(Age, age)
```

```output
15 16
```

**PEP 8 recommendations** (not required, but the usual style): variable and function names are lowercase with words separated by `_` (`max_speed`), constants are uppercase (`MAX_SIZE`).

## How to solve it

**From another numeral system to decimal.** Multiply every digit by the "weight" of its position and add the results. From right to left, the weights are 1, 2, 4, 8, 16… in binary; 1, 8, 64… in octal; and 1, 16, 256… in hexadecimal.

- `0b1011` = 8 + 0 + 2 + 1 = **11**
- `0o25` = 2·8 + 5 = **21**
- `0x2A` = 2·16 + 10 (A = 10) = **42**

```python
print(0b1011, 0o25, 0x2A)
```

```output
11 21 42
```

**Identifying the type of a literal.** Look for quotes first: with quotes it is a string. Then check for a point or an `e`: if there is one, it is a float. `True` and `False` are bool, `None` is NoneType. Everything else is an int.

**Picking a legal name.** Check every option against the five rules. Tricky cases: `_1` is legal (a name may start with an underscore), `For` is legal (`for` is a keyword, `For` is not), and `print` is technically legal (it is not a keyword).

## Common traps

!!! warning "Frequent mistakes"
    - `1e3` is not an integer: it is `1000.0`, a float.
    - `0o8` is an error: octal only has the digits 0–7.
    - `print(0x10)` prints `16`, not `0x10`.
    - A decimal number cannot start with a zero: `007` is a syntax error.
    - `1_000` is a valid number, but `_1000` is not a number, it is a variable name.
    - `True + True` is not an error: it gives `2`.

## Check yourself

```quiz
? What is the output of the following code?
| print(0o12 + 0b11)
- `15`
+ `13`
- `0o15`
- `23`
> `0o12` = 1·8 + 2 = 10 and `0b11` = 2 + 1 = 3. The result is shown in decimal: 13.

? What is the output of the following code?
| print(2e3)
- `2000`
+ `2000.0`
- `2e3`
- `8`
> A literal in scientific notation is always a float: 2 × 10³ = 2000.0.

? In which pair are **both** names legal variable names?
+ `_count` and `Total2`
- `2nd` and `total`
- `my-name` and `name`
- `for` and `For`
> `2nd` starts with a digit, `my-name` contains a dash and `for` is a keyword.

? What is the output of the following code?
| print(type("3.14"))
- `<class 'float'>`
+ `<class 'str'>`
- `<class 'int'>`
- `3.14`
> The value is in quotes, so it is a string.

? What is the output of the following code?
| x = 5
| y = x
| x = "five"
| print(y)
+ `5`
- `five`
- `None`
- The code raises `NameError`
> At `y = x`, the value 5 was bound to `y`. Later `x` was bound to another value, but that does not affect `y`.

? What is the output of the following code?
| print(True + 2)
+ `3`
- `True2`
- The code raises `TypeError`
- `2`
> `True` equals 1, so 1 + 2 = 3.
```
