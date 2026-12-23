---
title: if, elif and else: making decisions
section: 2.1
summary: Conditional statements, the difference between an elif chain and separate ifs, nested conditions, truthy/falsy values and pass
minutes: 12
---

A program does not always do the same thing: sometimes it has to say "if …, then do …". That is what `if` is for. Module 2 is the largest part of the exam (29%), and almost half of it is about conditions.

## if

`if` is followed by a **condition** and a colon. If the condition is true, the indented block runs; if it is false, the block is skipped:

```python
temperature = 30
if temperature > 25:
    print("hot")
print("checked")
```

```output
hot
checked
```

`print("checked")` has no indentation, so it does not depend on the condition and always runs.

## if–else

If you need to do something else when the condition is false, add `else`. `else` has no condition:

```python
n = 7
if n % 2 == 0:
    print(n, "is even")
else:
    print(n, "is odd")
```

```output
7 is odd
```

## The if–elif–else chain

When there are more than two options, use `elif` ("else if"). The conditions are checked **from top to bottom**, and only the block of the **first true** condition runs. The rest are not even checked. `else` is optional: it runs when none of the conditions is true.

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
```

```output
B
```

85 ≥ 70 is also true, but `score >= 80` was true before it, so only `B` was printed. So **order matters**. If you write the conditions in the wrong order, the result is broken:

```python
score = 85
if score >= 70:
    print("C")
elif score >= 80:
    print("B")
```

```output
C
```

## Separate ifs versus elif

Several separate `if` statements are **each checked independently**, so more than one block can run. In an `elif` chain at most one block runs.

```python
x = 15
if x > 5:
    print("more than 5")
if x > 10:
    print("more than 10")
if x > 20:
    print("more than 20")
```

```output
more than 5
more than 10
```

If you replace these `if`s with `elif` in the same code, only `more than 5` is printed.

## Nested conditions

An `if` can contain another `if`. **Indentation** decides which `else` belongs to which `if`: an `else` belongs to the `if` with the same indentation.

```python
x, y = 4, -2
if x > 0:
    if y > 0:
        print("both positive")
    else:
        print("only x positive")
else:
    print("x is not positive")
```

```output
only x positive
```

## Any value as a condition

A condition does not have to be `True`/`False`. Python looks at whether the value is truthy or falsy: `0`, `0.0`, `""`, `None` and an empty list are falsy, everything else is truthy.

```python
name = ""
if name:
    print("Hello,", name)
else:
    print("name is empty")
if "0":
    print("'0' is truthy")
```

```output
name is empty
'0' is truthy
```

## The conditional expression and pass

There is a short form for choosing one of two values: `A if condition else B`.

```python
age = 15
status = "adult" if age >= 18 else "minor"
print(status)
```

```output
minor
```

In Python a block cannot be empty. If you need to do nothing for now, write `pass`. It does nothing and only fills the place:

```python
x = 3
if x > 0:
    pass
else:
    print("not positive")
print("finished")
```

```output
finished
```

## How to solve it

1. First work out the structure: is this one `if–elif–else` chain, or several **separate** `if`s? Indentation and the word `elif` tell you.
2. In a chain, check the conditions from the top and stop at the **first true** one.
3. With separate `if`s, a variable **may have changed** in an earlier block: check the next condition with the new value.

```python
x = 1
if x == 1:
    x = 2
if x == 2:
    x = 3
else:
    x = 4
print(x)
```

```output
3
```

In the first `if`, `x` became 2. The second `if` is separate and checks the new value: `x == 2` is true, so `x = 3`. The `else` belongs to this second `if`, so it does not run.

Another famous trap is writing an "or" condition the wrong way:

```python
x = 5
if x == 1 or 2:
    print("yes")
else:
    print("no")
```

```output
yes
```

`x == 1 or 2` means `(x == 1) or 2`: `False or 2` → `2`, and that is a truthy value. The correct form is `x == 1 or x == 2`.

## Common traps

!!! warning "Frequent mistakes"
    - A condition uses `==`, not `=`: `if x = 5:` is a syntax error.
    - In an `elif` chain only the **first** true condition runs. The order of the conditions matters.
    - Every separate `if` is checked, and several of them may run.
    - An `else` belongs to the nearest `if` with the same indentation.
    - `if x == 1 or 2:` is always true.
    - An empty block needs `pass`, otherwise you get an `IndentationError`.

## Check yourself

```quiz
? What is the output of the following code?
| a = 7
| if a > 5:
|     a -= 5
| elif a > 1:
|     a -= 1
| print(a)
- `1`
+ `2`
- `6`
- `7`
> `a > 5` is true, so `a` becomes 2. It is a chain, so the `elif` is not checked.

? What is the output of the following code?
| a = 7
| if a > 5:
|     a -= 5
| if a > 1:
|     a -= 1
| print(a)
+ `1`
- `2`
- `6`
- `0`
> These are two separate `if`s. After the first one `a` = 2, the second checks `2 > 1` and `a` becomes 1.

? What is the output of the following code?
| x = 0
| if x:
|     print("A")
| elif x == 0.0:
|     print("B")
| else:
|     print("C")
- `A`
+ `B`
- `C`
- `A` and `B`
> `0` is falsy, so `if x:` does not run. But `0 == 0.0` is true.

? What is the output of the following code?
| x = 3
| if x == 1 or 5:
|     print("one")
| else:
|     print("other")
+ `one`
- `other`
- The code raises `TypeError`
- `one` and `other`
> `(x == 1) or 5` → `False or 5` → `5`, which is truthy.

? What is the output of the following code?
| n = -4
| if n > 0:
|     if n % 2 == 0:
|         print("even positive")
| else:
|     print("not positive")
- `even positive`
+ `not positive`
- Nothing is printed
- `even positive` and `not positive`
> The `else` has the same indentation as the outer `if`, so it belongs to it. `n > 0` is false, so the `else` runs.

? Which statement does nothing and is used in place of an empty block?
+ `pass`
- `continue`
- `break`
- `None`
> `pass` does nothing. `continue` and `break` are for loops, and `None` is a value.
```
