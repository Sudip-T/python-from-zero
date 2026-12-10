# Lesson 9: Comments and Docstrings

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 15 minutes

## Goal

By the end of this lesson you can add comments and a docstring to your code, and know what each one is for.

## Before you start

[Lesson 8: Your First Program](../lesson-08-first-program/README.md)

## 1. Comments

A **comment** starts with `#`. Python ignores everything after it on that line.

```python
# This is a comment. Python ignores it.
print("Visible")      # a comment can also follow code
# print("Hidden")     # putting # in front switches a line off
```

Good comments explain **why** you did something, not what the code obviously does.

| Weak comment | Better comment |
|---|---|
| `# add 1 to count` | `# skip the header row` |

**VS Code shortcut:** select lines and press `Ctrl+/` (`Cmd+/` on Mac) to switch comments on or off.

## 2. Docstrings

A **docstring** is a text in triple quotes at the very top of a file (or, later, of a function or class). It describes what the code does.

```python
"""Greeting program.

This script prints a welcome message.
"""

print("Welcome!")
print(__doc__)
```

`__doc__` holds the docstring, so the last line prints it. You will use docstrings inside functions and classes in later modules. The Python convention for writing them is described in PEP 257.

## 3. Comment or docstring?

| | Comment | Docstring |
|---|---|---|
| Written with | `#` | Triple quotes |
| Purpose | Explain a line or a decision | Describe a whole file, function, or class |
| Available at runtime? | No | Yes, via `__doc__` |

## 4. A word of caution

Don't comment every line, and keep comments up to date. A wrong comment is worse than none. Make names clear (Module 1) so that fewer comments are needed.

Example file: [`examples/commented.py`](examples/commented.py)

## Exercises

1. Open [`exercises/add_comments.py`](exercises/add_comments.py), add a docstring at the top, and add a comment above each print line.
2. Switch off one of the lines using `#` and run the file.
3. Print the docstring using `print(__doc__)`.

Solution: [`solutions/add_comments.py`](solutions/add_comments.py) (try first!)

## Quick check

1. Which symbol starts a comment in Python?
2. How is a docstring written, and what does it describe?
3. What is the VS Code shortcut to switch comments on or off?
4. What should a good comment explain?

<details>
<summary>Show the answers</summary>

1. `#`.
2. Docstrings use triple quotes and describe a file, function, or class.
3. `Ctrl+/` (`Cmd+/` on Mac).
4. Why the code does something.

</details>

## Recap

- Comments start with `#` and are ignored by Python.
- A docstring describes a file, function, or class in triple quotes.
- Write comments that explain why, not what.

## Next lesson

[Lesson 10: Indentation](../lesson-10-indentation/README.md)
