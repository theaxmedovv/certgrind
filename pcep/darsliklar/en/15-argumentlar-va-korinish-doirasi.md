---
title: Arguments and name scopes
section: 4.2
summary: Parameters and arguments, positional and keyword arguments, default values, local and global variables, and the global keyword
minutes: 15
---

A function connects with the outside world in two ways: it receives values through **arguments**, and it sees outside variables through its **scope**. Both topics produce many "this code raises an error" questions in the exam.

## Parameters and arguments

A **parameter** is a name in the function definition (`name` and `age` in `def intro(name, age)`). An **argument** is a value passed in a call (`"Ann"` and `15` in `intro("Ann", 15)`). Arguments can be passed in three ways:

- **Positional** — by order: the first argument goes to the first parameter.
- **Keyword** — by name: `age=16`. The order does not matter.
- **Mixed** — positional ones first, then keyword ones.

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

## Errors with arguments

You cannot give one parameter two values:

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

Too few or too many arguments also raise a `TypeError`:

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

A positional argument **after** a keyword argument is a syntax error. Such code does not run at all:

```py
add(a=1, 2)          # SyntaxError
```

## Default values

A parameter can have a default value. If no argument is given, the default is used. Parameters with defaults must come **last**: `def f(a=1, b)` is a syntax error.

```python
def power(base, exp=2):
    return base ** exp

print(power(3), power(3, 3), power(exp=0, base=5))
```

```output
9 27 1
```

## Scope: local and global

A variable created outside any function is **global**. A function can **read** it:

```python
x = 10

def show():
    print("inside:", x)

show()
```

```output
inside: 10
```

If a name is **assigned** inside a function, it becomes a **local** variable. It "hides" (shadows) the global variable and does not affect it:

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

A local variable disappears when the function ends. You cannot use it outside:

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

Parameters are local variables too. If a parameter has the same name as a global variable, the parameter is used inside the function:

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

## UnboundLocalError and global

Python checks the names before running a function: if a name is assigned **anywhere** in the function, it is local in the whole function. That is why the code below fails: the `count` on the right-hand side is local too, but it has no value yet.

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

To **change** a global variable inside a function, use the `global` keyword:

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

## Passing a list as an argument

When you pass a list to a function, the parameter points to **that very list**. If the function changes the list (`append`, `lst[i] = …`), the change is visible outside too. But assigning a **new** list to the parameter does not affect the list outside:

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

## How to solve it

**In argument questions**, make a table: first place the positional arguments in order, then the keyword ones by name, and fill the remaining gaps with the default values. If a parameter gets two values or stays empty, the answer is `TypeError`.

```python
def f(a, b=3, c=5):
    return a + b * c

print(f(1), f(1, 2), f(1, c=0), f(c=1, a=2))
```

```output
16 11 1 5
```

| Call | `a` | `b` | `c` | `a + b * c` |
|---|---|---|---|---|
| `f(1)` | 1 | 3 | 5 | 16 |
| `f(1, 2)` | 1 | 2 | 5 | 11 |
| `f(1, c=0)` | 1 | 3 | 0 | 1 |
| `f(c=1, a=2)` | 2 | 3 | 1 | 5 |

**In scope questions**, ask for every function: *"is this name assigned inside the function?"* If it is, and there is no `global`, the name is local in the whole function. If it is not, the global variable is read.

## Common traps

!!! warning "Frequent mistakes"
    - A positional argument after a keyword argument → `SyntaxError`.
    - A parameter without a default after one with a default → `SyntaxError`.
    - Giving one parameter two values → `TypeError`.
    - A name assigned inside a function is local. Reading it before the assignment → `UnboundLocalError`.
    - You need `global` to change a global variable, but not to read it.
    - An `append` inside a function changes the list outside.

## Check yourself

```quiz
? What is the output of the following code?
| def f(a, b=2):
|     return a * b
| print(f(b=3, a=2))
- `4`
+ `6`
- `5`
- The code raises `TypeError`
> With keyword arguments the order does not matter: a = 2, b = 3, and the result is 6.

? What is the output of the following code?
| def f(lst):
|     lst[0] = 0
| a = [5, 6]
| f(a)
| print(a)
- `[5, 6]`
+ `[0, 6]`
- `[0, 5, 6]`
- `None`
> `lst` and `a` point to the same list, so the change is visible outside too.

? What is the output of the following code?
| x = 1
| def f():
|     x = 2
|     return x
| print(f(), x)
- `2 2`
+ `2 1`
- `1 1`
- `1 2`
> The `x` inside the function is local. The global `x` stays 1.

? What is the output of the following code?
| x = 1
| def f():
|     global x
|     x = 5
| f()
| print(x)
- `1`
+ `5`
- `None`
- The code raises `NameError`
> Because of `global x`, the function changes the global variable.

? What happens when this code is run?
| def f(a, b):
|     return a - b
| print(f(b=1, 5))
- `4`
- `-4`
- The code raises `TypeError`
+ `SyntaxError`: the code does not run at all
> A positional argument cannot follow a keyword argument. It is a syntax error.

? What is the output of the following code?
| def f(a, b):
|     return a // b
| print(f(b=2, a=7))
- `0`
+ `3`
- `3.5`
- `2`
> a = 7 and b = 2. 7 // 2 = 3.
```
