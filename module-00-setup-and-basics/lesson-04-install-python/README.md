# Lesson 4: Install Python 3 and Check the Version

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson Python 3 is installed on your computer and you can confirm it works.

## Before you start

[Lesson 3: Compiled vs Interpreted Languages](../lesson-03-compiled-vs-interpreted/README.md)

## 1. Download from the official site

Always download Python from **[python.org/downloads](https://www.python.org/downloads/)**, not from random websites. Any recent Python 3 version is fine for this course.

## 2. Windows

Windows uses the **Python install manager**.

1. Go to python.org/downloads and click **Download Python install manager**.
2. Open the downloaded file, click **Install** and wait until it finishes.
3. A helper window may open. If it asks **Install CPython now? [Y/n]**, type `Y` and press Enter. It downloads and installs Python for you.
4. Open a new Command Prompt or PowerShell window and run:

```
python --version
```

You should see something like `Python 3.x.x`.

If no version appears, install Python yourself, then check again:

```
py install 3.15
python --version
```

The helper may also ask about long paths or adding a folder to PATH. You don't need the PATH folder for the commands in this lesson.

> **Using the classic `.exe` installer?** It is deprecated and will not be made for Python 3.16 or later. If you use it, tick **Add python.exe to PATH** on the first screen.

## 3. macOS

1. Download the macOS installer from python.org and run it. (If you already use Homebrew, `brew install python` also works.)
2. Open Terminal and run:

```
python3 --version
```

On macOS and Linux the command is usually `python3`, not `python`. Nothing is broken.

## 4. Linux (Ubuntu or Debian)

```
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

The exact version depends on your Linux release.

## 5. Check that pip works too

`pip` is Python's package installer. You will use it later.

Windows:

```
python -m pip --version
```

macOS and Linux:

```
python3 -m pip --version
```

## 6. Check from inside Python

Run the example file [`examples/check_python.py`](examples/check_python.py), or open the Python shell and type:

```python
import sys
print(sys.version)
```

## Common mistakes

| Problem | Likely cause | Fix |
|---|---|---|
| `'python' is not recognized` (Windows) | The terminal was opened before installing, or Python is not installed yet | Open a new terminal and try `py`. If needed, run `py install 3.15`. |
| Typing `python` opens the Microsoft Store (Windows) | The app execution aliases do not point to the install manager | Search Settings for "App execution aliases" and make sure the Python install manager aliases are on. |
| `py` behaves like the old launcher (Windows) | The old "Python launcher" is still installed | Uninstall "Python launcher" from Installed apps. |
| `command not found: python` (Mac, Linux) | The command is named differently | Use `python3` instead of `python`. |
| Version shows `Python 2.x` | An old Python is being found first | Use `python3` (Mac, Linux) or `py` (Windows). |

## Exercises

1. Check the Python version in your terminal.
2. Check the pip version.

## Quick check

<details>
<summary>Show the answers</summary>

1. `python --version` (or `python3 --version` on Mac and Linux).
2. `python -m pip --version` (or `python3 -m pip --version` on Mac and Linux).

</details>

## Recap

- Install Python 3 from python.org.
- On Windows, use the Python install manager.
- Check with `python --version` (or `python3 --version`).

## Next lesson

[Lesson 5: Terminal Basics](../lesson-05-terminal-basics/README.md)
