---
title: Tuples: immutable sequences
section: 3.2
summary: Building tuples (and the one-element tuple trap), indexing and slicing, immutability, unpacking, and tuples versus lists
minutes: 10
---

A tuple is very similar to a list: its elements are ordered, and indexing and slicing work the same way. There is one main difference: a tuple is **immutable**. Once it is created, you cannot replace, add or delete its elements.

## Building tuples

A tuple is usually written in parentheses, but in fact it is the **comma** that makes a tuple, not the parentheses. So:

- `(1, 2, 3)` and `4, 5` are tuples.
- `(6,)` is a one-element tuple. The comma is **required**.
- `(7)` is not a tuple but a plain `int`. Here the parentheses just surround an expression.

```python
a = (1, 2, 3)
b = 4, 5
c = (6,)
d = (7)
print(type(a), type(b), type(c), type(d))
```

```output
<class 'tuple'> <class 'tuple'> <class 'tuple'> <class 'int'>
```

An empty tuple is written as `()`. The `tuple()` function builds a tuple from a list or a string:

```python
empty = ()
print(len(empty), tuple([1, 2]), tuple("hi"))
```

```output
0 (1, 2) ('h', 'i')
```

## Indexing and slicing

Everything works as with lists. The only difference is that a slice is also a tuple:

```python
t = (10, 20, 30, 40)
print(t[0], t[-1], t[1:3], len(t))
```

```output
10 40 (20, 30) 4
```

## Immutability

Assigning a new value to a tuple element, or deleting it, raises a `TypeError`. Methods like `append`, `insert`, `remove` and `sort` do not exist for tuples at all.

```python
t = (1, 2, 3)
t[0] = 100
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    t[0] = 100
    ~^^^
TypeError: 'tuple' object does not support item assignment
```

```python
t = (1, 2, 3)
del t[0]
```

```output
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    del t[0]
        ~^^^
TypeError: 'tuple' object doesn't support item deletion
```

However, you can build a **new** tuple with `+` and `*` and assign it to the same name. That does not change the tuple: the old tuple is simply replaced by another one. `del t` (the whole tuple) works too:

```python
t = (1, 2, 3)
t = t + (4,)
print(t, t * 2)
```

```output
(1, 2, 3, 4) (1, 2, 3, 4, 1, 2, 3, 4)
```

**An important detail:** if a tuple contains a list, you can change **that list**. A tuple only "remembers" which objects it holds, not what is inside them:

```python
t = (1, [2, 3])
t[1].append(4)
print(t)
```

```output
(1, [2, 3, 4])
```

## Methods and functions

A tuple has only two methods: `count()` and `index()`. `len()`, `min()`, `max()`, `sum()`, `sorted()` and `in` also work. `sorted()` returns a **list**:

```python
t = (3, 1, 3, 2)
print(t.count(3), t.index(2), 2 in t, sorted(t))
```

```output
2 3 True [1, 2, 3, 3]
```

## Unpacking

You can assign the elements of a tuple to several variables at once. The number of variables must **equal** the number of elements, otherwise you get a `ValueError`. Swapping two variables works the same way:

```python
point = (3, 4)
x, y = point
print(x + y)
a, b = 1, 2
a, b = b, a
print(a, b)
```

```output
7
2 1
```

When looping over a list of tuples, you can unpack each tuple straight away:

```python
pairs = [(1, "a"), (2, "b")]
for number, letter in pairs:
    print(number, letter)
```

```output
1 a
2 b
```

## Tuples and lists

| | List | Tuple |
|---|---|---|
| Written as | `[1, 2]` | `(1, 2)` or `1, 2` |
| Can it be changed | yes (mutable) | no (immutable) |
| Methods | many: `append`, `sort`, `pop` … | only `count`, `index` |
| Indexing, slicing, `in`, `len` | yes | yes |
| Can it be a dictionary key | no | yes |
| When to use it | when the data keeps changing | when the data must not change |

## How to solve it

For a tuple question, ask three questions:

1. **Is this really a tuple?** Look for the comma: `(5)` is an int, `(5,)` is a tuple.
2. **Does the code try to change the tuple itself?** (`t[i] = …`, `del t[i]`, `t.append`) If so, the answer is an error (`TypeError` or `AttributeError`).
3. **Is a new tuple being built?** `+`, `*` and slicing always give a new tuple.

```python
t = (1, 2) * 2 + (3,)
print(t, len(t), t[::-2])
```

```output
(1, 2, 1, 2, 3) 5 (3, 1, 1)
```

`(1, 2) * 2` → `(1, 2, 1, 2)`, then `+ (3,)` → `(1, 2, 1, 2, 3)`. `t[::-2]` takes every second element from the end: indexes 4, 2 and 0 → `(3, 1, 1)`.

## Common traps

!!! warning "Frequent mistakes"
    - `(5)` is not a tuple but an `int`. A one-element tuple is `(5,)`.
    - `t[0] = …` and `del t[0]` raise a `TypeError`.
    - A list inside a tuple **can** be changed.
    - `tuple("abc")` → `('a', 'b', 'c')`.
    - `sorted(t)` returns a list, not a tuple.
    - If the number of variables in unpacking does not match the number of elements, you get a `ValueError`.

## Check yourself

```quiz
? What is the output of the following code?
| t = (1,) * 3
| print(t)
- `(3,)`
+ `(1, 1, 1)`
- `[1, 1, 1]`
- `3`
> `(1,)` is a one-element tuple. `* 3` repeats it three times.

? What is the output of the following code?
| t = (5)
| print(type(t))
- `<class 'tuple'>`
+ `<class 'int'>`
- `<class 'list'>`
- `5`
> There is no comma, so this is just a number in parentheses.

? What is the output of the following code?
| t = (1, 2, 3)
| t[1] = 5
| print(t)
- `(1, 5, 3)`
+ The code raises `TypeError`
- `(1, 2, 3)`
- The code raises `ValueError`
> A tuple is immutable: you cannot assign a new value to an element.

? What is the output of the following code?
| t = ([1], 2)
| t[0].append(3)
| print(t)
- `([1], 2)`
+ `([1, 3], 2)`
- The code raises `TypeError`
- `([1], 2, 3)`
> The tuple did not change: it still holds the same list. But the list itself is mutable.

? What is the output of the following code?
| a, b, c = (1, 2, 3)[::-1]
| print(a)
- `1`
+ `3`
- `(3, 2, 1)`
- The code raises `ValueError`
> `(1, 2, 3)[::-1]` → `(3, 2, 1)`. After unpacking, `a` = 3.

? What is the output of the following code?
| print(tuple("hi") + (1,))
- `('hi', 1)`
+ `('h', 'i', 1)`
- `('h', 'i', (1,))`
- The code raises `TypeError`
> `tuple("hi")` splits the string into letters: ('h', 'i'). Then (1,) is added to it.
```
