---
title: Exceptions: try, except and the exception hierarchy
section: 4.3
summary: try/except/else/finally, several except branches and their order, the built-in exception hierarchy, propagation, raise and assert
minutes: 18
---

An **exception** is an error that happens while a program runs: division by zero, an index that does not exist, a wrong type, and so on. An unhandled exception stops the program. `try … except` "catches" it and lets the program carry on. Exam questions are mostly about **which `except` runs** and **what gets printed**.

## try and except

Code that may fail goes into a `try` block. If an error happens, **the rest of the `try` block is skipped** and the matching `except` block runs. Then the program continues with the code after the `try` statement:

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

`print("converted")` did not run: the error happened on the line before it.

## Several except branches

The `except` branches are checked **from top to bottom**, and **the first matching one** runs. One `except` can list several exception types in a tuple. A bare `except:` with no type catches any error and must come **last**.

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

## else and finally

- `else` runs if **no error happened** in the `try` block.
- `finally` **always** runs: whether there was an error or not, and even if the error was not caught.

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

## The exception hierarchy

The built-in exceptions form a tree: every exception type is a "child" of the type above it.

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

The key rule: **an `except` for a "parent" type also catches all of its "children".** `except ArithmeticError` catches `ZeroDivisionError`, and `except LookupError` catches `IndexError` and `KeyError`. That is why the order of the `except` branches matters: if the parent comes first, the child `except` after it never runs.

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

You can check the relationship with `issubclass()`:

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

`KeyboardInterrupt` (Ctrl+C) and `SystemExit` are **not** children of `Exception`: they come straight from `BaseException`. So `except Exception` does not catch them, but it does catch all the ordinary errors:

```python
try:
    x = {"a": 1}["b"]
except Exception:
    print("caught by Exception")
```

```output
caught by Exception
```

## Propagation

If an error inside a function is not caught there, it **passes to the caller**, then to the caller's caller, and so on, until some `except` catches it or the program stops. This lets you handle an error **outside** the function:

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

With `raise` you can raise an exception yourself. `except … as e` stores the exception object in a variable: printing it shows the error message.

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

A bare `raise` inside an `except` **re-raises** the caught exception, passing it further up:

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

`assert condition` checks that the condition is true. If it is false, an `AssertionError` is raised:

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

## How to solve it

Run code with `try` using this algorithm:

1. Run the `try` block line by line. **Stop** at the line where the error happens: the rest of the `try` block does not run.
2. Find the **first** `except` that matches the error type. Remember the hierarchy: a parent type catches its children.
3. No error → `else`. In every case → `finally`.
4. If the error was not caught, it propagates upwards after `finally`, and the program stops.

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

`A` was printed, then the error. `B` was skipped. `ValueError` does not match, so there is no `C`. `finally` still ran (`D`). The error was not caught, so the program stopped and `E` was not printed.

## Common traps

!!! warning "Frequent mistakes"
    - After an error the rest of the `try` block does not run, and the program does not go back to the failing line.
    - Only the **first** matching `except` runs. If a parent type comes first, the child's `except` never runs.
    - A bare `except:` must be the last one, otherwise it is a syntax error.
    - `else` runs only when there was no error, `finally` always runs.
    - `KeyboardInterrupt` and `SystemExit` are not `Exception`s but children of `BaseException`.
    - `IndexError` and `KeyError` are `LookupError`s, and `ZeroDivisionError` is an `ArithmeticError`.

## Check yourself

```quiz
? What is the output of the following code?
| try:
|     print(int("7") + int("x"))
| except ValueError:
|     print("V")
| except:
|     print("E")
- `7`
+ `V`
- `E`
- `V` and `E`
> `int("x")` raises a `ValueError`. The first matching `except` runs, and the rest are not checked.

? What is the output of the following code?
| try:
|     x = [1, 2, 3][3]
| except LookupError:
|     print("L")
| except IndexError:
|     print("I")
- `I`
+ `L`
- `L` and `I`
- The code raises `IndexError`
> `IndexError` is a child of `LookupError`. The first `except` catches it.

? What is the output of the following code?
| try:
|     print("1")
| except:
|     print("2")
| else:
|     print("3")
| finally:
|     print("4")
- `1` and `4`
+ `1`, `3` and `4`
- `1`, `2`, `3` and `4`
- `1`, `2` and `4`
> There was no error: the `except` is skipped, and `else` and `finally` run.

? Which exception is **not** a subclass of `Exception`?
- `ZeroDivisionError`
- `KeyError`
+ `KeyboardInterrupt`
- `ValueError`
> `KeyboardInterrupt` comes straight from `BaseException`.

? What is the output of the following code?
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
- `A` and `Z`
- The code raises `ZeroDivisionError`
> The error propagates out of the function. `ArithmeticError` comes first, and it catches `ZeroDivisionError` too.

? What is the output of the following code?
| try:
|     raise TypeError("t")
| except ValueError:
|     print("v")
| finally:
|     print("f")
- `v` and `f`
- Only `f`
+ `f` is printed, then the code raises `TypeError`
- The code raises `TypeError` and `f` is not printed
> `except ValueError` does not match, so the error is not caught. But `finally` still runs, and then the error stops the program.
```
