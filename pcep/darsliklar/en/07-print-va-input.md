---
title: print() and input(): console input and output
section: 1.5
summary: The sep and end parameters of print(), escape characters, why input() always returns a string, and converting it with int()/float()
minutes: 10
---

Almost every exam question ends with `print()`. That is why you need to know exactly how it works, especially its `sep` and `end` parameters. Questions about `input()` have one main trap: it **always returns a string**.

## How print() works

You can pass any number of values to `print()`. It prints them separated by a **space** and then moves to a **new line**. `print()` with no arguments prints an empty line.

```python
print("a", 1, 2.5, True)
print()
print("end")
```

```output
a 1 2.5 True

end
```

## The sep and end parameters

`print()` has two important keyword parameters:

- `sep` — the string put between the values. Default: `" "` (a space).
- `end` — the string put at the end. Default: `"\n"` (a new line).

```python
print(1, 2, 3, sep="-")
print("a", "b", sep="")
print("x", end="")
print("y", end="!\n")
print("A", "B", sep="*", end=".\n")
```

```output
1-2-3
ab
xy!
A*B.
```

`print("x", end="")` did not move to a new line, so the next `print` continued on the same line: `xy!`.

`sep` is only put **between** values. With a single value, `sep` does nothing:

```python
print("one", sep="-")
print("two", end=" ")
print("three")
```

```output
one
two three
```

Keyword arguments are written **after** the positional ones: `print(sep="-", 1, 2)` is a syntax error.

## Escape characters

A `\` inside a string gives the next character a special meaning: `\n` is a new line, `\t` is a tab, and `\\` is a single backslash.

```python
print("line1\nline2")
print("C:\\folder")
```

```output
line1
line2
C:\folder
```

The `print()` function writes to the screen, but it **returns** nothing, which means it returns `None`:

```python
result = print("hi")
print(result)
```

```output
hi
None
```

## input() — getting a value from the user

`input()` pauses the program, waits for the user to type something and press Enter, and returns what was typed **as a string (str)**. The text in the parentheses (the prompt) is printed first.

In the example below the user enters `Ali` and `15`. The first two lines of the output are the prompts together with what the user typed:

```python
name = input("Name: ")
age = int(input("Age: "))
print(name, "will be", age + 1)
```

```stdin
Ali
15
```

```output
Name: Ali
Age: 15
Ali will be 16
```

If you need a number, you **must** convert the result with `int()` or `float()`. Otherwise doing maths with the "number" gives a surprising result:

```python
x = input("Number: ")
print(x * 2)
print(int(x) * 2)
print(type(x))
```

```stdin
5
```

```output
Number: 5
55
10
<class 'str'>
```

`x * 2` repeated the string (`"55"`), while `int(x) * 2` did a real multiplication.

If the user enters a number with a decimal point, `int()` cannot convert it. In that case you need `float()`:

```python
n = int(input("Integer: "))
```

```stdin
2.5
```

```output
Integer: 2.5
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    n = int(input("Integer: "))
ValueError: invalid literal for int() with base 10: '2.5'
```

```python
n = float(input("Number: "))
print(n * 2)
```

```stdin
2.5
```

```output
Number: 2.5
5.0
```

## How to solve it

In `print` questions, write down **character by character** what each call prints: the values, the `sep` between them and the `end` after them. Then put everything together and look for the `\n` characters.

```python
print("A", "B", sep="", end="-")
print("C", "D", sep="+")
print("E", end="")
```

```output
AB-C+D
E
```

1. First `print`: `A` + `""` + `B` + `"-"` → `AB-` (no new line).
2. Second `print`: `C` + `"+"` + `D` + `"\n"` → `C+D` and a new line. So far: `AB-C+D`.
3. Third `print`: `E` (nothing at the end). The result is two lines: `AB-C+D` and `E`.

In `input` questions, the first question to ask is: **when and how is the value converted?** An unconverted `input()` result is a string. With a string, `+` joins and `*` repeats.

## Common traps

!!! warning "Frequent mistakes"
    - `input()` always returns a **str**, even when the user types a number.
    - With a single value, `sep` does nothing.
    - After `end=""` the next `print` continues the same line.
    - `int("2.5")` → `ValueError`. `float("5")` gives `5.0`.
    - `print()` itself returns `None`.
    - Keyword arguments (`sep=`, `end=`) must come after the positional ones.

## Check yourself

```quiz
? What is the output of the following code?
| print("a", "b", sep="+", end="=")
| print("c")
+ `a+b=c`
- `a b=c`
- `a+b+c`
- `ab=c`
> `+` goes between `a` and `b`, `=` goes at the end and there is no new line. Then `c` continues on the same line.

? What is the output of the following code?
| print(1, 2, sep="", end="")
| print(3)
- `1 2 3`
- `1 23`
+ `123`
- `12`
> The first `print` writes `12` with no separator and no new line, and the second one adds `3` right after it.

? The user enters `4`. What appears on the screen?
| x = input()
| print(x + x)
+ `44`
- `8`
- `4 4`
- The code raises `TypeError`
> `input()` returns a string: "4" + "4" = "44".

? What type of value does the `input()` function return?
+ Always `str`
- Always `int`
- `int` or `str`, depending on what was typed
- `float`
> Whatever the user types, `input()` returns a string. If you need a number, convert it with `int()` or `float()`.

? What is the output of the following code?
| print("Hi", end=" ")
| print("there", sep="!")
+ `Hi there`
- `Hi!there`
- `Hi there!`
- `Hi!`
> `end=" "` ends the line with a space. The second `print` has a single value, so `sep` has no effect.

? What happens if the user enters `2.5`?
| n = int(input())
+ The code raises `ValueError`
- `n` becomes `2`
- `n` becomes `2.5`
- `n` becomes `3`
> `int()` cannot convert a string with a decimal point. `int(2.5)` (a number) would give 2, but here it is `int("2.5")` (a string).
```
