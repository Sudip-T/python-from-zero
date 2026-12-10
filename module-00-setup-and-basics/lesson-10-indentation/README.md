# Lesson 10: Indentation

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson you understand why Python uses indentation, can write correctly indented code, and can fix the most common indentation errors.

## Before you start

[Lesson 9: Comments and Docstrings](../lesson-09-comments-and-docstrings/README.md)

## 1. Why indentation matters

Many languages use curly brackets `{ }` to group lines of code. Python uses **indentation**, the spaces at the start of a line. The indentation tells Python which lines belong together in a **block**.

```python
if True:
    print("Inside the block")
print("Outside the block")
```

Don't worry about `if` yet. You will learn it in Module 1. Just notice that the indented line belongs to the `if`, and the line without indentation does not.

## 2. The rules

- Use **4 spaces** for each level. This is the standard from PEP 8, Python's style guide.
- Be **consistent**. Don't mix tabs and spaces in one file.
- A line ending in a colon `:` expects an indented block on the next line.
- All lines in the same block must have the same indentation.

In VS Code, pressing the **Tab** key inserts spaces by default. Check the bottom bar to see "Spaces: 4".

## 3. Common errors

**Unexpected indent**

```python
print("Hello")
    print("World")   # IndentationError: unexpected indent
```

Fix: remove the extra spaces.

**Missing indent**

```python
if True:
print("Hi")          # IndentationError: expected an indented block after 'if' statement on line 1
```

Fix: indent the line under the `if`.

**Mixed tabs and spaces**

Python raises `TabError: inconsistent use of tabs and spaces in indentation`. Fix: convert everything to spaces (in VS Code, use the "Convert Indentation to Spaces" command).

## Real-world use

Every Python program you will read or write, from small scripts to Django projects, relies on indentation. Consistent indentation also makes your code easy for teammates to read.

## Exercises

1. Run [`exercises/fix_indentation.py`](exercises/fix_indentation.py), read the first error, and fix it. Repeat until the script prints three lines.
2. In VS Code, check the indentation setting in the bottom bar. Is it spaces or tabs, and how many?
3. In your own words, explain what a block is.

Solution: [`solutions/fix_indentation.py`](solutions/fix_indentation.py) (try first!)

## Quick check

1. How many spaces should you use for each level of indentation?
2. Which error appears when a line is indented unexpectedly?
3. Is it fine to mix tabs and spaces in one file?
4. What is a block?

<details>
<summary>Show the answers</summary>

1. 4 spaces.
2. `IndentationError`.
3. No. It causes a `TabError` and is confusing.
4. A group of lines that belong together, shown by the same indentation.

</details>

## Recap

- Python uses indentation to group code into blocks.
- Use 4 spaces per level and stay consistent.
- A colon at the end of a line means "an indented block comes next".

## Next lesson

[Lesson 11: Modules, Packages, and Libraries](../lesson-11-modules-packages-libraries/README.md)