# Lesson 11: Modules, Packages, and Libraries

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 35 minutes

## Goal

By the end of this lesson you can explain what a module, a package, and a library are, tell them apart, and use each of them in a small program.

## Before you start

[Lesson 10: Indentation](../lesson-10-indentation/README.md)

## 1. The problem: don't write everything yourself

Suppose you need to calculate a square root, download a web page, or work with dates. Writing all of that from scratch would take weeks. Instead, programmers **reuse** code that other people have already written and tested.

Python organises reusable code in a few layers. The words **module**, **package**, and **library** are often mixed up, even by experienced developers, so this lesson makes the differences clear.

## 2. Module: one file of code

A **module** is a single `.py` file that contains Python code, such as variables, functions, and classes. You load it into your program with `import`.

Python comes with many ready-made modules. `math` is one of them:

```python
import math

print(math.sqrt(16))   # 4.0
print(math.pi)         # 3.141592653589793
```

After `import math`, you reach things inside the module with a dot: `math.sqrt`. If you only need one thing, you can import it by name:

```python
from math import sqrt

print(sqrt(25))        # 5.0
```

### Your own module

Any `.py` file you write is a module. The module name is the file name without `.py`.

Create `greetings.py`:

```python
message = "Hello from my own module!"
```

Create `use_greetings.py` in the same folder:

```python
import greetings

print(greetings.message)
```

**Output**

```
Hello from my own module!
```

You just built and used a module. (Functions come in Module 3. Later, modules will hold functions and classes too.)

## 3. Package: a folder of modules

A **package** is a folder that groups related modules (and other packages) under one name. A regular package contains a file named `__init__.py`.

A simple comparison:

- A module is like **one book**.
- A package is like a **bookshelf**: a folder of related books.

Here is a tiny package you can build yourself:

```
mytools/
├── __init__.py
├── text.py
└── facts.py
```

`text.py` contains `title = "Text tools"` and `facts.py` contains `answer = 42`. The `__init__.py` file can stay empty.

Use it from a file next to the `mytools` folder:

```python
import mytools.text
from mytools import facts

print(mytools.text.title)   # Text tools
print(facts.answer)         # 42
```

Notice the dots: `package.module.name`. The dot goes one level deeper each time.

**What does `__init__.py` do?** It tells Python that the folder is a package, and it runs once when the package is first imported. It can be empty. (Newer versions of Python can also treat a folder without it as a package, called a *namespace package*, but beginners should always add the file.)

### Packages you already have

Python's own `json` is a package: a folder containing several modules. `urllib.request` is the `request` module inside the `urllib` package. You can prove it:

```python
import json

print(json.__file__)
```

The printed path ends with `json/__init__.py` (or `json\__init__.py` on Windows). That is the package's `__init__.py` file, so `json` is a folder, not a single file.

Packages can contain other packages (called *sub-packages*). Big projects, including Django projects, use packages to stay organised.

## 4. Library: a collection of reusable code

**Library** is a general word, not a special Python feature. It means a collection of reusable code that solves a type of problem. A library can be one module or many packages. Python has no `library` keyword or object.

Examples:

- The **standard library**: everything that comes with Python (`math`, `random`, `json`, `datetime`, `os`, `pathlib`, and many more)
- **`requests`**: a library for making web requests
- **NumPy** and **Pandas**: libraries for numbers and data

In everyday conversation, people often say "package" and "library" for the same thing, for example "install the requests library" or "install the requests package". That is fine. It helps to know that, in precise terms, a package is the folder structure and a library is the collection.

## 5. Framework: code that calls your code

You will hear one more word later: **framework**. With a library, **you call it** when you need something (`math.sqrt(16)`). With a framework, **the framework calls your code** and decides the overall structure of your project. **Django** is a framework. It gives you a ready-made structure, and you fill in your own parts.

## 6. Where do they come from?

| Source | Do you install it? | Examples |
|---|---|---|
| Standard library | No. It comes with Python. | `math`, `random`, `json`, `datetime` |
| Third-party libraries | Yes, with pip (next lesson) | `requests`, `pandas`, `django` |
| Your own code | No. You write it. | `greetings.py`, `mytools/` |

Third-party libraries are written by other people and published on **PyPI**, the Python Package Index.

## 7. Two meanings of "package"

The word package is used in two ways, and this confuses many beginners:

1. **Import package:** a folder of modules that you `import` in your code (what you saw above).
2. **Distribution package:** the bundle you download and install from PyPI with pip.

Usually the two names are the same, as in `pip install requests` followed by `import requests`. Sometimes they are different:

| You install with pip | You import in code |
|---|---|
| `beautifulsoup4` | `bs4` |
| `Pillow` | `PIL` |
| `scikit-learn` | `sklearn` |
| `opencv-python` | `cv2` |
| `PyYAML` | `yaml` |

Always check a library's documentation for the exact import name.

## 8. Summary

| Term | What it is | Examples | Think of it as |
|---|---|---|---|
| **Module** | A single `.py` file | `math`, `greetings.py` | One book |
| **Package** | A folder of modules, usually with `__init__.py` | `json`, `urllib`, `mytools` | A bookshelf |
| **Library** | A collection of reusable code (informal term) | The standard library, `requests`, NumPy | A whole library building |
| **Framework** | A library that calls your code and sets the project structure | Django | A building frame where you fill in the rooms |

## 9. How does Python find them?

When you write `import something`, Python looks in a list of places: your current folder, the standard library, and a folder called `site-packages` where pip installs third-party packages. You will see the full list in Module 3. For now, remember that a file in your own folder takes priority, which leads to the first common mistake below.

## Real-world use

- A web project uses **Django** (a framework, made of packages) and calls libraries like `requests` to talk to other services.
- A data analysis script uses **Pandas** and `matplotlib`.
- A bigger program you write yourself is split into modules and packages so that each file has one job.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Naming your file after a module you want to use (for example `math.py`, `random.py`, or `requests.py`) | Python imports **your file** instead, giving errors like `module 'random' has no attribute 'randint'` | Rename your file and delete the `__pycache__` folder next to it |
| Using the pip name when importing (`import beautifulsoup4`) | `ModuleNotFoundError` | Use the import name: `import bs4` |
| `ModuleNotFoundError: No module named 'mytools'` | Python can't find your package | Run the script from the folder that contains `mytools`, and check the spelling |
| Forgetting `__init__.py` in your own package | It may still work, but it behaves differently and confuses tools | Add an empty `__init__.py` |

## Exercises

1. Using the `math` module, print the square root of 144, the value of pi, `math.floor(7.9)`, and `math.ceil(7.1)`.
2. Create a module `greetings.py` with the variables `name` and `message`. Import it in another file and print both.
3. Create a folder `mytools` with an `__init__.py` and two modules. Import both in a third file and print one value from each.
4. Print `json.__file__` and explain what the end of the path tells you.
5. Classify each as module, package, library, or framework: `math`, `json`, Django, Pandas, `hello.py`.

Example files for exercises 2 to 4 are in [`examples/`](examples/).

<details>
<summary>Show example solutions</summary>

**1.**

```python
import math

print(math.sqrt(144))   # 12.0
print(math.pi)          # 3.141592653589793
print(math.floor(7.9))  # 7
print(math.ceil(7.1))   # 8
```

**2.** `greetings.py`:

```python
name = "Asha"
message = "Welcome to Python"
```

`main.py`:

```python
import greetings

print(greetings.name)
print(greetings.message)
```

**3.** Files `mytools/__init__.py` (empty), `mytools/text.py` (`title = "Text tools"`), `mytools/facts.py` (`answer = 42`), and `main.py`:

```python
import mytools.text
from mytools import facts

print(mytools.text.title)
print(facts.answer)
```

**4.** The path ends with `json/__init__.py`, which shows that `json` is a package (a folder with an `__init__.py` file).

**5.** `math` is a module (part of the standard library). `json` is a package (also part of the standard library). Django is a framework (and is built from packages). Pandas is a library (installed as a package). `hello.py` is a module.

</details>

## Quick check

1. What is a module?
2. What is a package, and which file marks a regular package?
3. Is "library" a keyword or a special feature in Python?
4. What is the difference between a library and a framework?
5. You run `pip install Pillow`. What do you write to import it?

<details>
<summary>Show the answers</summary>

1. A single `.py` file with Python code that you can `import`.
2. A folder of modules (and sub-packages). A regular package has an `__init__.py` file.
3. No. It is a general word for a collection of reusable code.
4. You call a library when you need it. A framework calls your code and sets the structure of the project.
5. `import PIL`.

</details>

## Recap

- A **module** is one `.py` file. A **package** is a folder of modules. A **library** is a collection of reusable code.
- A **framework** such as Django calls your code and defines the structure.
- The name you install with pip is sometimes different from the name you import.
- Never name your own file after a module you want to use.

## Next lesson

[Lesson 12: Installing Packages with pip](../lesson-12-pip-and-packages/README.md)