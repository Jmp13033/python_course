# Debugging and exception handling

**Mission** — Find out why a program crashed, fix a program that quietly gives the wrong answer, and keep a bank menu running when someone types bad input.

Use Python 3. From the root of python_course, run these commands in PowerShell.

~~~powershell
Set-Location practice/exercises/debugging
python practice.py 1
~~~

## 1. Read a traceback (15 minutes)

Open [practice.py](practice.py). The first run should crash. Read the last line first. It names the exception and gives a clue about the values involved. Then look just above it for the last line in your file that Python tried to run.

For example, imagine this line in a game.

~~~python
print("HP " + 100)
~~~

Python reports `TypeError: can only concatenate str (not "int") to str`. The plus sign is trying to join text and an integer. An f-string such as `print(f"HP {100}")` can display both.

| Exception | First question to ask |
| --- | --- |
| TypeError | What types did I give this operation? |
| AttributeError | Does this object have that method? |
| NameError | Did I define this exact name before using it? |
| IndexError | Does that position exist in the list? |
| KeyError | Is that key in the dictionary? |
| ValueError | Can the function use this value, such as converting "ten" to an integer? |

Run cases 1 through 6 separately by changing the number in the command. For each one, predict the result, run it, change one expression, save and rerun. Keep the original data and expected answers. For the list exercises, try printing both the whole list and one item inside a regular loop.

**Case 6** runs without an exception. Compare the shape of the actual result with the expected result. Explain why a program that finishes can still be wrong.

## 2. Recover from bad input (20 minutes)

Run [lesson.py](lesson.py) with `python lesson.py`. Follow the prompts and predict the next line before pressing Enter.

~~~python
try:
    amount = int(text)
except ValueError:
    print("Enter a whole number.")
else:
    print("Converted successfully.")
finally:
    print("Attempt finished.")
~~~

- Keep the risky operation inside `try`.
- Use `except` for a specific problem you know how to handle.
- The `else` block runs when the try block finishes normally.
- The optional `finally` block runs on the way out, even when an exception occurs. It is useful for cleanup.

Now finish cases 7 and 8 in practice.py. Run `python practice.py` to check all eight. If you get stuck, run just that case again.

**Discuss** — Why does `int("-5")` succeed even though a deposit of −5 dollars should fail? Which part needs an if statement?

## 3. Rescue the bank menu (25 minutes)

Open [bank.py](bank.py) and run `python bank.py`. The account class is supplied so you can focus on the menu. Compare its methods with the [Bank Account Manager](../classes/classes_homework.py). Work through the three TODOs. Run the following sequence in one session.

| Action | Expected result |
| --- | --- |
| Choose 9 | Show a menu hint and ask again |
| Deposit into X9 | Report a missing account and skip the amount prompt |
| Deposit abc, then 2.5 into A1 on separate attempts | Explain the whole-dollar rule each time |
| Deposit 0, then -5 into A1 on separate attempts | Reject both |
| Withdraw 101 from A1 | Reject it and leave A1 at $100 |
| Deposit 25 into A1, then withdraw 10 | A1 now has $115 and two transactions |
| View A2 | A2 still has $40 and no transactions |
| Choose 4 | Exit |

**Exit ticket** — Explain why a misspelled variable should be fixed in the code, while a mistyped amount should lead to another attempt.

**Homework** — Add a transfer option. Check both IDs, reject transfers to the same account, and reuse withdraw and deposit. A failed transfer must leave both histories unchanged. Start fresh and transfer $30 from A1 to A2. Verify balances of $70 and $70.

## Instructor references

[Practice answers](solutions/practice.py) · [Bank and transfer solution](solutions/bank.py)
