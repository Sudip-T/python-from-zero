# Lesson 5: Comparison, Logical, and Membership Operators

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 30 minutes

## Goal

By the end of this lesson you can write conditions that give `True` or `False`, combine them, and check whether something is inside a text. This prepares you for `if` statements in Lesson 8.

## Before you start

[Lesson 4: Arithmetic and Assignment Operators](../lesson-04-arithmetic-operators/README.md)

## 1. Comparison operators

Comparison operators compare two values and always give `True` or `False`. Python has six: `==`, `!=`, `>`, `<`, `>=`, `<=`.

```python
age = 20
print(age == 20)    # True   equal to
print(age != 18)    # True   not equal to
print(age > 18)     # True
print(age < 18)     # False
print(age >= 20)    # True
print(age <= 19)    # False
```

Every comparison produces a `bool`. Some details:

```python
print(5 == 5.0)               # True
print(5 == "5")               # False, different types
print("apple" == "apple")     # True
print("a" == "A")             # False, strings are case sensitive
print("apple" < "banana")     # True, alphabetical order
```

### `=` vs `==`

Simply said, `=` is the `assignment operator` (it stores a value), whereas `==` is the `comparison operator` (it asks a question/compares values).

```python
x = 5            # assign
print(x == 5)    # compare, prints True
```

### Chained comparisons

Python lets you write comparisons the way you write them in maths:

```python
x = 7
print(1 < x < 10)          # True, 1 is less than x AND x is less than 10
print(1 < x and x < 10)    # the same thing, longer
```

## 2. Logical operators

Python has three logical operators: `and`, `or`, and `not`. They combine or flip `True`/`False` values.

```python
age = 25
has_id = True

print(age >= 18 and has_id)     # True   both must be True
print(age < 18 or has_id)       # True   at least one is True
print(not has_id)               # False  flips the value
```

Truth table:

| A | B | `A and B` | `A or B` |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

Everyday example: "You can enter if you have a ticket **and** you are over 12." versus "You get a discount if you are a student **or** a senior."

When mixed, `not` is worked out first, then `and`, then `or`. Use brackets to make your meaning clear.

## 3. Truthy and falsy values

Every value is either truthy or falsy in a condition. These count as `False`: `0`, `0.0`, `""`, `None`, `False`, and empty collections like `[]`. Everything else is `True`.

```python
print(bool(0))          # False
print(bool(""))         # False
print(bool(None))       # False
print(bool(42))         # True
print(bool("0"))        # True   (a non-empty string)
print(bool("False"))    # True   (still a non-empty string)
```

The last two surprise many beginners. Any text that isn't empty is truthy, whatever it says.

## 4. Membership operators: `in` and `not in`

Membership operators check whether a value is inside something else, such as a piece of text. They return `True` or `False`.

```python
print("py" in "python")        # True
print("x" in "python")         # False
print("x" not in "python")     # True
print("Py" in "python")        # False, case sensitive
```

`in` also works with lists and other collections, which you will meet in Module 2.

All examples are in [`examples/comparison.py`](examples/comparison.py), [`examples/logic.py`](examples/logic.py), and [`examples/truthy_and_membership.py`](examples/truthy_and_membership.py).

## Real-world use

Every check in a program is built from these operators: is the password correct, is the user old enough, is the item in stock, does the email contain `@`?

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Using `=` when you mean `==` | Assigns a value instead of comparing (an error inside an `if`) | Use `==` to compare |
| Comparing a number with text (`5 < "7"`) | `TypeError: '<' not supported between instances of 'int' and 'str'` | Convert first, with `int()` |
| `0.1 + 0.2 == 0.3` | `False`, because of float precision (Lesson 2) | Use `math.isclose(0.1 + 0.2, 0.3)` |
| Expecting `bool("False")` to be `False` | It is `True` | Compare the text instead: `answer == "False"` |

A note on `is`: you may see `is` and `is not` in other people's code. Don't use `is` to compare ordinary values. It has a different meaning, which you will learn in Module 2.

## Exercises

1. Ask for a number and print whether it is between 1 and 100 (inclusive).
2. Ask for a year and print whether it is a leap year. Test 2024, 1900, 2000, and 2023.
3. Predict the output: `not (5 > 3)`, `5 > 3 and 2 > 4`, `5 > 3 or 2 > 4`, `bool("0")`, `bool([])`.
4. Ask for a letter and print whether it is a vowel, using `in`.

Starter file: [`exercises/logic_practice.py`](exercises/logic_practice.py)  |  Solutions: [`solutions/logic_practice.py`](solutions/logic_practice.py) (try first!)

## Quick check

1. What is the difference between `=` and `==`?
2. What does `True and False` give?
3. What does `not False` give?
4. Is `bool("")` true or false?
5. What does `"x" not in "python"` give?

<details>
<summary>Show the answers</summary>

1. `=` assigns a value. `==` compares two values.
2. `False`
3. `True`
4. `False`, because an empty string is falsy.
5. `True`

</details>

## Recap

- Comparison operators (`== != > < >= <=`) give `True` or `False`.
- `and`, `or`, and `not` combine conditions.
- Empty values and zero are falsy, but a non-empty string such as `"False"` is truthy.
- `in` and `not in` check whether something is inside a text.

## Next lesson

Lesson 6: Strings Part 1, Indexing and Slicing (coming soon)
