"""A guided dictionary lesson. Run python lesson.py or python lesson.py 3."""
import sys
from check import STOCK, check

ROUNDS = [
    ("Read a key", 'print(stock["map"])', 2,
     "The key map points to 2. Look between the brackets to see which shelf to read.",
     "Return the potion count."),
    ("Restock a shelf", 'stock["potion"] += 1\nprint(stock["potion"])', 4,
     "The += operation adds to the old value. Three potions plus one makes four.",
     "Add two to the current map count."),
    ("Add a shelf", 'stock["torch"] = 5\nprint(stock["torch"])', 5,
     "The key torch was missing, so assignment creates a new pair.",
     "Add a new rope shelf holding four ropes."),
    ("A missing key", 'item = "boots"\nprint(stock.get(item, 0))', 0,
     "There is no boots key. The second argument to get supplies the fallback.",
     "Look up the item variable and return zero if the key is missing."),
    ("Count the supplies", 'total = 0\nfor count in stock.values():\n    total += count\nprint(total)', 6,
     "values() gives 3, 1 and 2. The running total goes from 0 to 3 to 4 to 6.",
     "Use a loop to add all quantities. Keep the return outside the loop."),
]


def ask(prompt):
    answer = input(prompt).strip().lower()
    if answer == "q":
        sys.exit("Keep your saved practice.py. Resume with python lesson.py and the round number.")
    return answer


def main():
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in list("12345")):
        sys.exit("Start with python lesson.py or add a round number from 1 to 5.")
    start = int(sys.argv[1]) if len(sys.argv) == 2 else 1
    print("Welcome, Zen! Open practice.py beside this window. Type q to stop.")
    for n in range(start, 6):
        title, example, result, reason, task = ROUNDS[n - 1]
        print(f"\nRound {n}/5 | {title}")
        print("stock =", STOCK)
        print(example)
        guess = ask("What number will print? ")
        if guess == str(result):
            print("Correct!", reason)
        else:
            print("It prints", result)
            print(reason)
        print("\nYour turn. Start fresh with stock =", STOCK)
        print(f"Practice Q{n}. {task}")
        while True:
            ask("Edit practice.py, save with Ctrl+S, then press Enter to check. ")
            if check("practice", n):
                break
            print("Try the same question again. Your example is above.")
    print("You reached the end! Run python check.py to review all five answers.")


if __name__ == "__main__":
    main()
