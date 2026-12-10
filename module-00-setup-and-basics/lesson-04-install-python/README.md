# Lesson 4: Install Python 3 and Check the Version

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson Python 3 is installed on your computer and you can confirm it works.

## Before you start

[Lesson 3: Compiled vs Interpreted Languages](../lesson-03-compiled-vs-interpreted/README.md)

## 1. Download from the official site

Always download Python from **python.org/downloads**, not from random websites. Any recent Python 3 version is fine for this course.

## 2. Windows

1. Download the latest Python 3 installer.
2. Run it. On the first screen, **tick "Add python.exe to PATH"**. This is the most important step.
3. Click **Install Now** and wait until it finishes.
4. Open Command Prompt or PowerShell and run:

```
python --version
```

You should see something like `Python 3.x.x`. If `python` doesn't work, try `py --version`.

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

## 5. Check that pip works too

`pip` is Python's package installer. You will use it later.

```
python -m pip --version
```

(Use `python3 -m pip --version` on macOS and Linux.)

## 6. Check from inside Python

Run the example file [`examples/check_python.py`](examples/check_python.py), or open the Python shell and type:

```python
import sys
print(sys.version)
```

## Common mistakes

| Problem | Cause | Fix |
|---|---|---|
| `'python' is not recognized` (Windows) | Python was installed without the PATH option | Re-run the installer, choose Modify or reinstall, and tick "Add python.exe to PATH". Meanwhile, try `py --version`. |
| Typing `python` opens the Microsoft Store (Windows) | An app execution alias is turned on | Open Settings, search for "App execution aliases", and turn off the Python aliases. Reopen the terminal. |
| `command not found: python` (Mac, Linux) | The command is named differently | Use `python3` instead of `python`. |
| Version shows `Python 2.x` | An old system Python is first on the path | Use `python3`, or fix your PATH. |

## Exercises

1. Check the Python version in your terminal.
2. Check the pip version.

## Quick check

<details>
<summary>Show the answers</summary>

1. `python --version` (or `python3 --version` on Mac and Linux).
2. `python -m pip --version`.
3. The Windows PATH checkbox lets you run `python` from any folder.

</details>

## Recap

- Install Python 3 from python.org.
- On Windows, tick "Add python.exe to PATH".
- Check with `python --version` (or `python3 --version`).

## Next lesson

[Lesson 5: Terminal Basics](../lesson-05-terminal-basics/README.md)
