# Bank.py
# --------
# Manages a collection of BankAccount objects.

from bank_account import BankAccount


class Bank:
    """A simple bank that stores accounts and provides operations."""

    def __init__(self):
        self.accounts = {}  # account_number -> BankAccount
        self.next_account_number = 1001  # starting account number

    def create_account(self, holder_name, initial_deposit=0.0):
        """
        Create a new BankAccount, store it, and return the account object.
        Prints the new account number and balance.
        """
        # Ensure initial deposit is not negative (should not happen from menu)
        if initial_deposit < 0:
            print("Initial deposit cannot be negative. Setting to $0.00.")
            initial_deposit = 0.0

        account_number = self.next_account_number
        self.next_account_number += 1

        new_account = BankAccount(account_number, holder_name, initial_deposit)
        self.accounts[account_number] = new_account

        print(f"Account {account_number} created for {holder_name}.")
        print(f"Balance: ${initial_deposit:,.2f}")
        return new_account

    def get_account(self, account_number):
        """Return the BankAccount object if it exists, otherwise None."""
        return self.accounts.get(account_number)

    def list_accounts(self):
        """Print all accounts in a numbered list."""
        print("--- All Bank Accounts ---")
        if not self.accounts:
            print("No accounts yet.")
            return

        for index, (acc_num, account) in enumerate(self.accounts.items(), start=1):
            print(f"{index}. {account}")  # uses __str__

    def transfer(self, from_acc_num, to_acc_num, amount):
        """
        Move money from one account to another.
        Returns True on success, False on any error.
        Prints an appropriate message for every failure case.
        """
        # Check sender exists
        if from_acc_num not in self.accounts:
            print("Sender account not found.")
            return False

        # Check receiver exists
        if to_acc_num not in self.accounts:
            print("Receiver account not found.")
            return False

        # Cannot transfer to the same account
        if from_acc_num == to_acc_num:
            print("Cannot transfer to the same account.")
            return False

        # Amount must be positive
        if amount <= 0:
            print("Transfer amount must be positive.")
            return False

        sender = self.accounts[from_acc_num]
        receiver = self.accounts[to_acc_num]

        # Check sufficient funds
        if sender.balance < amount:
            print(
                f"Insufficient funds in account {from_acc_num}. Current balance: ${sender.balance:,.2f}"
            )
            return False

        # Perform the transfer
        sender.balance -= amount
        receiver.balance += amount

        sender.transactions.append(f"Transfer to {to_acc_num}: -${amount:,.2f}")
        receiver.transactions.append(f"Transfer from {from_acc_num}: +${amount:,.2f}")

        print(f"Transferred ${amount:,.2f} from {from_acc_num} to {to_acc_num}.")
        return True

    def __str__(self):
        """Return a simple description of the Bank object."""
        return f"Bank with {len(self.accounts)} account(s)."
