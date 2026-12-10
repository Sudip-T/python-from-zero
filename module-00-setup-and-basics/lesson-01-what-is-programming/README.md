# Lesson 1: What Is Programming? Programs and Algorithms

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson you can explain what a program and an algorithm are, and write simple step-by-step instructions for a task.

## Before you start

Nothing. This is the first lesson.

## 1. What is programming?

A computer does exactly what it is told, nothing more and nothing less. **Programming** means writing instructions that tell a computer what to do. A set of such instructions is called a **program**.

We write programs in a **programming language** such as Python, JavaScript, or Java. Each language has its own rules, called *syntax*, but the ideas behind them are very similar.

## 2. What is a program?

A program takes some **input**, does some **processing**, and produces some **output**.

| Program | Input | Processing | Output |
|---|---|---|---|
| Calculator | Two numbers and an operator | Does the calculation | The result |
| ATM | Card, PIN, amount | Checks the PIN and balance | Cash or an error message |
| Search engine | A search phrase | Looks for matching pages | A list of results |

Every app on your phone and every website you use is made of programs.

## 3. What is an algorithm?

An **algorithm** is a step-by-step method for solving a problem. A cooking recipe is a good comparison: it lists steps in a clear order to get a result.

A good algorithm is:

- **Clear:** every step is easy to understand
- **Finite:** it ends after a limited number of steps
- **Correct:** it gives the right answer for valid input

**Example: find the largest of three numbers**

1. Read the numbers `a`, `b`, and `c`.
2. Assume `a` is the largest.
3. If `b` is bigger than the largest so far, make `b` the largest.
4. If `c` is bigger than the largest so far, make `c` the largest.
5. Show the largest number.

An algorithm is the *idea*. A program is that idea written in a programming language. Here is the same algorithm in Python. You don't need to understand it yet. Just notice how closely it follows the steps above:

```python
a, b, c = 4, 9, 7
largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c
print(largest)   # 9
```

## 4. Thinking like a programmer

Most programming problems are solved in five steps:

1. **Understand** the problem (what goes in, what should come out?)
2. **Plan** the steps (write an algorithm in plain words or a simple flowchart)
3. **Write** the code
4. **Test** it with different inputs
5. **Fix** problems and improve it

Planning steps in plain words before coding is called writing *pseudocode*. It is a habit worth building from day one.

## Real-world use

Route finding in a maps app, sorting products by price on a shopping site, and checking your account balance at a bank are all algorithms turned into programs.

## Exercises

1. Write an algorithm (numbered steps) for making a cup of tea.
2. Write an algorithm to check whether a number is even.
3. A calculator adds two numbers. Name its input, processing, and output.

## Quick check

<details>
<summary>Show the answers</summary>

1. Example: boil water; put a tea bag in a cup; pour in the water; wait 3 minutes; remove the tea bag; add sugar or milk if you like; serve.
2. Example: read the number; divide it by 2; if the remainder is 0, it is even; otherwise, it is odd.
3. Input: two numbers. Processing: add them. Output: the sum.
4. A program is a set of instructions written in a programming language. An algorithm is the step-by-step method (the idea) behind it.

</details>

## Recap

- Programming means giving a computer clear instructions.
- Programs follow the pattern input, processing, output.
- An algorithm is the plan, and a program is the plan written in code.

## Next lesson

[Lesson 2: What Is Python?](../lesson-02-what-is-python/README.md)
