# Project 7: Bank Account Manager (OOP)

**After Day 16 you will build this project.** It will force you to use classes, objects, methods, and attributes.

---

## 📌 Project Overview

Create a terminal‑based banking system using Object‑Oriented Programming.  
The program will have two main classes:

- `BankAccount` – represents a single account with a holder name, account number, and balance.
- `Bank` – manages a collection of accounts and provides operations like create, deposit, withdraw, transfer, and list.

All user interaction happens through a main menu. No file persistence is required.

---

## 🧱 Class Specifications

### 1. `BankAccount`

```python
class BankAccount:
    def __init__(self, account_number, holder_name, initial_balance=0.0):
        # store account_number (int), holder_name (str), balance (float)
        # also maintain a transaction history list (list of strings)
```

**Attributes:**
- `account_number` : `int` – unique, assigned by the `Bank` class.
- `holder_name` : `str` – owner’s name.
- `balance` : `float` – current balance, never negative (unless bug).
- `transactions` : `list[str]` – records every deposit/withdraw/transfer event.

**Methods:**
- `deposit(amount)` – if `amount > 0`, add to balance, append a string to transactions, return `True`. Otherwise print error and return `False`.
- `withdraw(amount)` – if `0 < amount <= balance`, subtract, append transaction, return `True`. Otherwise print error and return `False`.
- `get_balance()` – return `self.balance`.
- `get_transactions()` – print the transaction history in a readable format.
- `__str__()` – return a formatted string like `"Account 1001: Alice | Balance: $150.00"`.

**Important:** Use `self` inside all methods. No global variables.

---

### 2. `Bank`

```python
class Bank:
    def __init__(self):
        self.accounts = {}      # account_number -> BankAccount object
        self.next_account_number = 1001
```

**Attributes:**
- `accounts` : `dict[int, BankAccount]` – maps account numbers to objects.
- `next_account_number` : `int` – starting account number, increment after each creation.

**Methods:**
- `create_account(holder_name, initial_deposit=0.0)` – generate a unique account number, create a `BankAccount`, store in `accounts`, return the account object (or just the account number).
- `get_account(account_number)` – return the `BankAccount` object if exists, else `None`.
- `list_accounts()` – print all accounts (use `__str__` or a custom display).
- `transfer(from_acc_num, to_acc_num, amount)` – move money from one account to another.  
  *Check both accounts exist, amount > 0, and from account has enough balance.*  
  If successful, deduct from sender and add to receiver, append transactions to both, print success. Return `True` / `False`.

**Important:** `transfer` should call `withdraw` and `deposit`? If you call `withdraw` on sender, it will print an error if insufficient. You can either use those methods or implement directly. Simpler: implement direct logic with checks to avoid double messages, but calling methods is fine.

---

## 🖥️ Program Flow (Main Menu)

After starting, show a menu:

```
--- Bank Account Manager ---
1. Create account
2. Deposit
3. Withdraw
4. Transfer
5. Check balance
6. List accounts
7. Account transactions
8. Quit
Choose an option:
```

### Menu Option Details

1. **Create account**  
   - Ask for holder name (string).  
   - Ask for initial deposit (float, default 0).  
   - Create the account and print the new account number and balance.

2. **Deposit**  
   - Ask for account number.  
   - If account exists, ask for amount.  
   - Call `deposit`, then print new balance or error.

3. **Withdraw**  
   - Ask for account number.  
   - If account exists, ask for amount.  
   - Call `withdraw`, then print new balance or error.

4. **Transfer**  
   - Ask for sender account number, receiver account number, and amount.  
   - Call `transfer` and print appropriate result.

5. **Check balance**  
   - Ask for account number.  
   - Print account holder and balance.

6. **List accounts**  
   - Print all accounts. If none, print `"No accounts yet."`

7. **Account transactions**  
   - Ask for account number.  
   - Print transaction history.

8. **Quit**  
   - Print goodbye and exit loop.

---

## 🧪 Edge Cases to Handle

- Invalid menu choice → re‑prompt.
- Non‑numeric input for amounts/account numbers → keep asking.
- Negative or zero deposit/withdraw amounts → error.
- Withdraw amount greater than balance → error.
- Transfer to same account → error.
- Transfer with non‑existent sender/receiver → error.
- Creating account with empty name → ask again.
- Account with no transactions → print `"No transactions yet."`

---

## 📟 Sample Output

### Scenario 1: Create two accounts

```
--- Bank Account Manager ---
1. Create account
2. Deposit
3. Withdraw
4. Transfer
5. Check balance
6. List accounts
7. Account transactions
8. Quit
Choose an option: 1

Enter account holder name: Alice
Enter initial deposit: 100
Account 1001 created for Alice. Balance: $100.00

Choose an option: 1
Enter account holder name: Bob
Enter initial deposit: 50
Account 1002 created for Bob. Balance: $50.00

Choose an option: 6
--- All Accounts ---
Account 1001: Alice | Balance: $100.00
Account 1002: Bob | Balance: $50.00
```

### Scenario 2: Deposit and withdraw

```
Choose an option: 2
Enter account number: 1001
Enter deposit amount: 75.50
Deposited $75.50. New balance: $175.50

Choose an option: 3
Enter account number: 1001
Enter withdrawal amount: 200
Insufficient funds. Current balance: $175.50

Choose an option: 3
Enter account number: 1001
Enter withdrawal amount: 25
Withdrew $25.00. New balance: $150.50
```

### Scenario 3: Transfer

```
Choose an option: 4
Enter sender account number: 1001
Enter receiver account number: 1002
Enter transfer amount: 30
Transferred $30.00 from 1001 to 1002

Choose an option: 5
Enter account number: 1002
Account 1002: Bob | Balance: $80.00
```

### Scenario 4: Transaction history

```
Choose an option: 7
Enter account number: 1001
--- Transactions for Account 1001 (Alice) ---
1. Deposit: +$100.00
2. Deposit: +$75.50
3. Withdraw: -$25.00
4. Transfer to 1002: -$30.00
```

### Scenario 5: Error cases

```
Choose an option: 5
Enter account number: 9999
Account not found.

Choose an option: 2
Enter account number: 1001
Enter deposit amount: -10
Invalid amount. Must be positive.

Choose an option: 4
Enter sender account number: 1001
Enter receiver account number: 1001
Cannot transfer to the same account.
```

---

## 🛠️ Implementation Tips

- Use `if __name__ == "__main__":` to run the program.
- Put class definitions at the top, then menu logic in `main()`.
- Instantiate `bank = Bank()` once.
- Use `try/except` for float/int conversion (you can use the `get_valid_number` helper from previous projects).
- When printing currency, use `f"${value:.2f}"`.
- Keep methods short. Each should do one thing.
- For transaction history, append strings like:
  - `"Deposit: +$100.00"`  
  - `"Withdraw: -$25.00"`  
  - `"Transfer to 1002: -$30.00"`  
  - `"Transfer from 1001: +$30.00"`

---

## ✅ Evaluation Criteria

When I review your code, I will check:

1. `BankAccount` and `Bank` classes exist and are used correctly.
2. No global mutable state (except `bank` object inside main).
3. All menu options work.
4. Edge cases handled.
5. Code style: meaningful variable names, no dead code, proper indentation.
6. Transaction history implemented.
7. No use of dictionaries *instead of* objects for accounts (you must use objects, not nested dicts).

---

## 📤 What to Do Next

1. Watch Day 16 OOP lessons and build the coffee machine with classes.
2. Then come back to this specification.
3. Implement the Bank Account Manager from scratch.
4. Send me your code for grading.

Good luck! You’re building a strong foundation.