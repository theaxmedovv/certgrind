---
title: while and for loops
section: 2.2
summary: while and for, the three forms of range(), break and continue, else on loops, nested loops and counting iterations
minutes: 15
---

A loop repeats the same work many times. Loop questions in the exam usually ask one thing: *"how many times does the loop run, and what are the variables equal to at the end?"* In this lesson you will learn a reliable way to work that out.

## The while loop

The block of a `while` loop repeats **as long as** its condition is true. The condition is checked again before every iteration:

```python
i = 1
while i <= 3:
    print(i)
    i += 1
print("after:", i)
```

```output
1
2
3
after: 4
```

Note that after the loop `i` is 4, not 3. It was exactly when `i = 4` that the condition became false and the loop stopped.

If the condition is false on the very first check, the block **does not run even once**. If the condition never becomes false, the loop runs **forever**.

```python
n = 10
while n < 5:
    print("never")
print("n =", n)
```

```output
n = 10
```

## The for loop and range()

`for` takes every element of a sequence (a string, a list, a `range`) one by one. For a sequence of numbers you use `range()`:

| Form | Meaning | Elements |
|---|---|---|
| `range(5)` | from 0 up to 5 (5 excluded) | 0, 1, 2, 3, 4 |
| `range(2, 8)` | from 2 up to 8 | 2, 3, 4, 5, 6, 7 |
| `range(2, 8, 2)` | from 2, step 2 | 2, 4, 6 |
| `range(5, 0, -2)` | from 5 downwards, step −2 | 5, 3, 1 |

The main rule: **the stop value is never included**. If the step is positive and the start is greater than or equal to the stop, the `range` is empty.

```python
print(list(range(5)))
print(list(range(2, 8, 2)))
print(list(range(5, 0, -2)))
print(list(range(3, 3)), list(range(5, 1)))
```

```output
[0, 1, 2, 3, 4]
[2, 4, 6]
[5, 3, 1]
[] []
```

With `for` you can also go through strings and lists:

```python
for ch in "abc":
    print(ch, end=" ")
print()
for n in [10, 20, 30]:
    print(n * 2, end=" ")
print()
```

```output
a b c
20 40 60
```

## break and continue

- `break` **leaves the loop immediately**.
- `continue` skips the rest of the current iteration and goes **to the next iteration**.

```python
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 6:
        break
    print(n, end=" ")
print()
```

```output
1 3 5
```

Even numbers were skipped by `continue`. At `n = 7`, `break` stopped the loop.

Loops whose end is not known in advance are often written with `while True` and `break`:

```python
total = 0
while True:
    total += 3
    if total > 10:
        break
print(total)
```

```output
12
```

## else on a loop

In Python a loop can also have an `else`. It runs when the loop finishes **naturally, without `break`**. If the loop is stopped by `break`, the `else` does not run.

```python
for n in [3, 5, 7]:
    if n % 2 == 0:
        print("found even")
        break
else:
    print("no even numbers")
```

```output
no even numbers
```

`else` on a `while` loop works the same way. It runs even if the loop did not run a single time:

```python
i = 5
while i < 3:
    i += 1
else:
    print("else runs, i =", i)
```

```output
else runs, i = 5
```

## The loop variable after the loop

After a `for` loop ends, the loop variable keeps **the last value it got**. If you assign a new value to it inside the block, that does not affect the next iteration: `for` takes the next element anyway.

```python
for i in range(3):
    i = i * 10
    print(i, end=" ")
print()
print(i)
```

```output
0 10 20
20
```

## Nested loops

The inner loop runs **completely on every iteration** of the outer loop. A `break` in the inner loop leaves **only the inner** loop:

```python
for i in range(1, 4):
    for j in range(1, 4):
        if j > i:
            break
        print(i * j, end=" ")
    print()
```

```output
1
2 4
3 6 9
```

## How to solve it

Make a **trace table**: on every iteration, write down the value of the loop variable and the other variables.

```python
count = 0
for i in range(2, 11, 3):
    count += i
print(count)
```

```output
15
```

| Iteration | `i` | `count` |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 5 | 7 |
| 3 | 8 | 15 |

`i` never reaches 11, because the stop value is excluded. The answer is 15.

Use the same method for `while`, but do not forget to check the condition **before** every iteration:

```python
n = 10
steps = 0
while n > 1:
    n //= 2
    steps += 1
print(n, steps)
```

```output
1 3
```

`n`: 10 → 5 → 2 → 1. Three iterations, and then `1 > 1` is false.

**Counting iterations quickly.** For `range(a, b, s)` with a positive step, the number of elements is (b − a) / s rounded **up**. For example, `range(1, 10, 4)`: 9 / 4 = 2.25 → 3 elements (1, 5, 9).

## Common traps

!!! warning "Frequent mistakes"
    - In `range(stop)` the stop is excluded: `range(3)` → 0, 1, 2.
    - `range(5, 1)` is empty, because the default step is +1.
    - The `else` of a loop runs only when there was no `break`.
    - A `break` in the inner loop does not stop the outer loop.
    - After a `for` loop the loop variable keeps its last value. A `while` counter usually ends up one past the limit.
    - If you forget to change the counter **before** a `continue` inside a `while`, the loop runs forever.

## Check yourself

```quiz
? How many stars (`*`) does this code print?
| for i in range(1, 10, 4):
|     print("*")
- 2
+ 3
- 4
- 9
> The values of `i` are 1, 5 and 9. The next one would be 13, which is past 10.

? What is the output of the following code?
| i = 0
| while i < 5:
|     i += 2
| print(i)
- `4`
- `5`
+ `6`
- `8`
> `i`: 0 → 2 → 4 → 6. `6 < 5` is false, so the loop stops.

? What is the output of the following code?
| for x in range(4):
|     if x == 2:
|         break
| else:
|     x = 100
| print(x)
+ `2`
- `3`
- `100`
- `4`
> The loop was stopped by `break`, so the `else` does not run and `x` stays 2.

? What is the output of the following code?
| total = 0
| for i in range(5):
|     if i == 3:
|         continue
|     total += i
| print(total)
- `10`
+ `7`
- `3`
- `6`
> 0 + 1 + 2 + 4 = 7. At `i = 3`, `continue` skips the addition.

? What is the output of the following code?
| for ch in "hey":
|     print(ch * 2, end="")
+ `hheeyy`
- `heyhey`
- `hh ee yy`
- `hey`
> Every letter is repeated twice, and because of `end=""` everything is printed on one line.

? What is the output of the following code?
| n = 0
| for i in range(3):
|     for j in range(i):
|         n += 1
| print(n)
- `9`
- `6`
+ `3`
- `0`
> The inner loop runs 0 times when `i = 0`, once when `i = 1` and twice when `i = 2`: 0 + 1 + 2 = 3.
```
