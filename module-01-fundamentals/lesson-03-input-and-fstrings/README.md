# Lesson 3: Input, Type Conversion, and f-Strings

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 30 minutes

## Goal

By the end of this lesson you can read input from the user, convert it to the right type, and build clean messages with f-strings.

## Before you start

[Lesson 2: Python Data Types](../lesson-02-data-types/README.md)

## 1. Reading input with `input()`

`input()` shows a message, waits for the user to type something, and gives you what they typed.

```python
name = input("What is your name? ")
print("Nice to meet you,", name)
```

The text inside `input()` is the **prompt**. Put a space at the end so the user's typing doesn't touch it.

**Key fact: `input()` always returns a string**, even if the user types a number:

```python
age = input("Enter your age: ")
print(type(age))     # <class 'str'>
```

## 2. Converting types

Use `int()`, `float()`, and `str()` to convert a value from one type to another:

```python
age = int(input("Enter your age: "))
print(age + 1)

price = float(input("Enter the price: "))
print(price * 2)

print(str(100) + " percent")     # 100 percent
print(int("42") + 8)             # 50
print(int(7.9))                  # 7, int() cuts off the decimals
print(float(3))                  # 3.0
```

Forget the conversion and you get the error from Lesson 2:

```python
age = input("Enter your age: ")
print(age + 1)
```

```
TypeError: can only concatenate str (not "int") to str
```

Two more errors to know:

```python
int("abc")      # ValueError: invalid literal for int() with base 10: 'abc'
int("12.5")     # ValueError, because "12.5" isn't a whole number
```

To turn `"12.5"` into a whole number, go through a float first: `int(float("12.5"))` gives `12`. Handling bad input safely comes with exceptions in Module 4.

## 3. f-strings

**f-strings** (formatted string literals) provide a way to embed expressions inside string literals. The expressions are evaluated at runtime, and their values are inserted into the string. This method is concise and highly readable, making it popular for tasks involving dynamic strings.

Write `f` before the opening quote and put variables or expressions inside `{}`:

```python
name = "Sudip"
age = 25

print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")
print(f"{name.upper()} has {len(name)} letters.")
```

**Output**

```
My name is Sudip and I am 25 years old.
Next year I will be 26.
Sudip has 4 letters.
```

### Formatting numbers

Add a colon and a format after the value:

```python
price = 1234.5678
print(f"Price: {price:.2f}")        # Price: 1234.57   (two decimals)
print(f"Big number: {1234567:,}")   # Big number: 1,234,567
print(f"Discount: {0.256:.1%}")     # Discount: 25.6%
```

### Aligning text

`<` aligns left, `>` aligns right, and the number is the width:

```python
print(f"{'Item':<10}{'Price':>8}")
print(f"{'Pen':<10}{12.5:>8.2f}")
```

```
Item         Price
Pen          12.50
```

**Note on quotes:** inside the braces, use a different type of quote from the one around the f-string, as in `{'Item':<10}`. Newer versions of Python (3.12 and later) also allow the same quote, but using different quotes works everywhere.

### Older styles

You will see these in older code: `"Hello {}".format(name)` and `"Hello %s" % name`. Use f-strings in your own code.

All of these examples are in [`examples/fstrings.py`](examples/fstrings.py) and [`examples/input_demo.py`](examples/input_demo.py).

## 4. Escape characters

A backslash lets you write special characters inside a string:

| Code | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\"` | A quote inside a string |
| `\\` | A single backslash |

```python
print("Line one\nLine two")
print("Name:\tSudip")
print("She said \"hello\"")
print("C:\\Users\\Sudip")
```

See [`examples/escapes.py`](examples/escapes.py).

## Real-world use

Command-line tools, receipts, reports, and log messages all need user input and neatly formatted output. Later in the course, API responses and database rows are turned into messages with the same f-strings.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Forgetting to convert `input()` before maths | `TypeError` | Wrap it in `int()` or `float()` |
| Forgetting the `f` before the quote | The braces print as plain text: `{name}` | Add the `f` |
| Typing letters into an `int()` conversion | `ValueError` | Type a valid number (safe handling comes in Module 4) |
| Using `int("12.5")` | `ValueError` | `int(float("12.5"))` |

## Exercises

1. Ask for a name and an age, then print `Hello Sudip! Next year you will be 26.`
2. Ask for the price of an item and a quantity, then print the total with two decimals, for example `Total: 74.97`.
3. **Challenge:** ask for three marks and print the average to one decimal place.

Starter file: [`exercises/input_practice.py`](exercises/input_practice.py)  |  Solutions: [`solutions/input_practice.py`](solutions/input_practice.py) (try first!)

## Quick check

1. What type does `input()` return?
2. What does `f"{3.14159:.2f}"` print?
3. What does `int("12") + 3` give?
4. What does `int(7.9)` give?
5. Why does `int("12.5")` fail?

<details>
<summary>Show the answers</summary>

1. Always `str`.
2. `3.14`
3. `15`
4. `7`, because `int()` cuts off the decimals instead of rounding.
5. `"12.5"` is not a whole number, so Python raises a `ValueError`. Use `int(float("12.5"))` instead.

</details>

## Recap

- `input()` always gives you text, so convert it with `int()` or `float()` before doing maths.
- f-strings build clean messages: `f"Total: {total:.2f}"`.
- Escape characters such as `\n` and `\t` add new lines and tabs.

## Next lesson

Lesson 4: Arithmetic and Assignment Operators (coming soon)
