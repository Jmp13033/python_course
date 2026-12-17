"""Python Bank. Complete the three TODOs, then try the README test sequence."""


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.transactions.append(f"Deposit: ${amount}")
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.transactions.append(f"Withdrawal: ${amount}")
        return True

    def show(self):
        print(f"{self.owner} has ${self.balance}")
        for transaction in self.transactions:
            print(transaction)
        if not self.transactions:
            print("No transactions yet")


def read_amount(text):
    # TODO 1. Convert text to int. Catch ValueError, print a helpful
    # message and return None. Use an if to reject zero and negatives.
    # Return a positive integer on success.
    pass


def find_account(accounts, account_id):
    # TODO 2. Look up accounts[account_id]. On KeyError, print a
    # message and return None. Otherwise return the account object.
    pass


def main():
    accounts = {"A1": BankAccount("Sam", 100), "A2": BankAccount("Taylor", 40)}
    while True:
        print("1 Deposit | 2 Withdraw | 3 View | 4 Quit")
        choice = input("Choose > ").strip()
        if choice == "4":
            break
        if choice not in ("1", "2", "3"):
            print("Choose a listed option.")
            continue

        account = find_account(accounts, input("Account ID (A1 or A2) > ").strip())
        if account is None:
            continue
        if choice == "3":
            account.show()
            continue

        amount = read_amount(input("Amount > "))
        if amount is None:
            continue

        # TODO 3. Use choice to call deposit or withdraw. If withdraw
        # returns False, explain why. Show the account after the attempt.
        # Do not change the balance or history directly.
        pass


if __name__ == "__main__":
    main()
