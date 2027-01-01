# Lesson 5: Terminal Basics

**Module:** 0, Setup and Programming Basics  |  **Level:** Beginner (with optional advanced notes)  |  **Time:** about 25 minutes

## Goal

By the end of this lesson you can open a terminal, move between folders, create folders, and understand how a script is run from the terminal.

Already comfortable with these? Jump to [For experienced developers](#for-experienced-developers).

## Before you start

[Lesson 4: Install Python 3](../lesson-04-install-python/README.md)

## 1. What is the terminal?

The terminal (or command prompt) is a text window where you control your computer by typing commands. Developers use it constantly, because it is fast and most developer tools work from it.

Open it:

- **Windows:** Command Prompt or PowerShell
- **macOS:** Terminal
- **Linux:** Terminal
- **Any system:** the built-in terminal in VS Code

## 2. The commands every beginner needs

| Task | Windows | macOS and Linux |
|---|---|---|
| Where am I? | `cd` (Command Prompt), `pwd` (PowerShell) | `pwd` |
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

The `>` symbol sends output to a file instead of the screen.

> **Careful:** `type nul > hello.py` empties `hello.py` if it already exists.

## 5. Running a script (preview)

Once you are in the folder that contains `hello.py`, run it with:

```
python hello.py
```

(Use `python3 hello.py` on macOS and Linux.) An empty file prints nothing. You will practise this in Lessons 7 and 8.

## Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Running a command in the wrong folder | "No such file or directory" or similar | Check where you are and move to the right folder |
| Typing a command from another system | "command not found" or "not recognized" | Use the right column of the table above |
| Spaces in folder names | The command splits the name into parts | Use names like `python-course`, or put the name in quotes |

## Exercises

1. Open a terminal and find out which folder you are in.
2. Create a folder named `python-course`, move into it, and create a folder named `module-00` inside it.
3. List the contents of `python-course` to confirm that `module-00` exists.
4. Go back up one level.

<details>
<summary>Show the solutions</summary>

Use `cd` (Command Prompt) or `pwd` (PowerShell, macOS, Linux) for step 1, then:

```
mkdir python-course
cd python-course
mkdir module-00
dir          (Windows)   or   ls   (macOS and Linux)
cd ..
```

</details>

## Quick check

1. Which command shows where you are?
2. Which command makes a folder?
3. How do you go up one level?
4. What does the Tab key do?

<details>
<summary>Show the answers</summary>

1. `pwd` on macOS, Linux and PowerShell, or `cd` in Command Prompt.
2. `mkdir foldername`
3. `cd ..`
4. It auto-completes file and folder names.

</details>

## For experienced developers

Optional. Beginners can skip this and come back later.

<details>
<summary>Open the advanced notes</summary>

### Faster navigation

| Command | What it does | Works in |
|---|---|---|
| `cd ~` | Go to your home folder | PowerShell, macOS, Linux |
| `cd /` | Go to the root folder | macOS, Linux |
| `cd ../..` | Go up two levels | macOS, Linux, PowerShell (use `cd ..\..` in Command Prompt) |
| `cd -` | Go back to the previous folder | macOS, Linux, PowerShell 7 |

### Shell differences

| Feature | Command Prompt | PowerShell | Bash / Zsh |
|---|---|---|---|
| Redirect output | `>` `>>` | `>` `>>` | `>` `>>` |
| Pipe | `\|` | `\|` | `\|` |
| Run next only if the first succeeds | `&&` | `&&` (PowerShell 7 or later) | `&&` |
| Environment variable | `%VAR%` | `$env:VAR` | `$VAR` |

On Windows, WSL or Git Bash give you a Bash-like terminal.

### Getting help

```
man ls               # macOS and Linux manual
git --help           # many tools support --help
help cd              # Command Prompt
Get-Help New-Item    # PowerShell
```

### Piping and redirection

```
ls | grep '\.py$'                # macOS and Linux: list .py files
dir *.py                         # Windows: list .py files
python script.py > out.txt       # save normal output to a file
python script.py > out.txt 2>&1  # save output and errors
```

Use `python3` on macOS and Linux.

### PATH

`PATH` is the list of folders your shell searches for programs.

| Task | Command Prompt | PowerShell | macOS and Linux |
|---|---|---|---|
| Show PATH | `echo %PATH%` | `$env:PATH` | `echo $PATH` |
| Find Python | `where python` | `Get-Command python` | `which python3` |

If Python isn't found, check the fixes in [Lesson 4](../lesson-04-install-python/README.md). PATH is one possible cause.

### Remote terminals (SSH)

```
ssh user@server.com              # connect to a remote machine
scp file.py user@server.com:~/   # copy a file to it
```

### Aliases

```
alias ll='ls -la'    # Bash and Zsh
```

To keep an alias, add it to `~/.bashrc` or `~/.zshrc`.

### Containers and CI

```
docker run -it python:3 bash     # open a shell inside a Python container
```

This needs Docker installed. CI services such as GitHub Actions also run shell commands.

### Advanced exercises

1. Find which Python your terminal runs.
2. List only the `.py` files in a folder.
3. Create an alias for a command you use often (Bash or Zsh).

</details>

## Recap

- The terminal controls your computer with typed commands.
- Learn five commands: where am I, list, make a folder, change folder, go up.
- Always check which folder you are in before running a script.

## Next lesson

[Lesson 6: Choose Your Editor](../lesson-06-choose-an-editor/README.md)
