# BankAccount.py
# ----------------
# Represents a single bank account.
# No file persistence, just in-memory data.

class BankAccount:
    """A single account with holder name, account number, and balance."""

    def __init__(self, account_number, holder_name, initial_balance=0.0):
        self.account_number = account_number      # unique ID
        self.holder_name = holder_name            # owner's name
        self.balance = initial_balance            # current balance
        self.transactions = []                    # list of transaction strings

    def deposit(self, amount):
        """
        Add money to the account if amount > 0.
        Records the transaction and prints a success message.
        Returns True on success, False otherwise.
        """
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount:,.2f}")
            print(f"Deposited ${amount:,.2f}. New balance: ${self.balance:,.2f}")
            return True
        print("Deposit amount must be greater than zero.")
        return False

    def withdraw(self, amount):
        """
        Subtract money from the account if 0 < amount <= balance.
        Records the transaction and prints the result.
        Returns True on success, False otherwise.
        """
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return False
        if amount > self.balance:
            print(f"Insufficient funds. Current balance: ${self.balance:,.2f}")
            return False

        self.balance -= amount
        self.transactions.append(f"Withdraw: -${amount:,.2f}")
        print(f"Withdrew ${amount:,.2f}. New balance: ${self.balance:,.2f}")
        return True

    def get_balance(self):
        """Return the current balance (no printing)."""
        return self.balance

    def get_transactions(self):
        """Print the transaction history in a readable format."""
        print(f"--- Transactions for Account {self.account_number} ({self.holder_name}) ---")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for i, transaction in enumerate(self.transactions, start=1):
                print(f"{i}. {transaction}")
        print(f"--- Balance: ${self.balance:,.2f} ---")

    def __str__(self):
        """Return a formatted string representation of the account."""
        return f"Account {self.account_number}: {self.holder_name} | Balance: ${self.balance:,.2f}"