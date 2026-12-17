"""Python Bank. Instructor solution with transfer bonus."""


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
    try:
        amount = int(text)
    except ValueError:
        print("Enter whole dollars.")
        return None
    if amount <= 0:
        print("Enter a positive amount.")
        return None
    return amount


def find_account(accounts, account_id):
    try:
        return accounts[account_id]
    except KeyError:
        print("Account not found.")
        return None


def transfer(source, target, amount):
    if source is target or not source.withdraw(amount):
        return False
    target.deposit(amount)
    return True


def main():
    accounts = {"A1": BankAccount("Sam", 100), "A2": BankAccount("Taylor", 40)}
    while True:
        print("1 Deposit | 2 Withdraw | 3 View | 4 Quit | 5 Transfer")
        choice = input("Choose > ").strip()
        if choice == "4":
            break
        if choice not in ("1", "2", "3", "5"):
            print("Choose a listed option.")
            continue

        account = find_account(accounts, input("Account ID (A1 or A2) > ").strip())
        if account is None:
            continue
        if choice == "3":
            account.show()
            continue

        if choice == "5":
            target = find_account(accounts, input("Destination ID > ").strip())
            if target is None:
                continue

        amount = read_amount(input("Amount > "))
        if amount is None:
            continue

        if choice == "1":
            account.deposit(amount)
        elif choice == "2":
            if not account.withdraw(amount):
                print("Insufficient funds.")
        elif not transfer(account, target, amount):
            print("Transfer failed. Check the balance and use different accounts.")
        else:
            target.show()
        account.show()


if __name__ == "__main__":
    main()
