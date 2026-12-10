# Lesson 6: Choose Your Editor

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 20 minutes

## Goal

By the end of this lesson you have installed a code editor, set it up for Python, and understand the options.

## Before you start

[Lesson 5: Terminal Basics](../lesson-05-terminal-basics/README.md)

## 1. The three popular choices

| Tool | What it is | Best for |
|---|---|---|
| **VS Code** (recommended) | A free, lightweight editor with extensions | Everything in this course: Python, web development, and more |
| **PyCharm** | A full IDE made for Python by JetBrains. It has a free edition and a paid edition. Check JetBrains' website for what each includes today. | Large Python projects, deep tooling |
| **Jupyter Notebook** | An interactive notebook where code runs in cells | Data science, experiments, and teaching |

This course uses **VS Code**, because it works for the whole path from Python basics to Django, APIs, and AI. You can switch tools later.

## 2. Install VS Code

1. Download it from **code.visualstudio.com** and install it.
2. Open VS Code and click the **Extensions** icon in the left sidebar.
3. Search for **Python** (published by Microsoft) and install it.
4. Create a folder for the course (for example `python-course`) and open it with **File, Open Folder**.
5. Select your interpreter: press `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac), type `Python: Select Interpreter`, and choose the Python you installed in Lesson 4.

## 3. A quick tour

- **Explorer** (left): your files and folders
- **Editor** (centre): where you type code
- **Terminal** (bottom): open it with `` Ctrl+` ``
- **Run button** (top right): runs the current file

## 4. Settings worth changing

- Increase the font size so code is easy to read.
- Turn on **Auto Save** (File menu).
- Pick a theme you like.

## Common mistakes

| Problem | Fix |
|---|---|
| No Run button appears | Install the Python extension and open a `.py` file |
| VS Code uses the wrong Python | Use `Python: Select Interpreter` and choose the right one |
| You can't find the terminal | Press `` Ctrl+` `` or use the Terminal menu |

## Exercises

1. Install VS Code and the Python extension.
2. Open your `python-course` folder in VS Code.
3. Select your Python interpreter and confirm it in the status bar at the bottom.
4. Open the integrated terminal and run `python --version` (or `python3 --version`).

## Quick check

<details>
<summary>Show the answers</summary>

1. VS Code is a lightweight editor. PyCharm is a full Python IDE.
2. Jupyter Notebook is good for data science and experiments.
3. `Python: Select Interpreter`.
4. `` Ctrl+` ``

</details>

## Recap

- VS Code is free and works for the whole course.
- Install the Python extension and select your interpreter.
- PyCharm and Jupyter Notebook are good tools you can explore later.

## Next lesson

[Lesson 7: The Python Shell and Scripts](../lesson-07-repl-and-scripts/README.md)
