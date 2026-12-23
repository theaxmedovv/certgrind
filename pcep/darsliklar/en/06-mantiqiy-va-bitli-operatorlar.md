---
title: Relational, Boolean and bitwise operators
section: 1.4
summary: The == != < > operators, and, or, not with short-circuit evaluation, the & | ^ ~ << >> bitwise operators and the full priority table
minutes: 15
---

This lesson covers the remaining operators used in conditions and calculations. At the end there is the full priority table of all operators: that is exactly what you need to evaluate "mixed" expressions in the exam.

## Relational operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `3 == 3.0` | `True` |
| `!=` | not equal to | `3 != 4` | `True` |
| `<`, `>` | less than, greater than | `2 > 5` | `False` |
| `<=`, `>=` | less or equal, greater or equal | `5 >= 5` | `True` |

A comparison always gives `True` or `False`. Do not confuse `=` (assignment) with `==` (comparison).

- An int and a float are compared by value: `1 == 1.0` → `True`.
- A string and a number are **never equal**, but that is not an error either: `"5" == 5` → `False`.
- Strings are compared character by character, by character code. Uppercase letters come "before" lowercase ones (`"Z" < "a"`). And `"10" < "9"` is `True`, because the first characters are compared: `"1"` < `"9"`.

```python
print(1 == 1.0, "5" == 5, 3 != 3.0)
print("apple" < "banana", "Zoo" < "apple", "10" < "9")
```

```output
True False False
True True True
```

You cannot compare a string and a number with `<` or `>`: that is a `TypeError`.

```python
print("5" < 5)
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("5" < 5)
          ^^^^^^^
TypeError: '<' not supported between instances of 'str' and 'int'
```

In Python you can chain comparisons: `1 < x < 10` means `1 < x and x < 10`.

```python
x = 5
print(1 < x < 10, 10 < x < 20)
```

```output
True False
```

## Boolean operators: not, and, or

| A | B | `A and B` | `A or B` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

`not` turns a value into its opposite. Their priorities are **`not` → `and` → `or`**. All comparisons are evaluated **before** them:

```python
print(not True, True and False, True or False)
print(not 1 == 2, True or False and False)
```

```output
False False True
True True
```

`not 1 == 2` → `not (1 == 2)` → `not False` → `True`. `True or False and False` → `True or (False and False)` → `True`.

## Truthy and falsy values

Any value can be used as a condition. These are considered **false** (falsy): `False`, `None`, `0`, `0.0`, the empty string `""`, the empty list `[]`, the empty tuple `()` and the empty dictionary `{}`. Everything else is **true** (truthy), including `" "` (a string with a space), `"False"` and `[0]`.

```python
print(bool(0), bool(0.0), bool(""), bool(None), bool([]))
print(bool(7), bool(" "), bool("False"), bool([0]))
```

```output
False False False False False
True True True True
```

## and and or return an operand

An important rule that many people do not know: `and` and `or` do not always return `True`/`False`. They return **one of the operands**:

- `A or B`: if `A` is truthy, it returns `A`, otherwise `B`.
- `A and B`: if `A` is falsy, it returns `A`, otherwise `B`.

```python
print(0 or 5, 3 and 4, 0 and 7, None or "default")
```

```output
5 4 0 default
```

This is called **short-circuit evaluation**: as soon as the result is known, the second part is not evaluated at all. That is why the code below does not raise a division-by-zero error:

```python
x = 0
print(x != 0 and 10 / x > 1)
print(x == 0 or 10 / x > 1)
```

```output
False
True
```

## Bitwise operators

Bitwise operators work on **every bit of the binary form** of an integer:

| Operator | Name | Rule |
|---|---|---|
| `&` | bitwise AND | 1 if both bits are 1 |
| `|` | bitwise OR | 1 if at least one bit is 1 |
| `^` | bitwise XOR (exclusive or) | 1 if the bits are different |
| `~` | bitwise NOT | `~x` = `-x - 1` |
| `<<` | shift left | `x << n` = `x * 2**n` |
| `>>` | shift right | `x >> n` = `x // 2**n` |

```python
a = 12  # 0b1100
b = 10  # 0b1010
print(a & b, a | b, a ^ b)
print(~a, a << 2, a >> 2)
```

```output
8 14 6
-13 48 3
```

If you write the bits in columns, it is easy to calculate:

```text
  1100  (12)      1100  (12)      1100  (12)
& 1010  (10)    | 1010  (10)    ^ 1010  (10)
  ----            ----            ----
  1000  (8)       1110  (14)      0110  (6)
```

Do not confuse `and` with `&`: `and` is a Boolean operator that returns an operand, while `&` works on bits.

```python
print(4 and 2, 4 & 2, 4 or 2, 4 | 2)
```

```output
2 0 4 6
```

## The full priority table

| # | Operators | Kind |
|---|---|---|
| 1 | `**` | exponentiation |
| 2 | `+x`, `-x`, `~x` | unary |
| 3 | `*`, `/`, `//`, `%` | multiplication and division |
| 4 | `+`, `-` | addition and subtraction |
| 5 | `<<`, `>>` | shifts |
| 6 | `&` | bitwise AND |
| 7 | `^` | bitwise XOR |
| 8 | `|` | bitwise OR |
| 9 | `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `is` | comparisons |
| 10 | `not` | Boolean NOT |
| 11 | `and` | Boolean AND |
| 12 | `or` | Boolean OR |

```python
print(1 + 2 << 1, 6 & 3 | 8, not 0 + 1)
```

```output
6 10 False
```

`1 + 2` comes first (3), then `3 << 1` = 6. `6 & 3` = 2, then `2 | 8` = 10. `not 0 + 1` = `not (0 + 1)` = `not 1` = `False`.

## How to solve it

Evaluate a mixed Boolean expression **layer by layer** by priority: arithmetic first, then comparisons, then `not`, `and`, and finally `or`.

```python
print(not 0 or 3 > 4 and 1)
```

```output
True
```

1. Comparison: `3 > 4` → `False`. The expression is now `not 0 or False and 1`.
2. `not`: `not 0` → `True`. Now: `True or False and 1`.
3. `and`: `False and 1` → `False` (the first operand is falsy, so it is returned). Now: `True or False`.
4. `or`: `True`.

**In bitwise questions**, convert the numbers to binary, write them in columns and work out each column separately. For `~x`, remember the formula: `-x - 1`.

## Common traps

!!! warning "Frequent mistakes"
    - `and`/`or` return an operand: `0 or 5` → `5`, `3 and 4` → `4`.
    - If all operands are falsy, `or` returns the **last** one: `0 or "" or None` → `None`.
    - `"10" < "9"` → `True`: strings are compared character by character.
    - `"5" == 5` → `False` (not an error), but `"5" < 5` is a `TypeError`.
    - `~5` → `-6`: neither `5` nor `-5`.
    - `4 and 2` → `2`, but `4 & 2` → `0`.
    - `not` is applied after comparisons: `not 1 == 2` → `True`.

## Check yourself

```quiz
? What is the output of the following code?
| print(5 > 3 and 2 > 4 or not False)
+ `True`
- `False`
- `None`
- The code raises `TypeError`
> `5 > 3` → True and `2 > 4` → False. `True and False` → False, `not False` → True. `False or True` → True.

? What is the output of the following code?
| print(0 or "" or None)
- `0`
- `False`
+ `None`
- `True`
> All operands are falsy, so `or` returns the last operand: `None`.

? What is the output of the following code?
| print(9 & 5, 9 | 5)
+ `1 13`
- `13 1`
- `14 4`
- `True True`
> 9 = 1001 and 5 = 0101. `&` → 0001 = 1, `|` → 1101 = 13.

? What is the output of the following code?
| print(~5)
- `-5`
+ `-6`
- `10`
- `2`
> `~x` = −x − 1, so `~5` = −6.

? What is the output of the following code?
| print(1 << 3 >> 1)
+ `4`
- `16`
- `2`
- `8`
> `<<` and `>>` have the same priority, left to right: `1 << 3` = 8, `8 >> 1` = 4.

? What is the output of the following code?
| print("abc" < "abd", "B" > "a")
+ `True False`
- `True True`
- `False False`
- `False True`
> "abc" and "abd" differ in the third character: "c" < "d". The uppercase "B" (66) is less than the lowercase "a" (97).
```
