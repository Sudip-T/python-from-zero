# Module 0: Setup and Programming Basics

**Goal:** understand the basic ideas of programming, set up your computer, and run your first Python program.

**Time:** about 3 to 4 weeks at 3 lessons a week (roughly 4.5 hours of lessons, plus practice).

**You need:** a Windows, macOS, or Linux computer and an internet connection. No programming experience is required.

Start here if you have never programmed before.

## Lessons

| # | Lesson | Time |
|---|---|---|
| 1 | [What Is Programming? Programs and Algorithms](lesson-01-what-is-programming/README.md) | 20 min |
| 2 | [What Is Python?](lesson-02-what-is-python/README.md) | 20 min |
| 3 | [Compiled vs Interpreted Languages](lesson-03-compiled-vs-interpreted/README.md) | 20-25 min |
| 4 | [Install Python 3 and Check the Version](lesson-04-install-python/README.md) | 20 min |
| 5 | [Terminal Basics](lesson-05-terminal-basics/README.md) | 25 min |
| 6 | [Choose Your Editor](lesson-06-choose-an-editor/README.md) | 20 min |
| 7 | [Running Python: The Shell (REPL) and Scripts](lesson-07-repl-and-scripts/README.md) | 20 min |
| 8 | [Your First Program: Hello, World!](lesson-08-first-program/README.md) | 25 min |
| 9 | [Comments and Docstrings](lesson-09-comments-and-docstrings/README.md) | 15 min |
| 10 | [Indentation](lesson-10-indentation/README.md) | 20 min |
| 11 | [Modules, Packages, and Libraries](lesson-11-modules-packages-libraries/README.md) | 35 min |
| 12 | [Installing Packages with pip](lesson-12-pip-and-packages/README.md) | 30 min |

## Checkpoint

After this module you should be able to:

### Understand (explain in your own words)

- What programming is, and what a **program** and an **algorithm** are (Lesson 1)
- How every program follows the pattern **input, processing, output** (Lesson 1)
- What Python is, why it is so popular, where it is used, and where it is not the best choice (Lesson 2)
- Why you learn **Python 3** and not Python 2 (Lesson 2)
- What **high-level**, **interpreted**, and **general-purpose** mean (Lesson 2)
- The difference between a **compiler** and an **interpreter**, and what Python does when you run a file: source code, then bytecode, then the virtual machine (Lesson 3)
- Why a typing (syntax) mistake is reported before the program starts, while many other errors only appear when the faulty line runs (Lesson 3)
- The difference between a **module**, a **package**, a **library**, and a **framework** (Lesson 11)
- What **PyPI**, **pip**, **site-packages**, and a **dependency** are (Lessons 11 and 12)
- Why the name you install with pip is sometimes different from the name you import, such as `Pillow` and `PIL` (Lesson 11)

### Set up your computer

- Install Python 3 from python.org and confirm it with `python --version` (or `python3 --version`) (Lesson 4)
- Fix the most common setup problems: the Windows PATH option, `python` vs `python3`, and the Microsoft Store alias (Lesson 4)
- Open a terminal, find out which folder you are in, list files, create folders, move between them, and create an empty file (Lesson 5)
- Install VS Code and the Python extension, select your Python interpreter, and open the integrated terminal (Lesson 6)

### Write and run code

- Write an algorithm as simple numbered steps before you code (Lesson 1)
- Run Python in two ways, the **shell (REPL)** and a **script file**, and choose the right one for the job (Lesson 7)
- Run a script from the terminal with `python filename.py` and from the Run button in VS Code (Lesson 7)
- Write a short program with `print()`, including quotes, several values, `sep`, and `end` (Lesson 8)
- Read a simple error message from the bottom up and recognise `SyntaxError` and `NameError` (Lesson 8)
- Add **comments** (`#`) that explain why, and a **docstring** at the top of a file, and print it with `__doc__` (Lesson 9)
- Use **4-space indentation** correctly, and fix `IndentationError` and `TabError` (Lesson 10)

### Use modules, packages, and pip

- Use the standard library with `import math` and `from math import sqrt` (Lesson 11)
- Create your own module, and a small package with an `__init__.py` file, then import from them (Lesson 11)
- Avoid the classic mistake of naming your own file after a module you want to use, such as `math.py` (Lesson 11)
- Install, list, inspect, upgrade, and uninstall a package with `python -m pip` (Lesson 12)
- Use an installed package in a script, and check where it was installed (Lesson 12)
- Install packages safely by checking names carefully, and know that virtual environments (Module 3) keep each project's packages separate (Lesson 12)

If you can do all of these, move on to [Module 1](../module-01-fundamentals/README.md).

## PDF

The combined PDF for this module is saved in `pdf/` when the module is complete.