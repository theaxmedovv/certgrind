---
title: Strings
section: 3.4
summary: Quotes and escape characters, multi-line strings, indexing and slicing, immutability and the most useful string methods
minutes: 15
---

A string is a sequence of characters. Indexing and slicing work as with lists, but a string is **immutable**, like a tuple. String questions in the exam are often about chains of methods and counting escape characters.

## Quotes and escape characters

A string is written in single (`'...'`) or double (`"..."`) quotes: both are the same. If you need the same quote inside the string, put a `\` in front of it. A pair that starts with `\` (an escape sequence) counts as **one character**:

| Written as | Meaning |
|---|---|
| `\n` | a new line |
| `\t` | a tab |
| `\\` | a single backslash `\` |
| `\'`, `\"` | a quote |

```python
print('It\'s', "a \"quote\"", len("a\nb"))
print("C:\\new")
```

```output
It's a "quote" 3
C:\new
```

`len("a\nb")` is 3: `a`, the newline character and `b`.

Triple quotes (`"""..."""` or `'''...'''`) create a **multi-line** string. The newline between the lines is part of the string too:

```python
text = """one
two"""
print(text)
print(len(text))
```

```output
one
two
7
```

## Indexing and slicing

Everything is as with lists: indexes start at 0, a negative index counts from the end, and the slice `[start:stop:step]` returns a new string.

```python
s = "Python"
print(s[0], s[-1], s[1:4], s[::-1], s[::2])
```

```output
P n yth nohtyP Pto
```

## Immutability

You cannot replace a character in a string:

```python
s = "Python"
s[0] = "J"
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    s[0] = "J"
    ~^^^
TypeError: 'str' object does not support item assignment
```

Instead you build a **new string** and assign it to the same name:

```python
s = "Python"
s = "J" + s[1:]
print(s)
```

```output
Jython
```

## Operators, ord() and chr()

`+` joins strings, `*` repeats them, and `in` checks whether a **substring** occurs in a string. Every character has a numeric code: `ord()` gives the code of a character, and `chr()` gives the character for a code.

```python
print("th" in "Python", ord("A"), chr(98), "ab" * 2 + "c")
```

```output
True 65 b ababc
```

Strings are compared by character codes, from left to right. Uppercase letters have smaller codes than lowercase ones (`"Z"` is 90, `"a"` is 97). If one string is the beginning of another, the shorter one is smaller.

```python
print("apple" < "apples", "Zebra" < "apple", "a" * 3 == "aaa")
```

```output
True True True
```

## String methods

| Method | What it does |
|---|---|
| `upper()`, `lower()` | converts everything to upper / lower case |
| `capitalize()`, `title()` | capitalises the first letter / the first letter of every word |
| `strip()` | removes spaces at the beginning and the end |
| `replace(a, b)` | replaces every `a` with `b` |
| `find(s)` | the first index of `s`, or **−1** if not found |
| `index(s)` | like `find`, but raises **`ValueError`** if not found |
| `count(s)` | how many times `s` occurs |
| `split(sep)` | splits the string into a list (without an argument, on whitespace) |
| `sep.join(list)` | joins the strings of a list with `sep` |
| `startswith(s)`, `endswith(s)` | does it start / end with `s` |
| `isdigit()`, `isalpha()` | is it made of digits only / letters only |

```python
s = "  Hello World  "
print(s.strip())
print(s.strip().lower(), s.upper().strip())
print("a,b,c".split(","), "one two".split())
print("-".join(["x", "y", "z"]))
```

```output
Hello World
hello world HELLO WORLD
['a', 'b', 'c'] ['one', 'two']
x-y-z
```

```python
w = "banana"
print(w.replace("a", "o"), w.count("a"), w.find("n"), w.find("z"))
print("42".isdigit(), "4.2".isdigit(), "abc".isalpha(), w.startswith("ba"))
print(w.capitalize(), "hello world".title())
```

```output
bonono 3 2 -1
True False True True
Banana Hello World
```

`find()` returns −1 when nothing is found, while `index()` raises an error:

```python
print("banana".index("z"))
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("banana".index("z"))
          ~~~~~~~~~~~~~~^^^^^
ValueError: substring not found
```

**The most important rule:** string methods do not change the string, they **return a new string**. If the result is not assigned to a name, it is lost:

```python
s = "abc"
s.upper()
print(s)
s = s.upper()
print(s)
```

```output
abc
ABC
```

## Looping over a string

`for` gives you the characters of a string one by one:

```python
vowels = 0
for ch in "education":
    if ch in "aeiou":
        vowels += 1
print(vowels)
```

```output
5
```

## How to solve it

**In index questions**, write the indexes under the string:

```text
 character:  a   b   c   d   e   f
 index:      0   1   2   3   4   5
 negative:  -6  -5  -4  -3  -2  -1
```

```python
s = "abcdef"
print(s[-2:0:-2], s[1::2])
```

```output
ec bdf
```

`s[-2:0:-2]`: index −2 is `e`, two steps back is `c`. The next would be index 0, but the stop is excluded. `s[1::2]`: indexes 1, 3 and 5 → `bdf`.

**Work out a chain of methods** from left to right, writing down the intermediate result at every step:

```python
print(" PCEP exam ".strip().lower().replace(" ", "_"))
```

```output
pcep_exam
```

`strip()` → `"PCEP exam"` → `lower()` → `"pcep exam"` → `replace` → `"pcep_exam"`.

## Common traps

!!! warning "Frequent mistakes"
    - A string is immutable: `s[0] = "x"` → `TypeError`.
    - A method does not change the string: the result of `s.upper()` must be assigned to a name.
    - `find()` returns −1 when nothing is found, `index()` raises a `ValueError`.
    - `\n`, `\t` and `\\` are one character each: `len("a\tb")` → 3.
    - `split()` without an argument splits on any whitespace and drops empty parts.
    - `"5" + "5"` → `"55"`, and `"5" * 2` is `"55"` too.

## Check yourself

```quiz
? What is the output of the following code?
| s = "PCEP-30-02"
| print(s[2:4] + s[-1])
- `CE2`
+ `EP2`
- `EP-2`
- `EP02`
> `s[2:4]` is indexes 2 and 3: "EP". `s[-1]` is the last character: "2".

? What is the output of the following code?
| print("a-b-c".split("-")[1].upper())
- `b`
+ `B`
- `A`
- `['B']`
> `split("-")` → ['a', 'b', 'c'], `[1]` → 'b', `upper()` → 'B'.

? What is the output of the following code?
| s = "hello"
| s.capitalize()
| print(s)
- `Hello`
+ `hello`
- `HELLO`
- `None`
> `capitalize()` returns a new string, but it was not stored anywhere. `s` did not change.

? What is the output of the following code?
| print(len("a\tb\\"))
+ `4`
- `5`
- `6`
- `3`
> `a`, `\t`, `b` and `\\` are one character each.

? What is the output of the following code?
| print("banana".find("x"), "banana".index("n"))
+ `-1 2`
- The code raises `ValueError`
- `None 2`
- `0 2`
> There is no "x", so `find` returns −1. The first "n" is at index 2.

? What is the output of the following code?
| s = "abc"
| s[1] = "z"
| print(s)
- `azc`
+ The code raises `TypeError`
- `abc`
- `zbc`
> A string is immutable: you cannot assign a new value to a character.
```
