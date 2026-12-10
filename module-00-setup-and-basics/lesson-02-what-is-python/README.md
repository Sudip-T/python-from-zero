# Lesson 2: What Is Python?

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson you can explain what Python is, why so many people use it, and where it is used.

## Before you start

[Lesson 1: What Is Programming?](../lesson-01-what-is-programming/README.md)

## 1. What is Python?

Python is a high-level, general-purpose programming language designed for simplicity and readability. It is currently the most popular language largely because it became the default language for Artificial Intelligence (AI) and data science, and it is used in almost every field, from web development to automation and scientific research.

At its core, Python is an interpreted, interactive, object-oriented language . Its design philosophy emphasizes code readability, using indentation to group statements rather than brackets, which makes programs significantly shorter and easier to read than equivalent code in C++ or Java .

It comes with a comprehensive standard library that covers everything from file I/O and system calls to internet protocols (HTTP, FTP) and graphical interfaces . It is also extensible, meaning you can easily link it to high-performance C/C++ libraries for speed-critical tasks.

Compare how simple a Python program can look:

```python
print("Hello, World!")
```

In many other languages, the same task needs several lines of setup code.


## 1a. Three words that describe Python

You will often see Python called *high-level*, *interpreted*, and *general-purpose*. Here is what each one means in plain terms.

- **High-level:** Python is close to human language and far from the computer's machine language (the raw 1s and 0s). You describe *what* you want done, and Python handles the low-level details like memory and hardware. **Benefit:** code is easy to read and write, and the same code runs on different computers.
- **Interpreted:** another program, the interpreter, reads your code and runs it line by line, instead of translating the whole file into a machine-code executable first. **Benefit:** you can run and test code immediately — write a line, run it, see the result — which makes learning and debugging much faster.
- **General-purpose:** Python is not built for just one job. The same language can build websites, automate tasks, analyze data, train AI models, and more. **Benefit:** you learn one language and can work across many fields, with a huge library ecosystem ready for each one.


## 2. Why is Python popular?

- **Readable:** the code looks close to plain English, so beginners can follow it.
- **Versatile:** one language works for web, automation, data, and AI.
- **Large community:** millions of learners, tutorials, and answers to common problems.
- **Huge ecosystem:** hundreds of thousands of free libraries on PyPI, the Python Package Index.
- **"Batteries included":** the standard library already covers files, dates, maths, networking, and more.
- **Employer demand:** it is widely asked for in backend, data, automation, and AI jobs.

## 3. Where is Python used?

| Area | What you can do | Examples of tools |
|---|---|---|
| Web development | Build websites and APIs | Django, Flask, FastAPI |
| Automation and scripting | Rename files, send emails, scrape websites, run scheduled tasks | `os`, `requests`, `BeautifulSoup` |
| Data science | Clean data, find patterns, draw charts | Pandas, NumPy, Matplotlib |
| AI and machine learning | Train models, build AI-powered apps | scikit-learn, PyTorch |
| Testing and DevOps | Test software, manage servers | `pytest`, Ansible |

The website [bytecodeautomation.com](https://bytecodeautomation.com) is built with Django full-stack, which is a Python framework. This course ends by rebuilding it as a REST API.

## 4. Python 2 and Python 3

Python 3 is the current version, and the only one you should learn. Python 2 stopped receiving updates on 1 January 2020. If a tutorial uses `print "text"` without brackets, it is very old.

## 5. Honest limits

No language is best for everything. Python programs are generally slower than C or C++ for heavy computation, and it is less common for mobile apps. For most tasks in this course, that does not matter.

## Exercises

1. Write down three things you would like to build with Python.
2. Visit [pypi.org](https://pypi.org) and search for a library related to one of them. Note its name and what it does.
3. In your own words, write two reasons why Python suits beginners.

## Quick check

<details>
<summary>Show the answers</summary>

1. Your own ideas. A website, a file organiser, and a chatbot are common first picks.
2. For example: `requests` (web requests), `pandas` (data analysis), `django` (web framework).
3. For example: readable code and a large community.
4. Python 3 is the version to learn. Python 2 is no longer supported.

</details>

## Recap

- Python is a readable, general-purpose language first released in 1991.
- It is used in web development, automation, data science, and AI.
- You will learn Python 3 only.

## Next lesson

[Lesson 3: Compiled vs Interpreted Languages](../lesson-03-compiled-vs-interpreted/README.md)
