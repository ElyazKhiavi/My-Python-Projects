# main.py
# --------
# Menu-driven interface for the Bank Account Manager.

from Bank import Bank


def get_valid_number(prompt, integer=False, allow_zero=False):
    """
    Keep asking until the user enters a valid number.
    - integer=True → only whole numbers.
    - allow_zero=True → zero is accepted (for initial deposit).
    Always requires the number to be > 0 if allow_zero is False.
    """
    while True:
        user_input = input(prompt).strip()
        try:
            if integer:
                number = int(user_input)
            else:
                number = float(user_input)

            if allow_zero and number == 0:
                return number
            if number > 0:
                return number

            # If we reach here, the number was invalid
            if allow_zero:
                print("Please enter a non-negative number.")
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_account_number_and_validate(the_bank, prompt_text="Enter account number: "):
    """
    Ask for an account number, validate it exists, and return the BankAccount.
    Returns None if the account is not found.
    """
    account_number = get_valid_number(prompt_text, integer=True)
    account = the_bank.get_account(account_number)
    if account is None:
        print("Account not found.")
        return None
    return account


def show_menu():
    """Display the main menu and return the user's choice as a string."""
    print("\n--- Bank Account Manager ---")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance")
    print("6. List accounts")
    print("7. Account transactions")
    print("8. Quit")
    return input("Choose an option: ").strip()


def start_bank(the_bank):
    """Handle one menu interaction. Returns 'ON' to continue, 'OFF' to quit."""
    choice = show_menu()

    if choice == "1":  # Create account
        # Validate name is not empty
        while True:
            name = input("Enter account holder name: ").strip()
            if name:
                break
            print("Name cannot be empty. Please try again.")

        # Initial deposit may be zero
        deposit = get_valid_number("Enter initial deposit: ", allow_zero=True)
        the_bank.create_account(name, deposit)

    elif choice == "2":  # Deposit
        account = get_account_number_and_validate(the_bank)
        if account:
            amount = get_valid_number("Enter deposit amount: ")
            account.deposit(amount)

    elif choice == "3":  # Withdraw
        account = get_account_number_and_validate(the_bank)
        if account:
            amount = get_valid_number("Enter withdrawal amount: ")
            account.withdraw(amount)

    elif choice == "4":  # Transfer
        sender = get_account_number_and_validate(
            the_bank, "Enter sender account number: "
        )
        if sender:
            receiver = get_account_number_and_validate(
                the_bank, "Enter receiver account number: "
            )
            if receiver:
                # The Bank.transfer method now also checks same-account and amount
                amount = get_valid_number("Enter transfer amount: ")
                the_bank.transfer(
                    sender.account_number, receiver.account_number, amount
                )

    elif choice == "5":  # Check balance
        account = get_account_number_and_validate(the_bank)
        if account:
            # get_balance returns the balance; we print it here
            balance = account.get_balance()
            print(
                f"Account {account.account_number}: {account.holder_name} | Balance: ${balance:,.2f}"
            )

    elif choice == "6":  # List accounts
        the_bank.list_accounts()

    elif choice == "7":  # Account transactions
        account = get_account_number_and_validate(the_bank)
        if account:
            account.get_transactions()

    elif choice == "8":  # Quit
        return "OFF"

    else:
        print("Invalid option. Please enter a number from 1 to 8.")

    return "ON"


def main():
    """Create the bank and run the menu loop until the user quits."""
    bank = Bank()
    state = "ON"
    while state != "OFF":
        state = start_bank(bank)
    print("Goodbye!")


if __name__ == "__main__":
    main()
