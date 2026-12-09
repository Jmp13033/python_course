# PYTHON CLASSES — HOMEWORK SOLUTIONS
# Instructor reference. Exercises 1–12 and bonus menu.
# Whole-dollar integer amounts only; this is a learning simulation.


# PART 1: BANK ACCOUNT
class BankAccount:
    # 1
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    # 2
    def get_balance(self):
        return self.balance

    # 3
    def show_balance(self):
        print(f"{self.owner}: ${self.balance}")

    # 4
    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        self.transactions.append(f"Deposit: ${amount}")
        return True

    # 5
    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        self.transactions.append(f"Withdrawal: ${amount}")
        return True

    # 6
    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet")
        else:
            for transaction in self.transactions:
                print(transaction)

    # 7
    def transfer(self, other_account, amount):
        if self is other_account:
            return False
        if self.withdraw(amount):
            other_account.deposit(amount)
            return True
        return False


# PART 2: BANK
class Bank:
    # 8
    def __init__(self, name):
        self.name = name
        self.accounts = {}

    # 9
    def add_account(self, account_id, account):
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = account
        return True

    # 10
    def find_account(self, account_id):
        return self.accounts.get(account_id)

    # 11
    def total_balance(self):
        total = 0
        for account in self.accounts.values():
            total += account.get_balance()
        return total

    # 12
    def show_accounts(self):
        for account_id, account in self.accounts.items():
            print(f"{account_id} {account.owner} ${account.get_balance()}")


# BONUS: Interactive bank menu.
# Assumes the user enters valid integers when prompted for amounts,
# as specified in the homework.
def bank_menu():
    bank = Bank("Python Bank")

    while True:
        print("\n1. Create an account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Show transaction history")
        print("6. Show all accounts")
        print("7. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            account_id = input("Account ID: ")
            owner = input("Owner name: ")
            balance = int(input("Starting balance: "))
            if balance < 0:
                print("Starting balance cannot be negative.")
            elif bank.add_account(account_id, BankAccount(owner, balance)):
                print("Account created.")
            else:
                print("Account ID already exists.")

        elif choice in ["2", "3", "4", "5"]:
            account_id = input("Account ID: ")
            account = bank.find_account(account_id)
            if account is None:
                print("Account not found.")
                continue

            if choice == "2":
                amount = int(input("Deposit amount: "))
                if account.deposit(amount):
                    print("Deposit successful.")
                else:
                    print("Invalid amount.")

            elif choice == "3":
                amount = int(input("Withdrawal amount: "))
                if account.withdraw(amount):
                    print("Withdrawal successful.")
                else:
                    print("Invalid amount or insufficient funds.")

            elif choice == "4":
                target_id = input("Destination account ID: ")
                target = bank.find_account(target_id)
                if target is None:
                    print("Destination account not found.")
                    continue
                amount = int(input("Transfer amount: "))
                if account.transfer(target, amount):
                    print("Transfer successful.")
                else:
                    print("Transfer rejected.")

            else:
                account.show_transactions()

        elif choice == "6":
            bank.show_accounts()
            print(f"Total balance: ${bank.total_balance()}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


def run_tests():
    print("--- Group 1: accounts ---")
    checking = BankAccount("Sam", 100)
    savings = BankAccount("Taylor")
    checking.show_balance()
    savings.show_balance()
    deposited = checking.deposit(50)
    withdrawn = checking.withdraw(30)
    print(deposited)               # True
    print(withdrawn)               # True
    print(checking.get_balance())  # 120
    print(savings.get_balance())   # 0
    checking.show_transactions()
    savings.show_transactions()
    assert deposited and withdrawn
    assert checking.get_balance() == 120
    assert savings.get_balance() == 0

    print("\n--- Group 2: transfers ---")
    original_transactions = checking.transactions.copy()
    failures = [
        checking.deposit(-10),
        checking.deposit(0),
        checking.withdraw(-5),
        checking.withdraw(500),
        checking.transfer(checking, 10),
        checking.transfer(savings, -1),
        checking.transfer(savings, 0),
        checking.transfer(savings, 500),
    ]
    for result in failures:
        print(result)              # False
        assert result is False
    assert checking.transactions == original_transactions
    assert savings.transactions == []
    print(checking.get_balance())  # 120
    print(savings.get_balance())   # 0
    transferred = checking.transfer(savings, 40)
    print(transferred)             # True
    print(checking.get_balance())  # 80
    print(savings.get_balance())   # 40
    checking.show_transactions()
    savings.show_transactions()
    assert transferred
    assert checking.get_balance() == 80
    assert savings.get_balance() == 40
    assert checking.transactions == [
        "Deposit: $50", "Withdrawal: $30", "Withdrawal: $40"
    ]
    assert savings.transactions == ["Deposit: $40"]

    print("\n--- Group 3: bank ---")
    bank = Bank("Python Bank")
    print(bank.total_balance())    # 0
    assert bank.total_balance() == 0
    first_added = bank.add_account("A1", checking)
    second_added = bank.add_account("A2", savings)
    duplicate = bank.add_account("A1", savings)
    print(first_added)             # True
    print(second_added)            # True
    print(duplicate)               # False
    print(bank.find_account("A1").owner)  # Sam
    print(bank.find_account("missing"))   # None
    print(bank.total_balance())    # 120
    bank.show_accounts()
    assert first_added and second_added and not duplicate
    assert bank.find_account("A1") is checking
    assert bank.find_account("missing") is None
    assert bank.total_balance() == 120
    print("\nAll homework checks passed!")


if __name__ == "__main__":
    run_tests()
    # Uncomment to try the bonus project:
    # bank_menu()
