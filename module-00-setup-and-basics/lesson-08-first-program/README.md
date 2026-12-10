# Lesson 8: Your First Program: Hello, World!

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 25 minutes

## Goal

By the end of this lesson you can write a short program with `print()`, run it, and read simple error messages.

## Before you start

[Lesson 7: The Python Shell and Scripts](../lesson-07-repl-and-scripts/README.md)

## 1. Hello, World!

For decades, the first program people write in a new language prints "Hello, World!". In Python it is one line:

```python
print("Hello, World!")
```

**Output**

```
Hello, World!
```

`print()` is a **function** that shows something on the screen. The text inside the quotes is a **string**. You will learn functions properly in a later module. For now, remember that `print()` displays whatever you put inside the brackets.

## 2. Quotes

You can use single or double quotes. Use the other type when your text contains one:

```python
print("Hello")
print('Single quotes work too')
print("It's easy to mix quotes")
print('She said "hi"')
```

## 3. Printing several values

Separate values with commas. `print()` puts a space between them:

```python
print("Age:", 30)
print("Python", "is", "fun")
```

## 4. `sep` and `end`

```python
print("2026", "12", "09", sep="-")   # 2026-12-09

print("Loading", end="...")
print("done")                         # Loading...done
```

- `sep` changes what goes **between** values.
- `end` changes what goes at the **end** (the default is a new line).

An empty `print()` prints a blank line.

All of these examples are in [`examples/print_options.py`](examples/print_options.py).

## Common mistakes

| Code | Error | Why |
|---|---|---|
| `print("Hello)` | `SyntaxError` | The closing quote is missing |
| `Print("Hello")` | `NameError` | Python is case sensitive. The function is `print`. |
| `print "Hello"` | `SyntaxError` | Python 3 needs brackets |

Tip: read an error message from the bottom up. The last line tells you the kind of error, and the lines above tell you where it happened.

## Exercises

1. Create `about_me.py` that prints your name, your city, and one reason you are learning Python, each on its own line.
2. Use `sep` to print the date `09-12-2026` from three separate values.
3. Print `Loading...done` on one line using `end`.

Starter file: [`exercises/about_me.py`](exercises/about_me.py)  |  Solution: [`solutions/about_me.py`](solutions/about_me.py) (try first!)

## Quick check
 
1. Which function shows text on the screen?
2. What is the difference between `sep` and `end`?
3. Why does `Print("Hello")` cause an error?
4. What do we call text inside quotes in Python?

<details>
<summary>Show the answers</summary>

1. `print()`.
2. `sep` changes the separator between values. `end` changes what is printed at the end.
3. Python is case sensitive. `Print` is not the same as `print`.
4. A string.

</details>

## Recap

- `print("text")` shows text on the screen.
- `sep` and `end` change how `print()` joins and ends its output.
- Read error messages carefully. They tell you what went wrong.

## Next lesson

[Lesson 9: Comments and Docstrings](../lesson-09-comments-and-docstrings/README.md)
