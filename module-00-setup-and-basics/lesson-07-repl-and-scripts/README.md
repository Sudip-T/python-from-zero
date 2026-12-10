# Lesson 7: Running Python: The Shell (REPL) and Scripts

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson you can run Python code in two ways, the interactive shell and a script file, and know when to use each.

## Before you start

[Lesson 6: Choose Your Editor](../lesson-06-choose-an-editor/README.md)

## 1. The Python shell (REPL)

REPL stands for **Read, Evaluate, Print, Loop**. It reads one line, runs it, prints the result, and waits for the next line.

Open a terminal and type `python` (or `python3` on macOS and Linux). You will see a `>>>` prompt:

```python
>>> 2 + 3
5
>>> print("Hello, Python!")
Hello, Python!
>>> 10 / 4
2.5
>>> exit()
```

Use the shell for quick experiments, such as checking a calculation or testing how a function behaves. Nothing you type is saved.

## 2. Script files

A **script** is a text file with the extension `.py` that contains your program. Create `hello.py`:

```python
print("Hello, World!")
print("I am learning Python.")
```

Run it in one of two ways:

- Click the **Run** button at the top right of VS Code, or
- In the terminal, go to the folder and type `python hello.py` (or `python3 hello.py`)

**Output**

```
Hello, World!
I am learning Python.
```

The file is also in [`examples/hello.py`](examples/hello.py).

## 3. Which one should I use?

| | Shell (REPL) | Script file |
|---|---|---|
| Saved? | No | Yes |
| Best for | Quick experiments | Real programs |
| Runs | One line at a time | The whole file, top to bottom |
| Run again later? | Retype | Run the same command |

## Common mistakes

| Problem | Cause | Fix |
|---|---|---|
| `can't open file ... No such file or directory` | You are in a different folder from the script | Use `cd` to go to the script's folder, or run it with the full path |
| `>>>` appears and your command isn't recognised | You are still inside the Python shell | Type `exit()` first, then run your command in the terminal |
| `python hello.py` shows an old version of the code | The file wasn't saved | Save the file (or turn on Auto Save) |

## Exercises

1. Open the shell and calculate `15 * 4 + 7` and `100 / 8`. Then exit.
2. Create `hello.py` with two print lines and run it from the terminal.
3. Change the text, save, and run again to see the new output.

## Solutions

```python
>>> 15 * 4 + 7
67
>>> 100 / 8
12.5
```

## Quick check

1. What does REPL stand for?
2. How do you leave the Python shell?
3. Which is better for a program you want to save and run again: the shell or a script file?
4. What file extension do Python scripts use?

<details>
<summary>Show the answers</summary>

1. Read, Evaluate, Print, Loop.
2. Type `exit()`.
3. A script file, because it is saved and can be run again.
4. `.py`

</details>

## Recap

- The shell runs one line at a time and is great for experiments.
- A script file is saved and runs top to bottom.
- Run a script with `python filename.py`, or the Run button in VS Code.

## Next lesson

[Lesson 8: Your First Program](../lesson-08-first-program/README.md)