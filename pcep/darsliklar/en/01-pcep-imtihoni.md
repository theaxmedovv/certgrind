---
title: The PCEP-30-02 exam and its question types
section: kirish
summary: How the exam is built, how much each module is worth, and how to approach every type of question
minutes: 10
---

**PCEP** (Certified Entry-Level Python Programmer) is the entry-level certification of the Python Institute. It checks how well you understand the basics of Python: syntax, operators, conditions, loops, lists and dictionaries, functions and exceptions. These lessons explain every exam topic briefly and show **how a question on that topic is solved**.

## How the exam is built

| Item | Value |
|---|---|
| Number of questions | 30 |
| Time | 40 minutes |
| Passing score | 70% (about 21 correct answers) |
| Exam language | English |

The questions come from four modules, and each module has a different weight:

| Module | Topic | Weight | Out of 30 questions |
|---|---|---|---|
| 1 | Programming fundamentals: the interpreter, literals, operators, `print()` and `input()` | 18% | ~5 |
| 2 | Control flow: `if`, `while`, `for` | 29% | ~9 |
| 3 | Data collections: lists, tuples, dictionaries, strings | 25% | ~8 |
| 4 | Functions and exceptions | 28% | ~8 |

!!! tip "Where to start?"
    Most questions come from modules 2 and 4. But if you do not know module 1 well (operators and their priorities), you will not be able to evaluate the code in the other modules either. So read the lessons in order.

## Question types

The exam uses several kinds of questions. Our PCEP tests use the same kinds:

- **Single choice** — exactly one of the options is correct.
- **Multiple choice** — the text says something like *"Select two answers"*: you must mark exactly that many options.
- **Drag and drop**: matching (literal → data type), ordering (operator priorities) or grouping (legal / illegal names).
- **Code completion** (code gap / code insertion) — put the right piece of code into a gap.

Many questions ask the same thing: *"What is the expected output of the following code?"* That is why the most important skill is running code in your head (or on paper), line by line.

## Running code line by line

A reliable way to solve a code question is to write down the value of every variable after each line:

```python
x = 3
y = x * 2
x = y - x
print(x, y)
```

```output
3 6
```

1. `x = 3` → `x` is 3.
2. `y = x * 2` → `y` is 6.
3. `x = y - x` → the right-hand side is evaluated first: 6 − 3 = 3, so `x` is 3.
4. `print(x, y)` prints both values separated by a **space**: `3 6`.

Read the answer options **after** you have run the code. If you look at the options first, it is easy to pick a wrong answer just because it looks familiar.

## "Select two answers" questions

Check every option on its own: *"is this statement true?"* The number of true options must equal the number you were asked for. In our tests a question counts as correct only when **all** correct answers are marked.

Example: *Which two are legal variable names?* `2name`, `_name`, `my-name`, `name2`. A name cannot start with a digit and cannot contain a dash (`-`). So the answer is `_name` and `name2`.

```python
_name = 1
name2 = 2
print(_name + name2)
```

```output
3
```

## The answer can be "an error is raised"

In some questions the correct answer is *"the code raises an exception"*. For example, you cannot add a number to a string with `+`:

```python
print("Age: " + 15)
```

```output
Traceback (most recent call last):
  File "<kod>", line 1, in <module>
    print("Age: " + 15)
          ~~~~~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```

While running the code, ask yourself on every line: *is this operation allowed for values of these types?*

## Managing your time

30 questions in 40 minutes is about **80 seconds** per question. Do not get stuck on a hard one: mark it, move on and come back at the end. Do not leave any question unanswered: a guess is better than a blank.

## Check yourself

```quiz
? How many questions are there in the PCEP-30-02 exam?
- 20
+ 30
- 40
- 45
> 30 questions, 40 minutes, passing score 70%.

? Which module has the largest weight?
- Module 1: programming fundamentals
+ Module 2: control flow
- Module 3: data collections
- Module 4: functions and exceptions
> Module 2 is worth 29%, followed by module 4 (28%) and module 3 (25%).

? What is the output of the following code?
| a = 5
| a = a + 1
| print(a * 2)
- `10`
- `11`
+ `12`
- `a * 2`
> First `a` becomes 6, then `6 * 2` is evaluated: `12`.

? A question says "Select two answers". How many options do you mark?
- One — the most correct one
+ Exactly two
- All the ones that look correct
- At least three
> The number of marked options must equal the number you were asked for.

? What is the output of the following code?
| x = 4
| y = x
| x = x + 1
| print(x, y)
- `5 5`
+ `5 4`
- `4 4`
- `4 5`
> At `y = x`, the value 4 is stored in `y`. Later `x` changes, but `y` stays 4.
```
