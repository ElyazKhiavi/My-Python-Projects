import uuid


class BankAccount:
    """Represents a single account with a holder name, account number, and balance."""

    def __init__(self, account_number, holder_name, initial_balance=0.0):
        self.account_number = account_number  #  unique, assigned by the Bank class.
        self.holder_name = holder_name  # owner’s name.
        self.balance = initial_balance  # current balance, never negative (unless bug).
        self.transactions = []  # records every deposit/withdraw/transfer event.

    def deposit(self, amount):
        """if amount > 0, add to balance, append a string to transactions, return True. Otherwise print error and"""
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount:,.2f}")
            print(f"Deposited ${amount:,.2f}. New balance: ${self.balance:,.2f}")
            return True
        print("The deposit amount must be more then ZERO!")
        return False

    def withdraw(self, amount):
        """if 0 < amount <= balance, subtract, append transaction, return True. Otherwise print error and return False."""
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdraw: -${amount:,.2f}")
            print(f"Withdrew ${amount:,.2f}. New balance: ${self.balance:,.2f}")
            return True
        if amount <= 0:
            print("The withdraw amount must be more then ZERO.")
        if amount > self.balance:
            print(f"Insufficient funds. Current balance: ${self.balance:,.2f}")
        return False

    def get_balance(self):
        """return self.balance."""
        print(
            f"Account {self.account_number}: {self.holder_name} | Balance: ${self.balance:,.2f}"
        )
        return self.balance

    def get_transactions(self):
        """print the transaction history in a readable format."""
        print(
            f"--- Transactions for Account {self.account_number} ({self.holder_name}) ---"
        )
        if self.transactions:
            for i in range(len(self.transactions)):
                print(f"{i+1}. {self.transactions[i]}")
        else:
            print("\nThe account does not have any transactions yet!")
        print(f"\n--- Balance: ${self.balance:,.2f} ---")

    def __str__(self):
        """return a formatted string like "Account 1001: Alice | Balance: $150.00"."""
        return f"Account {self.account_number}: {self.holder_name} | Balance: ${self.balance:,.2f}"


### TEST
# new_account = BankAccount(account_number=1010, holder_name="Senna", initial_balance=50)
# new_account.deposit(1200)
# new_account.deposit(1200)
# new_account.withdraw(200)
# new_account.withdraw(2000)
# print(new_account)
# new_account.get_transactions()
