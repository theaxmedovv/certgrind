---
title: Keywords, indentation and comments
section: 1.2
summary: How a Python program is built: instructions, reserved words, blocks made with whitespace, and comments
minutes: 10
---

A Python program is a sequence of **instructions** (statements) that the interpreter executes from top to bottom. This lesson is about the "skeleton" of a program: how lines are separated, which words are reserved, how blocks are marked and what the interpreter ignores.

## Instructions and lines

Normally you write **one instruction per line**. You may put several instructions on one line separated by `;`, but this is not recommended. A very long instruction can continue on the next line if the line ends with `\`:

```python
a = 1; b = 2
print(a + b)
total = 1 + \
        2
print(total)
```

```output
3
3
```

Inside brackets (`()`, `[]`, `{}`) you can break a line even without `\`: Python knows the instruction continues until the bracket is closed.

## Keywords

**Keywords** have a special meaning for Python. They are reserved, so you cannot use them as names of variables or functions. Python 3 has 35 keywords:

| Values | Logic | Conditions and loops | Functions and errors | Other |
|---|---|---|---|---|
| `True` | `and` | `if` | `def` | `import` |
| `False` | `or` | `elif` | `return` | `from` |
| `None` | `not` | `else` | `yield` | `as` |
| | `in` | `for` | `lambda` | `class` |
| | `is` | `while` | `global` | `with` |
| | | `break` | `nonlocal` | `del` |
| | | `continue` | `try` | `assert` |
| | | `pass` | `except` | `async` |
| | | | `finally` | `await` |
| | | | `raise` | |

You can also ask Python for the list:

```python
import keyword
print(len(keyword.kwlist))
print(keyword.iskeyword("pass"), keyword.iskeyword("print"), keyword.iskeyword("true"))
```

```output
35
True False False
```

Note that:

- **Case matters.** `True` is a keyword, `true` is just a name.
- `print`, `input`, `len`, `int` and `str` are **not** keywords. They are built-in functions. You may give their names to variables, but then the original function "disappears":

```python
len = 10
print(len)
```

```output
10
```

After this, `len("abc")` no longer works in this program. Do not do this: for the exam it is enough to know that it is **possible**.

## Indentation

Many languages mark blocks of code with `{ }` braces. In Python a block is marked by **indentation**, the spaces at the beginning of a line. A block starts after a line that ends with a colon (`:`), such as `if`, `for`, `while`, `def` or `try`. All lines of a block must have the same indentation. PEP 8 recommends **4 spaces**.

```python
x = 7
if x > 5:
    print("big")
    if x % 2 == 1:
        print("odd")
print("done")
```

```output
big
odd
done
```

`print("done")` has no indentation, so it is not part of the `if` block and always runs.

If the indentation is wrong, you get an `IndentationError`. It is a kind of syntax error, so the program does not start at all:

```py
if True:
print("yes")         # IndentationError
```

```py
if True:
    print("one")
      print("two")   # IndentationError
```

## Comments

Everything from a `#` sign to the end of the line is a **comment**. The interpreter ignores it completely. Comments are written for people: to explain what the code does, or to "switch off" a line for a while.

```python
# This whole line is a comment
print("Hello")  # a comment after the code
# print("this line does not run")
print("# this is not a comment")
```

```output
Hello
# this is not a comment
```

Look at the last line: a `#` inside quotes is not a comment, it is part of the string.

Python has no special syntax for multi-line comments: each line starts with `#`. Sometimes a triple-quoted string (`"""..."""`) that is not assigned to anything is used instead. Strictly speaking it is a string, not a comment, but it has no effect:

```python
"""
A string that is not assigned to anything
is often used as a multi-line comment.
"""
print("after the string")
```

```output
after the string
```

## How to solve it

**Picking keywords.** For example: *"Which two of the following are Python keywords?"* `pass`, `print`, `None`, `true`. Check every option against the table:

1. `pass` is in the table, so it is a keyword.
2. `print` is a function, not a keyword.
3. `None` is in the table, with a capital letter.
4. `true` is written in lowercase, so it is an ordinary name.

Answer: `pass` and `None`.

**Code with comments.** Before reading the code, mentally delete everything after `#` on every line. Leave it alone only when the `#` is inside quotes:

```python
x = 1  # x = 2
# x = 3
print(x, "# x")
```

```output
1 # x
```

## Common traps

!!! warning "Frequent mistakes"
    - `True`, `False` and `None` start with a capital letter and are keywords. `true` and `none` are ordinary names.
    - `print`, `input` and `len` are not keywords but built-in functions.
    - A `#` inside quotes is not a comment.
    - Writing several instructions on one line with `;` **is allowed**: it is not an error.
    - If the indentation inside a block is not the same, you get an `IndentationError` and the program does not run at all.

## Check yourself

```quiz
? Which of the following is a Python keyword?
- `print`
- `true`
+ `None`
- `input`
> `None` is one of the 35 keywords. `print` and `input` are functions, and `true` is an ordinary name written in lowercase.

? What is the output of the following code?
| # print("one")
| print("two") # print("three")
| print("#four")
- `one`, `two` and `#four`
+ `two` and `#four`
- `two`, `three` and `#four`
- Only `two`
> Line 1 is entirely a comment. On line 2, everything after `#` is a comment. The `#` on line 3 is inside quotes, so it is part of the string.

? What does the interpreter do with a comment?
+ It ignores it: a comment is not executed
- It prints it on the screen
- It raises an error if the comment is on the same line as code
- It stores it in memory as a string
> Comments are only for people. The interpreter does not read anything after `#`.

? What happens when this code is run?
| if 3 > 2:
| print("yes")
- `yes` is printed
+ `IndentationError`: the code does not run
- Nothing is printed and there is no error
- `NameError`
> The block after `if` must be indented. This is a syntax error, so the code does not run at all.

? What is the output of the following code?
| a = 1; b = 2; print(a, b)
+ `1 2`
- `12`
- `1; 2`
- The code raises `SyntaxError`
> `;` separates instructions on one line, and that is allowed. `print` separates the values with a space.

? Which name **cannot** be used as a variable name?
+ `class`
- `Class`
- `print`
- `_class`
> `class` is a keyword. `Class` starts with a capital letter, so it is a different name. You can use `print` as a name, but it is a bad habit.
```
