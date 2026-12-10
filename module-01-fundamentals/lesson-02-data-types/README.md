# Lesson 2: Python Data Types

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 30 minutes

## Goal

By the end of this lesson you can name Python's five basic data types, check the type of any value, and explain what dynamic typing means.

## Before you start

[Lesson 1: Variables and Naming Rules](../lesson-01-variables-and-naming/README.md)

## 1. Why types matter

Every value in Python has a **type**, which decides what you can do with it. The same symbol can behave differently depending on the type:

```python
print(5 + 5)       # 10     (numbers are added)
print("5" + "5")   # 55     (text is joined together)
```

## 2. The five basic types

### int: whole numbers

```python
count = 42
big = 1_000_000          # underscores make big numbers easier to read
print(type(count), big)  # <class 'int'> 1000000
print(2 ** 100)          # 1267650600228229401496703205376
```

Python integers have no size limit, so you won't get an overflow error.

### float: numbers with a decimal point

```python
price = 19.99
print(type(price))               # <class 'float'>
print(0.1 + 0.2)                 # 0.30000000000000004
print(round(0.1 + 0.2, 2))       # 0.3
```

Why isn't `0.1 + 0.2` exactly `0.3`? Computers store decimals in binary, and some decimal numbers can't be stored exactly. The difference is tiny, but it matters when you compare floats (Lesson 5). Use `round()` when you display results. For money, professionals use special tools, which you will meet later.

Two more float facts: `10 / 2` gives `5.0` (division always returns a float), and `1e3` means `1000.0`.

### str: text

Anything inside quotes is a string.

```python
greeting = "hello"
print(type(greeting))     # <class 'str'>
print("ab" * 3)           # ababab
```

### bool: True or False

```python
is_open = True
print(type(is_open))      # <class 'bool'>
print(True + True)        # 2
```

`True` and `False` start with a capital letter. `true` raises a `NameError`. Behind the scenes, `True` acts like `1` and `False` like `0`.

### None: no value

```python
result = None
print(type(result))       # <class 'NoneType'>
```

`None` means "nothing here yet". It is not `0` and not an empty string.

All of these are in [`examples/data_types.py`](examples/data_types.py).

## 3. Checking a type

```python
x = 3.14
print(type(x))                          # <class 'float'>
print(isinstance(x, float))             # True
print(isinstance(x, (int, float)))      # True, checks against several types
```

Use `type()` to look at a value while learning and debugging. Use `isinstance()` when a program needs to decide based on a type. One quirk: `isinstance(True, int)` is `True`, because `bool` is built on top of `int`.

## 4. Dynamic typing

In Lesson 1 you saw that Python works out the type itself. This is called **dynamic typing**. The important point is this:

> The **value** has a type. The **name** does not. A name is just a label.

```python
x = 42
print(type(x))     # <class 'int'>

x = "hello"
print(type(x))     # <class 'str'>

x = 3.14
print(type(x))     # <class 'float'>
```

The label `x` moved from one value to another, so its type "changed". See [`examples/dynamic_typing.py`](examples/dynamic_typing.py).

### Static vs dynamic languages

| | Statically typed (Java, C, Go) | Dynamically typed (Python) |
|---|---|---|
| Declare the type? | Yes, in the code | No |
| Can a name change type? | No | Yes |
| When are type mistakes found? | Before the program runs | While that line runs |

Dynamic typing has good and bad sides:

- Good: less code to write, quick to experiment with, flexible.
- Bad: a type mistake can hide until the line runs, and tools can help you less in big projects.

Python lets you add optional type hints to catch more mistakes early. You will meet them in Module 6.

### Python is also strongly typed

Python won't silently guess what you mean:

```python
print("5" + 5)
```

```
TypeError: can only concatenate str (not "int") to str
```

Some other languages, such as JavaScript, give `"55"` here without any error. Python stops you instead. The fix is to convert explicitly (Lesson 3).

Example file: [`examples/strong_typing.py`](examples/strong_typing.py) (it raises the error on purpose).

### Going deeper (optional)

People often describe languages along two separate lines: **when** types are checked (static or dynamic) and **how strictly** they are enforced (strong or weak). Python is dynamic and strong. These words have no strict definitions, so treat them as a rough guide.

## Real-world use

A web form sends everything as text, so a program must convert `"25"` into the number `25` before doing maths. Knowing the type of each value is how you avoid those bugs, in scripts and in Django projects alike.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| `"Age: " + 25` | `TypeError` | Convert with `str(25)`, or use `print("Age:", 25)` |
| Writing `true` or `none` in lower case | `NameError` | Use `True` and `None` |
| Expecting `0.1 + 0.2 == 0.3` | It is `False` | Round, or use `math.isclose()` (Lesson 5) |
| Treating `"42"` as a number | Text behaves like text | Convert with `int("42")` |

## Exercises

1. Write the type of each value, then check with `type()`: `42`, `3.14`, `"hello"`, `True`, `None`, `"42"`, `7.0`, `-5`, `""`, `1e3`.
2. Predict the output: `10 / 2`, `"3" + "4"`, `True + True`, `type(None)`.
3. `print("Age: " + 25)` fails. Fix it in two different ways.

Starter file: [`exercises/types_practice.py`](exercises/types_practice.py)  |  Solutions: [`solutions/types_practice.py`](solutions/types_practice.py) (try first!)

<details>
<summary>Show the answers to exercise 1</summary>

| Value | Type |
|---|---|
| `42` | `int` |
| `3.14` | `float` |
| `"hello"` | `str` |
| `True` | `bool` |
| `None` | `NoneType` |
| `"42"` | `str` |
| `7.0` | `float` |
| `-5` | `int` |
| `""` | `str` |
| `1e3` | `float` (it equals `1000.0`) |

</details>

## Quick check

1. What is the type of `10 / 2`?
2. What does `"3" + "4"` give?
3. What is the type of `None`?
4. In Python, does the name or the value have a type?
5. Why does `"5" + 5` fail instead of giving `10` or `"55"`?

<details>
<summary>Show the answers</summary>

1. `float`, because `/` always returns a float. The result is `5.0`.
2. `"34"`, because the two strings are joined.
3. `NoneType`.
4. The value has the type. The name is only a label.
5. Python is strongly typed, so it won't guess. It raises a `TypeError`, and you must convert one value yourself.

</details>

## Recap

- The five basic types are `int`, `float`, `str`, `bool`, and `None`.
- `type()` shows a value's type, and `isinstance()` checks it.
- Python is dynamically typed: values have types, names don't.
- Python is also strongly typed, so it won't mix types silently.

## Next lesson

Lesson 3: Input, Type Conversion, and f-Strings (coming soon)
