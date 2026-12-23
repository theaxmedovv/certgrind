---
title: Recursion
section: 4.3
summary: Functions that call themselves: the base case, the chain of calls, the order of prints, RecursionError and tracing recursive code by hand
minutes: 12
---

**Recursion** is when a function calls itself. A big problem is solved through a smaller copy of the same problem: for example, 5! = 5 · 4!. The exam asks you to trace a recursive function by hand and to recognise infinite recursion. This topic shares a section (4.3) with exceptions, because badly written recursion raises a `RecursionError`.

## How recursion works

Every correct recursive function has two parts:

1. **The base case** — a condition where the function returns an answer without calling itself.
2. **The recursive step** — the function calls itself with a **smaller** argument, moving closer to the base case.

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

## The chain of calls

When `factorial(4)` is evaluated, the calls go "down", and then the results come back "up":

```text
factorial(4) = 4 * factorial(3)
                   factorial(3) = 3 * factorial(2)
                                      factorial(2) = 2 * factorial(1)
                                                         factorial(1) = 1
                                      factorial(2) = 2 * 1 = 2
                   factorial(3) = 3 * 2 = 6
factorial(4) = 4 * 6 = 24
```

Every call keeps its own `n` and waits for the inner call to finish.

## Where the print is matters

Something printed **before** the recursive call appears while the calls go "down":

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

Something printed **after** the recursive call appears while the calls come back "up", that is, **in reverse order**:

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

## Several recursive calls

A function may call itself more than once. A famous example is the Fibonacci numbers: every number is the sum of the two before it.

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

It is elegant but slow: `fib(n)` computes the same values again and again.

Any recursion can also be written with a loop. The sum of the digits of a number:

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

If there is no base case, or it can never be reached, the function calls itself forever. Python limits the depth of calls (usually to about 1000) and raises a `RecursionError` when the limit is exceeded:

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

`RecursionError` is an ordinary exception, and you can catch it with `try … except`:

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

## How to solve it

**The substitution method:** replace each call with its definition, and keep writing until you reach the base case. Then calculate the result.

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

Always check: **is the base case ever reached?** If you give this function an odd number, `n` becomes 1, −1, −3 … and never equals 0:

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

Another trap is forgetting to `return` the result of the recursive call:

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

The last line has no `return`. `total(1)` computes 1 + 0 but does not return it, so it returns `None`. Then `total(2)` tries to compute `2 + None`, and a `TypeError` is raised.

## Common traps

!!! warning "Frequent mistakes"
    - Without a base case, or if it cannot be reached, you get a `RecursionError`.
    - A `print` before the recursive call comes out in order, one after it comes out in reverse order.
    - If the recursive result is not returned, the function returns `None`.
    - `RecursionError` is an exception, and it can be caught.
    - Every call has its own local variables.

## Check yourself

```quiz
? What is the output of the following code?
| def f(n):
|     if n == 1:
|         return 1
|     return n * f(n - 1)
| print(f(4))
- `10`
+ `24`
- `4`
- The code raises `RecursionError`
> 4 · 3 · 2 · 1 = 24.

? What is the output of the following code?
| def f(n):
|     if n <= 0:
|         return 0
|     return n + f(n - 3)
| print(f(7))
- `7`
- `11`
+ `12`
- The code raises `RecursionError`
> f(7) = 7 + f(4) = 7 + 4 + f(1) = 7 + 4 + 1 + f(−2) = 12 + 0 = 12.

? What is the output of the following code?
| def f(n):
|     if n > 0:
|         print(n, end="")
|         f(n - 1)
| f(3)
+ `321`
- `123`
- `3210`
- `3`
> The `print` comes before the recursive call, so the numbers are printed in decreasing order.

? What is the output of the following code?
| def f(n):
|     if n > 0:
|         f(n - 1)
|         print(n, end="")
| f(3)
- `321`
+ `123`
- `0123`
- `3`
> The `print` comes after the call: the innermost call prints first.

? What is the output of the following code?
| def f(n):
|     return f(n - 1) + 1
| print(f(3))
- `3`
- `4`
- `0`
+ The code raises `RecursionError`
> There is no base case: the function calls itself forever.

? What must every correct recursive function have?
+ A base case: a condition that stops the recursion
- At least two parameters
- `return` with a `print` inside
- A global variable
> Without a base case the function calls itself forever and a `RecursionError` is raised.
```
