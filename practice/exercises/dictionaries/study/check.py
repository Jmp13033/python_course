"""Reload the saved student file on every attempt. Use only your own local work."""
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
STOCK = {"potion": 3, "shield": 1, "map": 2}
FRUIT = {"apple": 5, "pear": 2}
HINTS = [
    "Look up the quoted key in square brackets and return the number.",
    "Start with the current quantity. Change only the requested shelf.",
    "Assign a value under the new key. Keep the other keys.",
    "Use .get with the variable (no quotes) and a default of 0.",
    "Loop over .values() and add each number to total. Return after the loop.",
]


def cases(group, number):
    if group == "practice":
        samples = [STOCK, {"potion": 7, "shield": 2, "map": 5, "gem": 1}]
        first, changed, delta, new, quantity = "potion", "map", 2, "rope", 4
    else:
        samples = [FRUIT, {"apple": 1, "pear": 8, "lime": 3}]
        first, changed, delta, new, quantity = "pear", "apple", -1, "plum", 6
    for data in samples:
        if number == 4:
            for key in list(data) + ["torch"]:
                yield data, (key,), data.get(key, 0)
        else:
            expected = {
                1: data[first],
                2: {**data, changed: data[changed] + delta},
                3: {**data, new: quantity},
                5: sum(data.values()),
            }
            yield data, (), expected[number]


def check(group, number, solution=False):
    folder = ROOT / "solutions" if solution else ROOT
    path = folder / (group + ".py")
    try:
        answer = runpy.run_path(str(path))["q" + str(number)]
        for data, args, expected in cases(group, number):
            actual = answer(data.copy(), *args)
            if type(actual) != type(expected) or actual != expected:
                print("Starting data", data)
                if args:
                    print("Requested key", args[0])
                print(f"Expected {expected!r}, got {actual!r}.")
                if actual is None:
                    print("Did you save and return your answer?")
                break
        else:
            print(f"Q{number} passed on both inventories.")
            return True
    except SyntaxError as error:
        print(f"Check line {error.lineno} of {path.name} for {error.msg}.")
        return False
    except Exception as error:
        print(f"Q{number} raised {type(error).__name__} ({error}).")
    print("Hint:", HINTS[number - 1])
    return False


if __name__ == "__main__":
    mode = sys.argv[1:] or ["practice"]
    if mode not in (["practice"], ["homework"], ["solution"]):
        sys.exit("Use python check.py practice, homework or solution")
    groups = ["practice", "homework"] if mode == ["solution"] else mode
    success = True
    for group in groups:
        print(group.title())
        results = [check(group, n, mode == ["solution"]) for n in range(1, 6)]
        required = 4 if group == "homework" else 5
        print(f"{sum(results[:required])}/{required} required passed")
        if required == 4:
            print("Bonus passed" if results[4] else "Bonus still open")
        success = success and all(results[:required])
    sys.exit(0 if success else 1)
