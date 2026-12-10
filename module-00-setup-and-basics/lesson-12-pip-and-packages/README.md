# Lesson 12: Installing Packages with pip

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 30 minutes

## Goal

By the end of this lesson you can install, list, upgrade, and remove a third-party package with pip, use it in a script, and install packages safely.

## Before you start

[Lesson 11: Modules, Packages, and Libraries](../lesson-11-modules-packages-libraries/README.md)

## 1. What are pip and PyPI?

In Lesson 11 you learned that third-party libraries are written by other people. They are published on **PyPI**, the Python Package Index at pypi.org, which is a public catalogue of Python packages.

**pip** is the tool that downloads a package from PyPI and installs it on your computer, into a folder called `site-packages`. After that, you can `import` it in your own code.

```
PyPI (online catalogue)  --pip install-->  site-packages (on your computer)  --import-->  your script
```

## 2. Check that pip works

```
python -m pip --version
```

Use `python3 -m pip --version` on macOS and Linux. The output shows the pip version and which Python it belongs to.

Writing `python -m pip` instead of just `pip` makes sure you use the pip that belongs to the Python you intended. This avoids a common problem where a package is installed for one Python but your script runs with another.

## 3. Everyday commands

```
python -m pip install requests              # install a package
python -m pip list                          # show installed packages
python -m pip show requests                 # details about one package
python -m pip install --upgrade requests    # upgrade it
python -m pip uninstall requests            # remove it
```

To install an exact version, add `==` and the version number, for example `python -m pip install requests==2.31.0`.

## 4. Use the package

After installing `requests`, run [`examples/check_requests.py`](examples/check_requests.py):

```python
import requests

print(requests.__version__)
```

If it prints a version number, the package works. Then see where it was installed with [`examples/where_is_requests.py`](examples/where_is_requests.py):

```python
import requests

print(requests.__file__)
```

The printed path contains `site-packages`, and ends with `requests/__init__.py`. That matches what you learned in Lesson 11: `requests` is a package, which is a folder with an `__init__.py` file.

## 5. Dependencies

Many packages need other packages to work. These are called **dependencies**. pip installs them automatically. Run:

```
python -m pip show requests
```

Look at the `Requires:` line. It lists the packages that `requests` needs, and pip installed them for you. You will see them in `pip list` too.

## 6. Install safely

Anyone can publish a package on PyPI, so be careful:

- Check the **spelling** of the name. Attackers publish look-alike names (for example `reqeusts`) hoping people mistype.
- Open the package's page on pypi.org and check that it is the one named in a trusted tutorial or documentation.
- Look at the project's links, release history, and how widely used it is.
- Never run `pip install` commands you don't understand from random websites.

## 7. A note about virtual environments

Installing everything into one place can cause conflicts when different projects need different versions of a package. The solution is a **virtual environment**, a separate space for each project. You will learn it properly in Module 3. For now, practise with one package.

If you see an error that mentions **externally-managed-environment** (common on newer Ubuntu and Debian systems), your system protects its own Python. Create a virtual environment and install inside it:

```
python3 -m venv .venv
source .venv/bin/activate            # macOS and Linux
.venv\Scripts\activate               # Windows
python -m pip install requests
```

## 8. A first look at requirements files

`python -m pip freeze` lists every installed package with its exact version. Projects save that list in a file called `requirements.txt` so other people can install the same packages:

```
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

You will use this in Module 3 together with virtual environments.

## Common mistakes

| Problem | Cause | Fix |
|---|---|---|
| `pip is not recognized` | pip isn't on your PATH | Use `python -m pip` instead |
| `ModuleNotFoundError: No module named 'requests'` | The package isn't installed, or it was installed for a different Python | Install with `python -m pip install requests` using the same Python that runs your script |
| `ModuleNotFoundError` after `pip install beautifulsoup4` and `import beautifulsoup4` | The install name and import name differ | Use `import bs4` (see Lesson 11) |
| Install fails with a network error | No internet, or a firewall or proxy | Check your connection and try again |
| `externally-managed-environment` | System Python is protected | Use a virtual environment (see section 7) |

## Exercises

1. Check your pip version.
2. Install `requests`, then run the example script to show its version.
3. Run `python -m pip show requests` and write down what the `Requires:` line says.
4. Run `where_is_requests.py` and find `site-packages` in the path.
5. List your installed packages and find `requests`.
6. Uninstall `requests`.

## Solutions

```
python -m pip --version
python -m pip install requests
python check_requests.py
python -m pip show requests
python where_is_requests.py
python -m pip list
python -m pip uninstall requests
```

For exercise 3, the `Requires:` line lists the packages that `requests` depends on (they may differ slightly by version).

## Quick check

1. What does PyPI stand for, and what is it?
2. Which command installs a package?
3. What is a dependency?
4. Why is it better to write `python -m pip` than just `pip`?
5. What is a virtual environment?

<details>
<summary>Show the answers</summary>

1. The Python Package Index, the place where Python packages are published.
2. `python -m pip install packagename`.
3. Another package that a package needs in order to work. pip installs dependencies automatically.
4. It makes sure you use the pip that belongs to the Python you intend to use.
5. A separate space for each project's packages, so versions don't conflict.

</details>

## Recap

- pip downloads packages from PyPI and installs them into `site-packages`.
- Use `python -m pip` to be sure you use the right Python.
- Packages can depend on other packages, and pip installs those too.
- Check package names carefully before installing.
- Virtual environments (Module 3) keep each project's packages separate.

## Next module

[Module 1: Python Fundamentals](../../module-01-fundamentals/README.md)
