# PYTHON CLASSES — HOMEWORK
# Complete the methods by replacing pass with your own code.
# Do not use inheritance, imports, or external packages.
# Uncomment the test groups as you finish each part.
#
# PROJECT: BANK ACCOUNT MANAGER
# Use whole dollars (integers) for this exercise. This is a learning
# simulation, not a real banking application.


# PART 1: BUILD A BANK ACCOUNT
class BankAccount:
    # 1. Store the owner and starting balance.
    # The default balance is 0. Assume the starting balance is nonnegative.
    # Create an empty transactions list for THIS account.
    def __init__(self, owner, balance=0):
        pass

    # 2. Return the current balance.
    def get_balance(self):
        pass

    # 3. Print "<owner>: $<balance>".
    def show_balance(self):
        pass

    # 4. Add a positive amount to balance. Record "Deposit: $<amount>"
    # in transactions. Return True on success.
    # Return False for zero or negative amounts without changing anything.
    def deposit(self, amount):
        pass

    # 5. Subtract a positive amount if the account has enough money.
    # Record "Withdrawal: $<amount>" in transactions.
    # Return True on success, otherwise False. Failed withdrawals
    # must not change the balance or transaction history.
    def withdraw(self, amount):
        pass

    # 6. Print every transaction on its own line using a for loop.
    # If there are no transactions, print "No transactions yet".
    def show_transactions(self):
        pass

    # 7. Transfer a positive amount to another BankAccount object.
    # Reject transfers to the same account and insufficient funds.
    # Reuse withdraw() and deposit(). Return True on success;
    # return False on failure. Failed transfers change neither account.
    def transfer(self, other_account, amount):
        pass


# PART 2: MANAGE MULTIPLE ACCOUNTS
class Bank:
    # 8. Store the bank's name and an empty accounts dictionary.
    # Each dictionary key is an account ID and each value is a BankAccount.
    def __init__(self, name):
        pass

    # 9. Add a BankAccount object under the supplied ID.
    # Reject an ID that already exists. Return True if added or False
    # if the ID is already in use.
    def add_account(self, account_id, account):
        pass

    # 10. Return the account with the supplied ID, or None if not found.
    # Hint: dictionaries have a get() method.
    def find_account(self, account_id):
        pass

    # 11. Loop through all account objects and return the sum of their
    # balances. Reuse get_balance(). An empty bank should return 0.
    def total_balance(self):
        pass

    # 12. Print every account's ID, owner's name, and balance.
    # Use a loop over the dictionary's items().
    def show_accounts(self):
        pass


# TESTS: uncomment one group at a time.
if __name__ == "__main__":
    # Group 1: accounts and independent state
    # checking = BankAccount("Sam", 100)
    # savings = BankAccount("Taylor")
    # checking.show_balance()        # Sam: $100
    # savings.show_balance()         # Taylor: $0
    # print(checking.deposit(50))    # True
    # print(checking.withdraw(30))   # True
    # print(checking.get_balance())  # 120
    # print(savings.get_balance())   # 0
    # checking.show_transactions()  # Deposit: $50, then Withdrawal: $30
    # savings.show_transactions()   # No transactions yet

    # Group 2: failed operations and transfers
    # print(checking.deposit(-10))  # False
    # print(checking.deposit(0))    # False
    # print(checking.withdraw(-5))  # False
    # print(checking.withdraw(500)) # False
    # print(checking.transfer(checking, 10))  # False
    # print(checking.transfer(savings, -1))   # False
    # print(checking.transfer(savings, 0))    # False
    # print(checking.transfer(savings, 500))  # False
    # print(checking.get_balance())           # 120
    # print(savings.get_balance())            # 0
    # print(checking.transfer(savings, 40))   # True
    # print(checking.get_balance())           # 80
    # print(savings.get_balance())            # 40
    # checking.show_transactions()           # Deposit: $50, Withdrawal: $30,
    #                                        # Withdrawal: $40 (separate lines)
    # savings.show_transactions()            # Deposit: $40

    # Group 3: bank and account management
    # bank = Bank("Python Bank")
    # print(bank.total_balance())             # 0
    # print(bank.add_account("A1", checking))  # True
    # print(bank.add_account("A2", savings))   # True
    # print(bank.add_account("A1", savings))   # False
    # print(bank.find_account("A1").owner)    # Sam
    # print(bank.find_account("missing"))     # None
    # print(bank.total_balance())             # 120
    # bank.show_accounts()                   # A1 Sam $80, A2 Taylor $40

    pass


# BONUS: Create an interactive menu with a while loop:
# 1. Create an account (choose an ID, name and starting balance)
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Show transaction history
# 6. Show all accounts
# 7. Quit
# Look up each account with find_account() and handle missing IDs.
# Assume the user enters valid integer amounts when asked for a number.
# Reject negative starting balances, nonpositive transaction amounts,
# duplicate IDs and withdrawals/transfers that exceed available funds.
# Keep menu logic in a separate function.
