# Lesson 6: Strings Part 1, Indexing and Slicing

**Module:** 1, Python Fundamentals  |  **Level:** Beginner  |  **Time:** about 35 minutes

## Goal

By the end of this lesson you can pick out any character or part of a string using indexes and slices, and explain what each part of a slice does.

## Before you start

[Lesson 5: Comparison, Logical, and Membership Operators](../lesson-05-comparison-and-logic/README.md)

## 1. Indexing

Every character in a string has a position, called an **index**. Counting starts at **0**, not 1. Negative indexes count from the end.

| Character | P | y | t | h | o | n |
|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 |
| Negative index | -6 | -5 | -4 | -3 | -2 | -1 |

**Why start at 0?** Think of the index as *how many steps you move from the start*. The first character is 0 steps away, the second is 1 step away, and so on.

```python
s = "Python"
print(s[0])      # P
print(s[3])      # h
print(s[-1])     # n  (last character)
print(s[-2])     # o
print(len(s))    # 6
```

The last index is always `len(s) - 1`, and `s[-1]` is the quick way to get it.

If you use an index that doesn't exist, Python raises an error:

```python
print(s[10])     # IndexError: string index out of range
```

## 2. Slicing

A **slice** takes a piece of a string: `s[start:stop:step]`. The start is **included** and the stop is **excluded**.

```python
s = "Python"
print(s[1:4])     # yth   (indexes 1, 2, 3)
print(s[:2])      # Py    (the start defaults to 0)
print(s[2:])      # thon  (the stop defaults to the end)
print(s[:])       # Python (a full copy)
print(s[-3:])     # hon   (the last three characters)
print(s[::2])     # Pto   (every second character)
print(s[1::2])    # yhn
```

With a step of 1 and numbers inside the string, you get `stop - start` characters. For example, `s[1:4]` gives 3 characters.

### A picture that makes slicing easy

Imagine the numbers sitting **between** the characters, as cut marks, instead of on top of them:

```text
 +---+---+---+---+---+---+
 | P | y | t | h | o | n |
 +---+---+---+---+---+---+
 0   1   2   3   4   5   6
```

A slice `s[1:4]` means "cut at 1 and cut at 4, and keep what is between". That is why the stop is excluded: the cut at 4 happens *before* the character at index 4. This picture also explains why `s[:3] + s[3:]` gives back the whole string with nothing missing and nothing repeated.

### What you can leave out

| Part | If you leave it out |
|---|---|
| `start` | Starts at the beginning |
| `stop` | Goes to the end |
| `step` | Moves 1 at a time |

(With a negative step, the defaults flip. See "Going deeper" below.)

### Slices are forgiving

Unlike indexes, slices never raise an error when the numbers go out of range. Python simply stops at the edge of the string:

```python
print(s[2:100])   # thon  (stops at the end)
print(s[10:20])   # (an empty string)
```

### Slicing never changes the original

A slice creates a **new** string. The original stays exactly as it was:

```python
s = "Python"
part = s[1:4]
print(part)       # yth
print(s)          # Python  (unchanged)
```

### Reversing a string

A negative step walks backwards:

```python
print(s[::-1])    # nohtyP
```

## 3. Strings can't be changed in place

Strings are **immutable**: you cannot change a character inside one.

```python
s = "Python"
s[0] = "J"        # TypeError: 'str' object does not support item assignment
```

To get a changed version, build a new string and store it:

```python
s = "J" + s[1:]
print(s)          # Jython
```

## 4. Joining and repeating

```python
first = "Asha"
last = "Kumar"
print(first + " " + last)   # Asha Kumar
print("-" * 20)             # a divider line
print("ha" * 3)             # hahaha
```

All examples are in [`examples/indexing.py`](examples/indexing.py) and [`examples/slicing.py`](examples/slicing.py).

## Real-world use

Slicing pulls apart pieces of text everywhere: the area code of a phone number, the year of a date string, the first letters of a name, or the extension of a file name.

## Going deeper

This section is optional for beginners. Come back to it when you feel comfortable with the basics.

**Negative steps flip the defaults.** With a negative step, Python walks from right to left, so the default start is the *end* of the string and the default stop is *before the beginning*:

```python
s = "Python"
print(s[::-1])      # nohtyP   (whole string, backwards)
print(s[5:1:-1])    # noht     (indexes 5, 4, 3, 2)
```

When the step is negative, `start` must be *larger* than `stop`, otherwise you get an empty string.

**A step of 0 is not allowed:**

```python
print(s[::0])       # ValueError: slice step cannot be zero
```

**The same syntax works on other sequences.** Lists and tuples (coming in a later module) use exactly the same indexing and slicing rules. One difference is that lists *can* be changed in place, while strings cannot.

**Every slice makes a copy.** Slicing a very large string many times creates many new strings, which uses time and memory. This rarely matters for small programs, but it is worth knowing for big text files.

**Indexes count code points, not "what you see".** Python counts Unicode code points. Most characters are one code point, but some are built from several. For example, a letter with a separate accent mark looks like one character but has length 2:

```python
print(len("e\u0301"))   # 2  (it displays as one accented e)
```

Many emoji behave the same way. When working with text from many languages, remember that "one character on screen" and "one index in Python" are not always the same thing.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Expecting the first character to be `s[1]` | You get the second one | Counting starts at 0 |
| Forgetting that the stop is excluded | One character too few | `s[1:4]` stops before index 4 |
| Using an index past the end | `IndexError` | Check with `len()`, or use a slice |
| Expecting a slice to change the original | The original is unchanged | Store the result in a variable |
| Trying `s[0] = "J"` | `TypeError` | Build a new string instead |
| Taking the first character of an empty string | `IndexError` | Check that the string isn't empty first |

## Exercises

1. Ask for a word and print its first and last character. Then run it again and press Enter without typing anything. What happens, and why?
2. Print the word reversed.
3. Check whether a word is a palindrome (reads the same both ways). Test with `madam` and `python`.
4. For the date `"15-01-2025"`, use slicing to get the day, month, and year.
5. **Challenge:** print the last three characters of a word, in reverse order. For `"Python"` the result is `noh`.
6. **Challenge:** predict the output of `"Python"[5:1:-1]` before you run it, then check yourself.

Starter file: [`exercises/slicing_practice.py`](exercises/slicing_practice.py)  |  Solutions: [`solutions/slicing_practice.py`](solutions/slicing_practice.py) (try first!)

## Quick check

1. What is `"Python"[-1]`?
2. What does `"Python"[1:4]` return?
3. How do you reverse a string?
4. Can you change a character with `s[0] = "J"`?
5. What does `"Python"[2:100]` give?
6. After `part = s[1:4]`, has the original string `s` changed?
7. **Bonus:** what does `"Python"[5:1:-1]` return?

<details>
<summary>Show the answers</summary>

1. `"n"`
2. `"yth"`
3. `s[::-1]`
4. No. Strings are immutable, so you build a new string instead.
5. `"thon"`. A slice doesn't raise an error when the stop is past the end.
6. No. A slice creates a new string and leaves the original unchanged.
7. `"noht"`. It starts at index 5 and walks backwards, stopping before index 1.

</details>

## Recap

- Indexes start at 0, and negative indexes count from the end.
- `s[start:stop:step]` takes a slice. The stop is excluded.
- Picture the numbers as cut marks between characters.
- Slices never raise out-of-range errors, and they never change the original string.
- `s[::-1]` reverses a string.
- Strings can't be changed in place, so build a new string.

## Next lesson

Lesson 7: Strings Part 2, Methods (coming soon)