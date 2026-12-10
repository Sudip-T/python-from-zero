# Lesson 3: Compiled vs Interpreted Languages

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20-25 minutes

## Goal

By the end of this lesson you can explain how a computer runs code written in Python, and how that differs from a compiled language.

## Before you start

You only need to have read [Lesson 2: What Is Python?](../lesson-02-what-is-python/README.md). No other knowledge is needed. You don't have to install anything yet. This lesson is reading only, and you'll install Python in Lesson 4.

## Why this matters

Understanding this lesson explains two things you'll notice very soon:

- Why you have to **install Python** before your programs can run.
- Why a `.py` file isn't a program you double-click like a game or an app.

It also helps you understand error messages later, because you'll know *when* Python finds a problem.

## Key words in this lesson

Don't memorize these. Come back to this list whenever a word is unclear.

| Word | Plain meaning |
|---|---|
| **Source code** | The text you write, for example the contents of `hello.py`. |
| **Machine code** | The low-level instructions (long sequences of 0s and 1s) that a computer's processor understands directly. |
| **Compiler** | A tool that translates a whole program into machine code before it runs. |
| **Interpreter** | A program that reads your code and carries it out while the program is running. |
| **Executable** | A finished program file the computer can run directly, such as an `.exe` on Windows. |
| **Bytecode** | A simplified set of instructions Python creates from your code. It is not machine code, so the processor can't run it directly. |
| **Virtual machine** | A program that carries out bytecode instructions. Think of it as a simple pretend computer running inside your real one. |
| **CPython** | The standard, most common version of Python. When people say "Python", they usually mean CPython. |

## 1. The problem

Computers only understand **machine code**: the low-level instructions a processor can run, written as long sequences of 0s and 1s.

Humans write **source code** in languages like Python, which a computer cannot run directly. Something has to translate it. There are two main approaches.

## 2. Compiled languages

A **compiler** translates the *whole* program into machine code *before* it runs. The result is a file (for example an `.exe` on Windows) that the computer runs directly.

Examples: C, C++, Go, Rust.

**Analogy:** a compiler is like translating an entire book into another language before publishing it. Translating takes time up front, but afterward anyone can read the finished book quickly.

```text
Compiled:   source code  →  [compiler]  →  executable file  →  computer runs it
```

## 3. Interpreted languages

An **interpreter** reads your code and carries it out while the program is running, instead of making a separate finished program first.

Examples: Python, Ruby.

**Analogy:** an interpreter is like a live translator at a conference. They translate each sentence as the speaker talks. You get results straight away, but the translator has to be there the whole time.

> **A small twist:** in real life, many languages are a mix of both ideas. Python first turns your code into **bytecode** (a simpler set of instructions) and then runs it immediately. You'll see exactly how in section 5.

## 4. Comparison

| | Compiled | Interpreted |
|---|---|---|
| Translation | Whole program, before running | While running |
| Typical speed | Usually faster | Usually slower |
| Testing an idea | Compile, then run | Run immediately |
| Sharing the program | Share the executable | The user needs the interpreter |
| Error discovery | Many errors found before the program starts | Many errors found when that line runs |

Most modern languages mix both ideas, so treat this table as a general guide, not a strict rule.

## 5. What Python really does

Imagine a file called `hello.py` containing one line:

```python
print("Hello, world!")
```

When you run `python hello.py`, roughly this happens:

1. Python reads your source file.
2. It translates the code into **bytecode**.
3. The **Python virtual machine** runs the bytecode, one instruction at a time.
4. You see the output: `Hello, world!`

```text
Python:   source code  →  [Python]  →  bytecode  →  [virtual machine]  →  output
```

This is how CPython works. You don't have to manage any of these steps. That's why Python *feels* interpreted: you write code, run it, and see the result right away.

> **Curious?** Later you may notice a folder called `__pycache__` next to your files. That's where Python saves bytecode so it can start faster next time. You can ignore it.

**Why this matters to you:** you can write a line, run it immediately, and see the result. That quick feedback makes learning faster.

### When does Python find mistakes?

Python finds different kinds of mistakes at different moments. Look at this program:

```python
print("Step 1")
print("Step 2")
print(10 / 0)
```

Running it prints:

```text
Step 1
Step 2
ZeroDivisionError: division by zero
```

The first two lines ran successfully *before* Python hit the problem, because dividing by zero is only discovered when that line actually runs.

Typing mistakes are different. If you wrote `print("Step 1"` and forgot the closing bracket, Python would complain *before running anything*, during the translation to bytecode.

So in Python:

- **Typing (syntax) mistakes** are caught early, before the program starts.
- **Many other problems** only appear when the faulty line runs.

Compiled languages usually catch more kinds of mistakes before the program starts.

## Common misunderstandings

- **"Interpreted means Python never compiles."** Not quite. Python compiles your code to bytecode first. It just does it automatically, so you never notice.
- **"Slower means worse."** Not for most programs. For many tasks, how fast you can write and test code matters far more than how fast it runs. And heavy work is often handled by fast code written in other languages behind the scenes.
- **"A language is either compiled or interpreted."** Real languages are often a mix. Python is a good example.

## Exercises

1. In your own words, explain the difference between a compiler and an interpreter.
2. List the four steps that happen when you run `python hello.py`.
3. Give one advantage and one disadvantage of interpreted languages.
4. What is the only kind of code a computer's processor can run directly?
5. You're building a game that needs the highest possible speed. Would you lean toward a compiled or an interpreted language? Explain why.
6. Sort these into *usually compiled* or *usually interpreted*: C, Python, Rust, Ruby.

## Quick check

<details>
<summary>Show the answers</summary>

1. A compiler translates the whole program into machine code *before* it runs. An interpreter reads and carries out the code *while* the program is running.
2. Python reads the source file, translates it to bytecode, the Python virtual machine runs the bytecode, and you see the output.
3. Advantage: you can test ideas immediately without a separate build step. Disadvantage: it is usually slower than compiled code.
4. Machine code.
5. A compiled language (such as C++ or Rust), because compiled programs usually run faster. A good answer mentions speed as the reason. (Many real games also use a mix: a fast compiled engine with a scripting language on top.)
6. Usually compiled: C and Rust. Usually interpreted: Python and Ruby.

</details>

## Recap

- Computers only understand machine code, so source code must be translated.
- Compiled languages translate the whole program first. Interpreted languages translate while running.
- Python does a bit of both: it turns your code into bytecode, then runs it right away. This gives you fast feedback, which is great for learning.
- Python catches typing mistakes early, but many other problems only show up when the line runs.

## Next lesson

[Lesson 4: Install Python 3](../lesson-04-install-python/README.md)