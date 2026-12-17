"""Instructor answers. Run python practice.py to check all eight."""
import sys


# 1. Square each number. What is the type of numbers? What about number?
def squares(numbers):
    return [number * number for number in numbers]


# 2. Make each name uppercase. Which object owns the upper method?
def shout(names):
    return [name.upper() for name in names]


# 3. Return twice the score. Compare the parameter with the name below.
def double_score(score):
    return score * 2


# 4. Return the last item in a nonempty list. Where does counting start?
def last_item(items):
    return items[-1]


# 5. Read the player's health. Check the spelling of the key in CASES.
def health(player):
    return player["health"]


# 6. Double each score. This function runs, but inspect the result.
def double_all(scores):
    return [score * 2 for score in scores]


# 7. Convert text to an integer. Return None on ValueError.
# Negative integers are allowed here. Do not print the answer.
def parse_integer(text):
    try:
        return int(text)
    except ValueError:
        return None


# 8. Return the player's gold. Catch KeyError and return 0 if gold is missing.
def gold(player):
    try:
        return player["gold"]
    except KeyError:
        return 0


# Check your work below. Leave the examples and runner unchanged.
CASES = [
    (squares, [([2, 3, 5], [4, 9, 25]), ([-4], [16])]),
    (shout, [(["Zen", "Kai"], ["ZEN", "KAI"]), ([], [])]),
    (double_score, [(15, 30), (0, 0)]),
    (last_item, [(["Map", "Key"], "Key"), (["Gem"], "Gem")]),
    (health, [({"health": 80}, 80), ({"health": 0}, 0)]),
    (double_all, [([10, 25], [20, 50]), ([3], [6])]),
    (parse_integer, [("12", 12), ("-5", -5), ("ten", None), ("", None)]),
    (gold, [({"gold": 12}, 12), ({}, 0)]),
]


def check(number):
    function, examples = CASES[number - 1]
    for value, expected in examples:
        actual = function(value)
        if actual != expected or type(actual) is not type(expected):
            print(f"Case {number} with {value!r} expected {expected!r}, got {actual!r}")
            return False
    print(f"Case {number} passed")
    return True


if __name__ == "__main__":
    if len(sys.argv) == 1:
        passed = 0
        for number in range(1, len(CASES) + 1):
            try:
                passed += check(number)
            except Exception as error:
                # Only the test runner catches unexpected errors to continue checking.
                print(f"Case {number} raised {type(error).__name__}. Run python practice.py {number}")
        print(f"{passed}/{len(CASES)} passed")
        sys.exit(0 if passed == len(CASES) else 1)
    elif len(sys.argv) == 2 and sys.argv[1] in list("12345678"):
        sys.exit(0 if check(int(sys.argv[1])) else 1)
    else:
        sys.exit("Use python practice.py or python practice.py 1 through 8")
