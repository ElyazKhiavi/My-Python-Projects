import uuid
from bank_account import BankAccount


class Bank:
    """manages a collection of accounts and provides operations like create, deposit, withdraw, transfer, and list."""

    def __init__(self):
        self.accounts = {}
        # dict[int, BankAccount] – maps account numbers to objects.
        self.next_account_number = 1001
        # int – starting account number, increment after each creation.

    def create_account(self, holder_name, initial_deposit=0.0):
        """generate a unique account number, create a BankAccount, store in accounts, return the account object (or just the account number)."""
        account_number = self.next_account_number
        self.next_account_number += 1
        new_account = BankAccount(account_number, holder_name, initial_deposit)
        self.accounts[account_number] = new_account
        print(f"Account {account_number} created for {holder_name}.")
        print(f"Balance: ${initial_deposit:,.2f}")
        return new_account

    def get_account(self, account_number):
        """return the BankAccount object if exists, else None."""
        if account_number in self.accounts:
            return self.accounts[account_number]
        return None

    def list_accounts(self):
        """print all accounts (use __str__ or a custom display)."""
        print("--- All the Bank Account ---")
        if self.accounts:
            i = 0
            for account_number in self.accounts:
                account = self.accounts[account_number]
                i += 1
                print(
                    f"{i}. Account {account_number}: {account.holder_name.title()} | Balance: ${account.balance:,.2f}"
                )
        else:
            print("There are no active accounts yet!")

    def transfer(self, from_acc_num, to_acc_num, amount):
        """Check both accounts exist, amount > 0, and from account has enough balance.
        If successful, deduct from sender and add to receiver, append transactions to both, print success. Return True / False.
        """
        if from_acc_num in self.accounts and to_acc_num in self.accounts:
            sender = self.accounts[from_acc_num]
            receiver = self.accounts[to_acc_num]
            if amount <= sender.get_balance():
                sender.balance -= amount
                sender.transactions.append(f"Transfer to {to_acc_num}: -${amount:,.2f}")
                receiver.balance += amount
                receiver.transactions.append(
                    f"Transferred from {from_acc_num}: +${amount:,.2f}"
                )
                print(f"Transferred ${amount:,.2f} from {from_acc_num} to {to_acc_num}")
                return True
            else:
                return False
        else:
            return False

    def __str__(self):
        return "Bank Object? It creates accounts and manages them!"


# bank = Bank()
# bank.create_account("sam", 100)
# bank.create_account("sara", 250)
# bank.create_account("xar", 120)

# print(bank.accounts)
# bank.list_accounts()
