# Bank Account Manager (OOP)

> ⏱️ **Time Spent Coding:** `~4h`

## Core Concepts

- **Classes and Objects**: Transitioning from dictionaries to structured objects (`BankAccount` and `Bank`) that hold both data (attributes) and behavior (methods).
- **Magic Methods**: Using `__init__` for object setup and `__str__` to define readable string representations of objects.
- **Composition**: The `Bank` class acts as a container, storing multiple `BankAccount` objects inside a dictionary and managing their interactions.
- **Separation of Concerns**: Separating UI/input validation (`main.py`) from business logic (`Bank.py`, `BankAccount.py`).

## Solved Problems & Bugs

1. **Methods Printing Instead of Returning**:
   - _Problem_: `get_balance` printed directly and returned the value, causing messy UI logic. `__str__` was printing instead of returning a string.
   - _Solution_: Refactored `get_balance` to purely return the float. Refactored `__str__` to `return` a formatted string. The calling code in `main.py` now handles all printing.
2. **Initial Deposit of $0**:
   - _Problem_: Input validation forced all numbers to be `> 0`, preventing account creation with $0.
   - _Solution_: Added an `allow_zero=False` parameter to the `get_valid_number` helper function to permit zero specifically for initial deposits.
3. **Unguarded Transfer Logic**:
   - _Problem_: `Bank.transfer` didn't check if sender and receiver were the same account, and failed silently on missing accounts or insufficient funds.
   - _Solution_: Added explicit guards in `transfer`: check if accounts exist, check if `from_acc_num == to_acc_num`, check if amount is positive, and check for sufficient funds. Printed specific error messages for each failure case.

## Syntax & Examples

**Defining `__str__` for readable object output:**

```python
def __str__(self):
    return f"Account {self.account_number}: {self.holder_name} | Balance: ${self.balance:,.2f}"
```

**Composition (One class managing another):**

```python
class Bank:
    def __init__(self):
        self.accounts = {}  # account_number -> BankAccount object

    def create_account(self, holder_name, initial_deposit=0.0):
        new_account = BankAccount(self.next_account_number, holder_name, initial_deposit)
        self.accounts[self.next_account_number] = new_account
```
