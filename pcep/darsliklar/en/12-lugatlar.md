---
title: Dictionaries
section: 3.3
summary: Key–value pairs, get() and KeyError, adding and removing, in, looping with keys/values/items, and which values can be keys
minutes: 14
---

A dictionary stores values not by number but by **key**, like a word and its translation. Dictionary questions in the exam mostly check three things: what happens when you access a missing key, what happens with a duplicate key, and what a loop goes through.

## Building a dictionary

A dictionary is written in curly braces as `key: value` pairs. Keys **are unique**, while values may repeat as often as you like. `{}` is an empty dictionary (not an empty set!).

```python
stock = {"apple": 3, "pear": 5}
print(stock["apple"], len(stock))
empty = {}
print(type(empty), len(empty))
```

```output
3 2
<class 'dict'> 0
```

`len()` returns the number of **pairs** in the dictionary.

## Reading by key: [] and get()

`d[key]` returns the value. If the key is missing, you get a `KeyError`. The `get()` method does not raise an error: if the key is not found, it returns `None`, or the default value given as the second argument.

```python
stock = {"apple": 3, "pear": 5}
print(stock.get("plum"), stock.get("plum", 0))
print(stock["plum"])
```

```output
None 0
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    print(stock["plum"])
          ~~~~~^^^^^^^^
KeyError: 'plum'
```

## Adding, changing, deleting

- `d[k] = v` — **adds** the key if it is missing, otherwise **replaces** its value.
- `del d[k]` — deletes the pair (`KeyError` if the key is missing).
- `d.pop(k)` — deletes the pair and returns its value.
- `d.update(other)` — adds or updates the pairs from another dictionary.
- `d.popitem()` — removes the last added pair, and `d.clear()` removes everything.

```python
stock = {"apple": 3}
stock["pear"] = 5
stock["apple"] = 10
del stock["pear"]
print(stock)
stock.update({"kiwi": 7, "apple": 1})
print(stock)
print(stock.pop("kiwi"), stock)
```

```output
{'apple': 10}
{'apple': 1, 'kiwi': 7}
7 {'apple': 1}
```

If a key is written twice in a dictionary literal, there is no error: the **last value** wins, and the key keeps its first position.

```python
d = {"a": 1, "b": 2, "a": 3}
print(d, len(d))
```

```output
{'a': 3, 'b': 2} 2
```

## The in operator

`in` checks **keys only**. To look for a value, write `in d.values()`:

```python
d = {"a": 1, "b": 2}
print("a" in d, 1 in d, 2 in d.values())
```

```output
True False True
```

## keys(), values(), items() and loops

A plain `for` over a dictionary gives you its **keys**. `items()` gives you `(key, value)` pairs, which you can unpack into two variables straight away. Since Python 3.7, a dictionary keeps its elements **in the order they were added**.

```python
prices = {"tea": 2, "cake": 5}
for key in prices:
    print(key, end=" ")
print()
for key, value in prices.items():
    print(key, "=", value)
print(list(prices.keys()), list(prices.values()))
```

```output
tea cake
tea = 2
cake = 5
['tea', 'cake'] [2, 5]
```

To go through the keys in alphabetical order, use `sorted(d)`:

```python
ages = {"Bob": 17, "Ann": 15, "Cid": 16}
for name in sorted(ages):
    print(name, ages[name])
```

```output
Ann 15
Bob 17
Cid 16
```

## What can be a key

A key must be an **immutable** (hashable) value: a number, a string or a tuple. A list or a dictionary cannot be a key: that raises a `TypeError`. A value, on the other hand, can be anything.

```python
d = {(1, 2): "point", 10: "ten", 2.5: "float"}
print(d[(1, 2)], d[10], d[2.5])
```

```output
point ten float
```

A dictionary is mutable, just like a list: `b = a` does not make a copy. For a copy you need `a.copy()`.

```python
a = {"x": 1}
b = a
c = a.copy()
b["y"] = 2
print(a, c)
```

```output
{'x': 1, 'y': 2} {'x': 1}
```

## How to solve it

In a dictionary question, write down the **state** of the dictionary after every line. In particular, learn to recognise the counting pattern (how many times each element occurs):

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

```output
{'b': 1, 'a': 3, 'n': 2}
```

| Letter | `counts.get(ch, 0)` | Dictionary after |
|---|---|---|
| b | 0 | `{'b': 1}` |
| a | 0 | `{'b': 1, 'a': 1}` |
| n | 0 | `{'b': 1, 'a': 1, 'n': 1}` |
| a | 1 | `{'b': 1, 'a': 2, 'n': 1}` |
| n | 1 | `{'b': 1, 'a': 2, 'n': 2}` |
| a | 2 | `{'b': 1, 'a': 3, 'n': 2}` |

Checklist: (1) is the access done with `[]` or with `get()`, (2) does the key exist, (3) was the same key written again, (4) what does the loop go through: the keys, `values()` or `items()`.

## Common traps

!!! warning "Frequent mistakes"
    - A missing key: `d[k]` → `KeyError`, `d.get(k)` → `None`.
    - `in` checks the key, not the value.
    - A duplicate key is not an error: the last value wins.
    - `for x in d` gives the keys. For pairs you need `d.items()`.
    - A list cannot be a key, a tuple can.
    - `{}` is an empty dictionary.

## Check yourself

```quiz
? What is the output of the following code?
| d = {"a": 1, "b": 2, "a": 3}
| print(len(d), d["a"])
- `3 1`
+ `2 3`
- `3 3`
- The code raises `KeyError`
> Keys do not repeat: the value of "a" is replaced by 3. The dictionary keeps two pairs.

? What is the output of the following code?
| d = {1: "x", 2: "y"}
| print(d.get(3, "z"))
- `None`
+ `z`
- The code raises `KeyError`
- `3`
> There is no key 3, so `get()` returns its second argument.

? What is the output of the following code?
| d = {"k": 1}
| print(d["K"])
- `1`
- `None`
+ The code raises `KeyError`
- The code raises `NameError`
> Keys are case-sensitive: there is no key "K".

? What is the output of the following code?
| d = {"x": 10, "y": 20}
| print(10 in d, "y" in d)
- `True True`
+ `False True`
- `True False`
- `False False`
> `in` only checks the keys. 10 is a value, not a key.

? What is the output of the following code?
| d = {}
| d[1] = "a"
| d[2] = "b"
| d[1] = "c"
| print(list(d.values()))
- `['a', 'b', 'c']`
+ `['c', 'b']`
- `['b', 'c']`
- `['a', 'b']`
> `d[1] = "c"` does not add a new pair: it replaces the value of key 1. The order stays the same.

? What is the output of the following code?
| d = {"a": 1, "b": 2}
| s = ""
| for k, v in d.items():
|     s += k * v
| print(s)
+ `abb`
- `ab`
- `3`
- `a1b2`
> "a" * 1 = "a" and "b" * 2 = "bb". Put together, they give "abb".
```
