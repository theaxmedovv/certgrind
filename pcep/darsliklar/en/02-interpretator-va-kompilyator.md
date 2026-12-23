---
title: Programs, interpreters and compilers
section: 1.1
summary: How a computer understands a program: machine code, compilation and interpretation, lexis, syntax and semantics
minutes: 10
---

This is the most theoretical part of module 1. There is little code here, but the exam always has a few "what does this term mean?" questions. If you know them, those points are easy.

## Programs and machine language

A computer (more precisely, its processor) can only perform very simple instructions: add two numbers, read a value from memory, compare, and so on. This set of instructions is called **machine language** (an instruction list, IL). It consists of numbers only and is very hard for people to read.

That is why programs are written in **high-level languages** that are closer to human language: Python, C, Java and others. Text written in such a language is called **source code**, and the file that stores it is a **source file**. Python source files usually have the `.py` extension.

For the machine to understand source code, it has to be translated into machine language. There are two ways to do that: **compilation** and **interpretation**.

## Compilation and interpretation

A **compiler** translates the source code into machine language **once, completely**, and saves the result as a separate file (for example, an `.exe` file on Windows). From then on the program runs from that file, and the source code is no longer needed.

An **interpreter** does not create a separate file. It reads the source code **every time the program runs**, checking and executing it line by line.

| | Compilation | Interpretation |
|---|---|---|
| When it is translated | once, before running | every time, while running |
| Result | an executable file (machine code) | no separate file |
| Speed | usually runs faster | usually runs slower |
| What the user needs | only the ready file | the source code and an interpreter |
| On another platform | must be compiled again | the same code runs wherever there is an interpreter |

**Python is an interpreted language.** To run a Python program, a Python interpreter must be installed on the computer. The most widely used, "reference" (canonical) interpreter is called **CPython**: it is written in C.

!!! info "A little history"
    Python was created by **Guido van Rossum** (the first version came out in 1991). The name comes not from the snake but from the comedy show "Monty Python's Flying Circus". Python is free and open source, and it works the same on Windows, macOS and Linux. Today we use **Python 3**: code written for Python 2 does not always work in Python 3.

## How the interpreter finds errors

The interpreter executes code line by line. If an error (an exception) happens while running, the program stops right there. **The lines before it have already been executed:**

```python
print("start")
print(10 / 0)
print("end")
```

```output
start
Traceback (most recent call last):
  File "<kod>", line 2, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```

`start` was printed because line 1 ran before the error. `end` was not printed: the program stopped at line 2.

A **syntax error** (SyntaxError) is different. Before executing anything, Python reads and checks the whole file. If a bracket is not closed somewhere, or something breaks the rules, **no line is executed at all**, not even the first one:

```py
print("start")
print("end"      # SyntaxError
```

## Lexis, syntax and semantics

Every language, whether English or Python, has four parts:

| Term | Meaning | Example in Python |
|---|---|---|
| **Alphabet** | the symbols you may use | letters, digits, `+`, `(`, `:` … |
| **Lexis** | the dictionary of "words" in the language | `if`, `while`, `print`, `42`, `"hello"`, `+=` |
| **Syntax** | the rules for building correct sentences from words | `if x > 0:` is correct, `if > x 0` is not |
| **Semantics** | the rules that decide whether a sentence makes sense | `10 / 0` is grammatically correct but meaningless |

A simple example helps you remember the difference. "The book is on the table" is a correct sentence. "On table the book is the" uses correct words in the wrong order: that is a **syntax** error. "The table read the book" is grammatically correct but makes no sense: that is a **semantic** error.

In Python, the interpreter finds a syntax error **before** the code runs. Some semantic errors appear only **while the code runs**, for example division by zero:

```python
x = 10
y = x - 10
print(x / y)
```

```output
Traceback (most recent call last):
  File "<kod>", line 3, in <module>
    print(x / y)
          ~~^~~
ZeroDivisionError: division by zero
```

Every line is syntactically correct. The error only appeared during execution, when it turned out that `y` is 0.

## How to solve it

Questions in this section usually ask for a definition. For example:

- *"A program that reads code line by line and executes it immediately is called…"* → an **interpreter**.
- *"A program that translates source code into machine language once and produces an executable file?"* → a **compiler**.
- *"The set of rules that determines whether instructions make sense?"* → **semantics**.
- *"The rules for combining words into sentences?"* → **syntax**.

For questions with code, remember the key rule: **lines before a runtime error are executed, but with a syntax error nothing runs at all.**

## Common traps

!!! warning "Frequent mistakes"
    - For the exam, Python is an **interpreted** language, not a compiled one.
    - An interpreter reads the code **every time** it runs. A compiler translates it once.
    - A compiled program usually runs faster, but it must be compiled separately for every platform.
    - With a syntax error even the first line does not run. With a runtime error, the lines before the error do run.
    - CPython is written in C. Python itself is free and open source.

## Check yourself

```quiz
? What is a program called that reads source code line by line while running and executes it?
- A compiler
+ An interpreter
- An assembler
- A debugger
> An interpreter does not create a separate file: it reads and executes the code every time. That is how Python works.

? What are the rules for combining words into correct instructions called?
- Lexis
+ Syntax
- Semantics
- Alphabet
> Lexis is the dictionary of words, syntax is the rules for combining them, semantics is meaning.

? What is the output of the following code?
| print("A")
| print(1 / 0)
| print("B")
- Only `ZeroDivisionError`, nothing is printed
+ `A` is printed, then the code raises `ZeroDivisionError`
- `A` and `B`
- `A`, `ZeroDivisionError` and `B`
> Line 1 runs before the error. The program stops at line 2, so `B` is not printed.

? CPython, the reference implementation of Python, is written in which language?
- Java
+ C
- Python
- JavaScript
> CPython is written in C. There are other implementations too, but the "canonical" Python is CPython.

? Which is an advantage of interpretation?
- The program always runs faster than a compiled one
- The user does not need an interpreter
+ The same source code runs on any platform that has an interpreter
- The code is translated only once
> The code is read every time, so it runs on any computer with an interpreter. Speed is an advantage of compilation.

? What happens when this file is run?
| print("A")
| print("B"
- `A` is printed, then `SyntaxError`
+ Nothing is printed: `SyntaxError`
- `A` and `B` are printed
- `A` is printed, then an empty line instead of `B`
> A syntax error is found before the code runs, so not even the first line is executed.
```
