# Lesson 5: Terminal Basics

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner  |  **Time:** about 25 minutes

## Goal

By the end of this lesson you can open a terminal, move between folders, create folders, and understand how a script is run from the terminal.

## Before you start

[Lesson 4: Install Python 3](../lesson-04-install-python/README.md)

## 1. What is the terminal?

The terminal (or command prompt) is a text window where you control your computer by typing commands. Developers use it constantly, because it is fast and every server and developer tool supports it.

Open it:

- **Windows:** Command Prompt or PowerShell
- **macOS:** Terminal
- **Linux:** Terminal
- **Any system:** the built-in terminal in VS Code

## 2. The commands every beginner needs

| Task | Windows | macOS and Linux |
|---|---|---|
| Where am I? | `cd` (with no argument) | `pwd` |
| List files | `dir` | `ls` |
| Make a folder | `mkdir lesson05` | `mkdir lesson05` |
| Move into a folder | `cd lesson05` | `cd lesson05` |
| Go up one level | `cd ..` | `cd ..` |
| Clear the screen | `cls` | `clear` |

Tips:

- Press **Tab** to auto-complete file and folder names.
- Press the **Up arrow** to repeat the last command.

## 3. Paths

A **path** is the address of a file or folder. An **absolute path** starts at the top of your drive (for example `C:\Users\Sudip\python-course` or `/home/sudip/python-course`). A **relative path** starts from where you are now (for example `python-course/module-00`).

## 4. Creating an empty file

Usually you create files in your editor. If you want to do it from the terminal:

| System | Command |
|---|---|
| Windows (Command Prompt) | `type nul > hello.py` |
| Windows (PowerShell) | `New-Item hello.py` |
| macOS and Linux | `touch hello.py` |

## 5. Running a script (preview)

Once you are in the folder that contains `hello.py`, run it with:

```
python hello.py
```

(Use `python3 hello.py` on macOS and Linux.) You will practise this in Lessons 7 and 8.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Running a command in the wrong folder | "No such file or directory" | Check where you are (`cd` or `pwd`) and move to the right folder |
| Typing a Windows command on Mac/Linux (or the reverse) | "command not found" | Use the right column of the table above |
| Spaces in folder names | The command breaks into two parts | Use names like `python-course`, or put the name in quotes |

## Exercises

1. Open a terminal and find out which folder you are in.
2. Create a folder named `python-course`, move into it, and create a folder named `module-00` inside it.
3. List the contents of `python-course` to confirm that `module-00` exists.
4. Go back up one level.

## Solutions

```
mkdir python-course
cd python-course
mkdir module-00
dir          (Windows)   |   ls   (macOS and Linux)
cd ..
```

## Quick check

<details>
<summary>Show the answers</summary>

1. `pwd` on macOS and Linux, or `cd` on Windows.
2. `mkdir foldername`.
3. `cd ..`
4. It auto-completes file and folder names.

</details>

## Recap

- The terminal controls your computer with typed commands.
- Learn five commands: where am I, list, make a folder, change folder, go up.
- Always check which folder you are in before running a script.

## Next lesson

[Lesson 6: Choose Your Editor](../lesson-06-choose-an-editor/README.md)
