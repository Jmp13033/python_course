# Zen's dictionary workshop

The shopkeeper needs help counting supplies. How many potions are left? What should the shop show when someone asks for an item it doesn't carry?

## Start here

1. Read [What is a dictionary?](what_is_a_dictionary.md) together. Point to one key and its value.
2. Open **practice.py** in VS Code. Keep that file open beside the terminal.
3. From the root of python_course, run the following in PowerShell.

~~~powershell
Set-Location practice/exercises/dictionaries/study
python lesson.py
~~~

Use Python 3. No packages needed. If Windows uses `py`, substitute it for `python`.

## How to play

Each round shows a small example. Type your prediction in the terminal. Then replace the matching `pass` in [practice.py](practice.py) with Python code. Keep the indentation, press Ctrl+S, and press Enter in the terminal. The lesson reads your saved code again and gives a hint if needed.

Each question gets a **fresh** inventory. Your edits stay in practice.py. Enter q at a prompt to stop. Use `python lesson.py 3` to start at round 3, or substitute any number from 1 to 5.

| Round | Skill | Time |
| --- | --- | --- |
| 1 | Look up a quantity | 5 min |
| 2 | Change an existing quantity | 5 min |
| 3 | Add a new item | 5 min |
| 4 | Handle a missing item | 5 min |
| 5 | Count every item with a loop | 10 min |

**Finish together** — Run `python check.py`. Explain why there are three kinds of supplies but six individual items. Try changing a quantity on paper. Which answers will change?

**Later** — Complete [homework.py](homework.py) and run `python check.py homework`. The last question is a bonus.

[Instructor notes and answers](solutions/README.md)
