---
title: Lists
section: 3.1
summary: Indexing and slicing, list methods, del, in, copies versus references, list comprehensions and nested lists (matrices)
minutes: 18
---

A list is the most widely used collection in Python. List questions in the exam revolve around slicing, methods and the "two variables point to the same list" trap.

## Creating and indexing lists

A list is written in square brackets. It can hold values of any type, even other lists. Elements are numbered **from 0**. A negative index counts from the end: `-1` is the last element.

```python
nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1], nums[2], len(nums))
```

```output
10 50 30 5
```

An index that does not exist raises an `IndexError`. The largest index is `len(x) - 1`:

```python
nums = [10, 20, 30]
print(nums[3])
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(nums[3])
          ~~~~^^^
IndexError: list index out of range
```

## Slicing

`x[start:stop:step]` returns part of a list as a **new list**. `start` is included, `stop` is not. An empty `start` means the beginning, an empty `stop` means the end. A negative `step` reads the list backwards.

```python
x = [0, 1, 2, 3, 4, 5]
print(x[1:4], x[:2], x[3:], x[-2:])
print(x[::2], x[::-1], x[4:1:-1], x[10:])
```

```output
[1, 2, 3] [0, 1] [3, 4, 5] [4, 5]
[0, 2, 4] [5, 4, 3, 2, 1, 0] [4, 3, 2] []
```

Look at the last example: going past the end in a slice **is not an error**, you simply get an empty list.

## Changing a list and del

A list is **mutable**: you can replace an element by its index. `del` deletes an element or a whole slice:

```python
x = [1, 2, 3, 4]
x[0] = 100
del x[1]
print(x)
del x[1:]
print(x)
```

```output
[100, 3, 4]
[100]
```

`del x` (without an index) deletes the variable itself. Using `x` after that raises a `NameError`.

## List methods

| Method | What it does | Returns |
|---|---|---|
| `append(v)` | adds to the end | `None` |
| `insert(i, v)` | puts the value before index `i` | `None` |
| `remove(v)` | removes the first `v` (`ValueError` if missing) | `None` |
| `pop()` / `pop(i)` | removes the last (or the `i`-th) element | that element |
| `index(v)` | the index of the first `v` (`ValueError` if missing) | a number |
| `count(v)` | how many times `v` occurs | a number |
| `sort()` | sorts in place, ascending | `None` |
| `reverse()` | reverses in place | `None` |

```python
a = [3, 1, 2]
a.append(5)
a.insert(0, 9)
print(a)
a.sort()
print(a)
a.reverse()
print(a)
print(a.index(3), a.pop(), a)
a.remove(9)
print(a)
```

```output
[9, 3, 1, 2, 5]
[1, 2, 3, 5, 9]
[9, 5, 3, 2, 1]
2 1 [9, 5, 3, 2]
[5, 3, 2]
```

`sort()` changes the list **in place** and returns `None`. If you need a new sorted list, use the `sorted()` function:

```python
a = [3, 1, 2]
b = a.sort()
print(a, b, sorted([5, 4]))
```

```output
[1, 2, 3] None [4, 5]
```

Useful functions and operators: `len()`, `min()`, `max()`, `sum()`, `in` and `not in`.

```python
x = [4, 8, 15]
print(8 in x, 5 not in x, min(x), max(x), sum(x))
```

```output
True True 4 15 27
```

Two details of `insert`: if the index is larger than the length of the list, the element is added at the end. With a negative index the element is put **before** the element at that position. `+` joins two lists, and `*` repeats a list:

```python
x = [1, 2]
x.insert(10, 3)
x.insert(-1, 0)
print(x)
print(x + [9], [0] * 3)
```

```output
[1, 2, 0, 3]
[1, 2, 0, 3, 9] [0, 0, 0]
```

## Copies and references

This is one of the most important exam topics. `b = a` does **not** copy a list: both names point to **the same list**. If you change it through `b`, you see the change in `a` too. For a real copy, use `a[:]`, `a.copy()` or `list(a)`.

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
print(a, c)
```

```output
[1, 2, 3, 4] [1, 2, 3]
```

## Looping over a list

To read the elements, `for x in the_list` is enough. If you need to **change** the elements, loop over the indexes:

```python
scores = [7, 3, 9]
total = 0
for s in scores:
    total += s
print(total)
for i in range(len(scores)):
    scores[i] *= 10
print(scores)
```

```output
19
[70, 30, 90]
```

## List comprehensions

A way to build a list in one line: `[expression for x in sequence if condition]`. The `if` part is optional.

```python
squares = [x * x for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
print(squares, evens)
```

```output
[0, 1, 4, 9, 16] [0, 2, 4, 6, 8]
```

## Nested lists: matrices

A list of lists is a table, or a matrix. You access it as `m[row][column]`. Build a matrix with a comprehension: `[[0] * 2] * 2` puts **the same inner list twice**, so changing one row changes both.

```python
m = [[1, 2, 3], [4, 5, 6]]
print(m[1][2], len(m), len(m[0]))
grid = [[0] * 2 for i in range(2)]
grid[0][0] = 1
bad = [[0] * 2] * 2
bad[0][0] = 1
print(grid, bad)
```

```output
6 2 3
[[1, 0], [0, 0]] [[1, 0], [1, 0]]
```

## How to solve it

**In slicing questions**, write both kinds of index under the list:

```text
 value:     5   10   15   20   25
 index:     0    1    2    3    4
 negative: -5   -4   -3   -2   -1
```

Then start at `start`, move by `step`, and stop **before** reaching `stop`:

```python
x = [5, 10, 15, 20, 25]
print(x[-1:1:-2])
print(x[1:-1])
```

```output
[25, 15]
[10, 15, 20]
```

`x[-1:1:-2]`: start at index 4 (25), go two steps back to index 2 (15). The next one would be index 0, but that is past the stop (1). `x[1:-1]`: from index 1 up to index 4 (4 excluded).

**In reference questions**, draw an arrow from every name: which names point to the same list? `=` adds an arrow, while `[:]` and `copy()` create a new list.

## Common traps

!!! warning "Frequent mistakes"
    - `x[len(x)]` → `IndexError`, but `x[2:100]` is not an error.
    - `sort()`, `append()`, `insert()` and `reverse()` return `None`: `x = x.sort()` loses the list.
    - `b = a` is not a copy. Copies: `a[:]`, `a.copy()`, `list(a)`.
    - `insert(-1, v)` does not put the element at the end but **before** the last element.
    - `[[0] * n] * m` gives a matrix whose rows are all the same list.
    - `del x[i]` deletes an element, `del x` deletes the variable.

## Check yourself

```quiz
? What is the output of the following code?
| x = [1, 2, 3, 4, 5]
| print(x[-4:-1])
+ `[2, 3, 4]`
- `[2, 3, 4, 5]`
- `[4, 3, 2]`
- `[1, 2, 3, 4]`
> Index −4 is 2 and index −1 is 5, but the stop is excluded: [2, 3, 4].

? What is the output of the following code?
| x = [1, 2, 3]
| y = x
| y[0] = 9
| print(x)
- `[1, 2, 3]`
+ `[9, 2, 3]`
- `[9]`
- `[1, 2, 3, 9]`
> `y = x` does not copy: both names point to the same list.

? What is the output of the following code?
| x = [4, 2, 8]
| print(x.sort())
- `[2, 4, 8]`
+ `None`
- `[8, 4, 2]`
- `[4, 2, 8]`
> `sort()` sorts the list in place and returns `None`.

? What is the output of the following code?
| x = [0, 1, 2, 3]
| del x[::2]
| print(x)
- `[0, 2]`
+ `[1, 3]`
- `[]`
- `[2, 3]`
> `x[::2]` is indexes 0 and 2 (the values 0 and 2). They are deleted, leaving [1, 3].

? What is the output of the following code?
| print([i * 2 for i in range(4) if i % 2])
- `[0, 4]`
+ `[2, 6]`
- `[0, 2, 4, 6]`
- `[1, 3]`
> `i % 2` is truthy only for odd `i` (1 and 3). They are doubled: [2, 6].

? What is the output of the following code?
| x = [[1, 2], [3, 4]]
| print(x[1][0] + x[-1][-1])
- `5`
+ `7`
- `6`
- `4`
> `x[1][0]` = 3 and `x[-1][-1]` = 4. 3 + 4 = 7.
```
