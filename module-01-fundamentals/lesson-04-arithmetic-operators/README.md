# Lesson 4: Arithmetic and Assignment Operators

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 30 minutes

## Goal

By the end of this lesson you can do calculations in Python, predict the order of operations, and use the shortcut assignment operators.

## Before you start

[Lesson 3: Input, Type Conversion, and f-Strings](../lesson-03-input-and-fstrings/README.md)

## 1. The seven arithmetic operators

```python
a = 17
b = 5

print(a + b)    # 22       addition
print(a - b)    # 12       subtraction
print(a * b)    # 85       multiplication
print(a / b)    # 3.4      division (always returns a float)
print(a // b)   # 3        floor division (the whole-number part)
print(a % b)    # 2        modulus (the remainder)
print(a ** b)   # 1419857  exponent (17 to the power 5)
```

Things to remember:

- `/` **always** returns a float, even when the result is whole: `10 / 2` gives `5.0`.
- `//` drops the decimal part. It rounds *down*, which matters for negative numbers:

```python
print(7 // 2)    # 3
print(-7 // 2)   # -4, not -3, because it rounds down
print(-7 % 3)    # 2
```

- `**` is the power operator. `2 ** 10` is `1024`, and a square root is `x ** 0.5`.
- Strings also use `+` and `*` (from Lesson 2): `"ab" * 3` gives `"ababab"`.

See [`examples/operators.py`](examples/operators.py).

## 2. Where `//` and `%` are useful

```python
# Even or odd
print(10 % 2)   # 0 means even
print(7 % 2)    # 1 means odd

# Convert seconds to hours, minutes, seconds
seconds = 3725
hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60
print(f"{hours}h {minutes}m {secs}s")   # 1h 2m 5s

# Last digit of a number
number = 2584
print(number % 10)   # 4
```

See [`examples/uses_of_modulus.py`](examples/uses_of_modulus.py).

## 3. Order of operations

```python
print(2 + 3 * 4)       # 14, multiplication first
print((2 + 3) * 4)     # 20, brackets first
print(2 ** 3 ** 2)     # 512, power goes right to left: 3 ** 2 = 9, then 2 ** 9
print(-2 ** 2)         # -4, power happens before the minus sign
print(10 - 4 - 3)      # 3, left to right
```

From highest to lowest: brackets, `**`, then `* / // %`, then `+ -`. Operators on the same level work left to right (power is the exception). When in doubt, add brackets. They cost nothing and make code easier to read.

## 4. Assignment operators

`x += 1` is shorthand for `x = x + 1`. You will use it constantly in loops. Note that x must already exist — `x += 1` reads the current value of x before adding to it, so if x has never been assigned you get a NameError.

```python
score = 10
score += 5      # 15
score -= 3      # 12
score *= 2      # 24
score /= 4      # 6.0 (a float, because of /)
print(score)

n = 17
n //= 5         # 3
n **= 2         # 9
n %= 4          # 1
print(n)
```

Python has no `++` or `--` operators. Use `x += 1`.

## 5. Useful built-ins

```python
print(round(3.14159, 2))   # 3.14
print(abs(-5))             # 5
```

One surprise: `round(2.5)` gives `2`, and `round(3.5)` gives `4`. Python rounds halves to the nearest even number. This is deliberate and avoids bias in large calculations, but it surprises many people.

See [`examples/precedence_and_assignment.py`](examples/precedence_and_assignment.py).

## Real-world use

Totals, discounts, tax, splitting a bill, converting units, and working out times and dates all use these operators. `%` also appears in games (taking turns) and in checking whether a number is divisible by another.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Using `^` for power | It is a different operation (bitwise XOR) | Use `**` |
| Expecting `/` to give a whole number | You get a float (`5.0`) | Use `//` if you want the whole-number part |
| Dividing by zero | `ZeroDivisionError: division by zero` | Check the divisor first (Lesson 8). Handling errors safely comes in Module 4. |
| Forgetting brackets | A different answer than you meant | Add brackets to show the order |
| Using `+=` on an undefined variable |	`NameError: name 'x' is not defined` | Assign `x` first (`x = 0`) before using `x += 1`|

## Exercises

1. Convert 5000 seconds into hours, minutes, and seconds.
2. Write a bill splitter. Ask for the total bill, the number of people, and the tip percentage, then print each person's share to two decimals.
3. Predict the output of `2 + 3 * 4 ** 2`, `(2 + 3) * 4 ** 2`, and `17 % 5 + 17 // 5`.
4. Ask for a number and show whether it is even or odd using `%`.

Starter file: [`exercises/operators_practice.py`](exercises/operators_practice.py)  |  Solutions: [`solutions/operators_practice.py`](solutions/operators_practice.py) (try first!)

## Quick check

1. What does `17 // 5` give?
2. What does `17 % 5` give?
3. What type does `10 / 2` return?
4. How do you write 4 to the power 3?
5. What does `x += 1` do?

<details>
<summary>Show the answers</summary>

1. `3`
2. `2`
3. `float` (the value is `5.0`).
4. `4 ** 3`
5. It adds 1 to `x`. It is shorthand for `x = x + 1`.

</details>

## Recap

- The operators are `+ - * / // % **`, and `/` always returns a float.
- `//` gives the whole-number part and `%` gives the remainder.
- Brackets control the order. `**` comes before `* / // %`, which come before `+ -`.
- `+=`, `-=`, `*=` and the others are shortcuts for updating a variable.

## Next lesson

Lesson 5: Comparison, Logical, and Membership Operators (coming soon)
