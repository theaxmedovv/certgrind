---
title: Functions: def, return and None
section: 4.1
summary: Defining and calling functions, return and None, print versus return, returning several values, generators and yield
minutes: 15
---

A function is a named piece of code. You write it once and call it as many times as you like. Module 4 is 28% of the exam, and a large part of it is about the difference between `return` and `print`, and about what a function returns.

## Defining and calling a function

A function is defined with the `def` keyword: the name, the parameters in parentheses, and a colon. The body is indented. **Defining a function does not run it**: its body runs only when the function is **called**.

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

Python runs code from top to bottom, so you cannot call a function **before it is defined**:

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

`return` **ends the function immediately** and sends a value back to the place where it was called. The call expression, for example `square(4)`, turns into that value. Lines after `return` do not run.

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

## None — the value that was not returned

If a function has no `return`, or `return` is written without a value, the function returns **`None`**:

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

A `return` inside a loop stops both the loop and the function. That is handy for leaving a function as soon as the result is found:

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

## print versus return

This is the exam's favourite trap. `print` **writes** a value on the screen, while `return` **gives it back** to the caller. The result of a function that only prints is `None`:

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

If you forget to return the result, you get an error later, when you try to calculate with `None`:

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

## Returning several values

`return a, b` actually returns **a single tuple**. You can unpack it into several variables straight away:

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

## Generators and yield

A function whose body contains `yield` is a **generator**. When you call it, the body does not run straight away: you get a generator object instead. Values are taken from it **one at a time**, when they are asked for: in a `for` loop or with `list()`. Each `yield` gives one value, then the function "freezes" at that point and continues on the next request.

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

A generator can be **used only once**: when its values run out, you cannot go through it again.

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

Calling `numbers()` printed nothing (`created` came first). The body ran only when `list(gen)` asked for the values. The second `list(gen)` is empty, because the generator is finished.

## How to solve it

Work out every call in three steps:

1. Bind the arguments to the parameters.
2. Run the body: write down separately what is **printed**.
3. Replace the call with the **returned value** (`None` if there is no `return`).

With nested calls, **the inner one comes first**:

```python
def f(x):
    print(x, end=" ")
    return x * 2

print(f(f(1)))
```

```output
1 2 4
```

1. The inner `f(1)`: prints `1 ` and returns 2.
2. The outer `f(2)`: prints `2 ` and returns 4.
3. `print(4)`: prints `4` and a new line. All on one line: `1 2 4`.

## Common traps

!!! warning "Frequent mistakes"
    - A function without `return` returns `None`, even if it contains a `print`.
    - Code after `return` does not run.
    - `def` only defines a function, it does not call it.
    - Calling a function before it is defined raises a `NameError`.
    - `return a, b` returns a single tuple.
    - When a function with `yield` is called, its body does not run straight away: you get a generator.

## Check yourself

```quiz
? What is the output of the following code?
| def f(a):
|     a += 1
| print(f(1))
- `2`
+ `None`
- `1`
- The code raises `TypeError`
> The function has no `return`, so it returns `None`.

? What is the output of the following code?
| def f():
|     return 1
|     return 2
| print(f() + f())
- `3`
+ `2`
- `4`
- `6`
> The first `return` ends the function, so the second one is never reached. 1 + 1 = 2.

? What is the output of the following code?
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
> In `g(5)`, `i` reaches 2 and 20 is returned. In `g(2)`, `i` is only 0 and 1, so −1 is returned.

? What is the output of the following code?
| def gen():
|     yield 1
|     yield 2
| print(sum(gen()))
- `1`
- `2`
+ `3`
- The code raises `TypeError`
> The generator gives 1 and 2, and `sum()` adds them up.

? What is the output of the following code?
| def f(x):
|     print(x)
| f(f(3))
- `3` and `3`
+ `3` and `None`
- Only `3`
- `None` and `3`
> The inner `f(3)` prints 3 and returns `None`. The outer `f(None)` prints `None`.

? Which keyword turns a function into a generator?
+ `yield`
- `return`
- `def`
- `lambda`
> Any function whose body contains `yield` is a generator.
```
