# Lesson 1: Variables and Naming Rules

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 25 minutes

## Goal

By the end of this lesson you can create, reuse, and reassign variables, follow Python's naming rules, and swap two values.

## Before you start

[Module 0, Lesson 12: Installing Packages with pip](../../module-00-setup-and-basics/lesson-12-pip-and-packages/README.md)

## 1. What is a variable?

Programs need to remember things: a user's name, a price, a score. A **variable** is a name that points to a value stored in memory. Think of it as a label on a box, or a sticky note on a value.

```python
name = "Sudip"
age = 33
```

The `=` sign means **assign**, not "equals" as in maths. Read `age = 33` as "age gets the value 33".

You don't have to tell Python what kind of value a variable holds. It works that out itself from the value you assign. This is called **dynamic typing**.

A variable is only a label. It isn't locked to one kind of value, so you can point the same name at a different value later:

```python
x = 42
print(x)       # 42
x = "hello"
print(x)       # hello
```

Some languages, such as Java and C, make you declare the kind of value first and don't allow this. Python does. You will learn the kinds of values (data types) in the next lesson, and look at dynamic typing more closely there.

## 2. Create, use, and change variables

```python
name = "Sudip"
age = 33
height = 1.62
is_student = True

print(name, age, height, is_student)
print(name, "is", age, "years old")
```

**Output**

```
Sudip 33 1.62 True
Sudip is 33 years old
```

You can **reassign** a variable at any time, and use it in calculations:

```python
age = 26
print(age)             # 26

next_year = age + 1
print(next_year)       # 27

age = age + 1          # update a variable using itself
print(age)             # 27
```

What happens at `age = age + 1`? Python first works out the right side (`26 + 1`), then stores the result back in `age`.

All of these examples are in [`examples/variables.py`](examples/variables.py). The label example is in [`examples/dynamic_typing.py`](examples/dynamic_typing.py).

## 3. Naming rules

These rules are enforced. Break one and Python raises an error.

- Names can contain letters, digits, and underscores.
- A name cannot start with a digit (`2nd_place` is invalid).
- No spaces or special characters such as `-` or `@`.
- Names are case sensitive: `age`, `Age`, and `AGE` are three different variables.
- You cannot use Python **keywords** such as `if`, `for`, `class`, or `True`.

| Name | Valid? | Why |
|---|---|---|
| `user_name` | Yes | Good style |
| `userName` | Yes | Works, but not Python style |
| `2nd_place` | No | Starts with a digit |
| `my-score` | No | A hyphen isn't allowed |
| `class` | No | Reserved keyword |
| `total price` | No | Contains a space |

To see every keyword, run [`examples/keywords.py`](examples/keywords.py):

```python
import keyword

print(keyword.kwlist)
```

## 4. Naming style

These are not enforced, but every Python developer expects them:

- Use `snake_case`: `first_name`, `total_price`.
- Use meaningful names: `student_count`, not `x` or `sc`.
- Avoid names that hide built-in functions, such as `list`, `str`, or `input`.

## 5. Multiple assignment and swapping

```python
# Several variables on one line
x, y, z = 1, 2, 3
print(x, y, z)           # 1 2 3

# The same value for several variables
a = b = c = 0
print(a, b, c)           # 0 0 0

# Swap two values
first = "left"
second = "right"
first, second = second, first
print(first, second)     # right left
```

Many languages need a third, temporary variable to swap two values. Python can do it in one line. See [`examples/swap.py`](examples/swap.py).

## 6. Constants (by convention)

```python
PI = 3.14159
MAX_ATTEMPTS = 3
```

Python doesn't stop you from changing these. Capital letters are a signal to other developers: "don't change this".

## Real-world use

Every program uses variables. A shopping app keeps `cart_total`, a game keeps `score`, and a web application keeps the name of the logged-in user. In the Django project later in this course, the values you work with are stored and passed around in variables just like these.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Using a variable before it exists | `NameError: name 'score' is not defined` | Assign a value first |
| Wrong capital letters (`Age` instead of `age`) | `NameError` | Names are case sensitive, so match them exactly |
| Invalid names (`2nd_place`, `my-score`) | `SyntaxError` | Follow the naming rules above |
| Confusing `=` with `==` | Wrong results or an error | `=` assigns a value. `==` compares values (Lesson 5) |

## Exercises

1. Create variables for your name, age, and city, then print one sentence that uses all three.
2. Create `a = 10` and `b = 20`, then swap their values without using a third variable.
3. Fix the invalid variable names in `exercises/fix_names.py`.

Starter files: [`exercises/`](exercises/)  |  Solutions: [`solutions/`](solutions/) (try first!)

## Quick check

1. Which of these is not a valid variable name: `my_var`, `1var`, `_count`?
2. What does `x = x + 5` do?
3. How do you swap `a` and `b` in one line?
4. Which naming style do Python developers use for variables?
5. Is this allowed in Python: `x = 42` followed by `x = "hello"`?

<details>
<summary>Show the answers</summary>

1. `1var`, because a name can't start with a digit.
2. It works out `x + 5`, then stores the result back in `x`, so `x` increases by 5.
3. `a, b = b, a`
4. `snake_case`, for example `total_price`.
5. Yes. A variable is just a label, so it can point to a different value (even a different kind) later. This is dynamic typing.

</details>

## Recap

- A variable is a name that points to a value, created with `=`.
- You can reassign a variable, and use it in calculations.
- Python works out types itself (dynamic typing), so a name can point to different values over time.
- Follow the naming rules, and use meaningful `snake_case` names.
- Python can swap two values in one line: `a, b = b, a`.

## Next lesson

Lesson 2: Python Data Types (coming soon)
