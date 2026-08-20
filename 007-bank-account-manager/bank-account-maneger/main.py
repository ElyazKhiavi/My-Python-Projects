# Bank Account Manager (OOP)

from Bank import Bank


def get_valid_number(text, integer=False):
    while True:
        try:
            if integer:
                number = int(input(text))
                if number > 0:
                    return number
                print("Please enter in a positive number")
            else:
                number = float(input(text))
                if number > 0:
                    return number
                print("Invalid amount. Must be positive.")
        except ValueError:
            print("Please enter in a valid number.")


def get_account_number_and_validate(the_bank, prompt_text="Enter account number: "):
    """enter in the bank object as the_bank
    enter in a prompt if the base version is not suitable, mostly applies to transfer"""
    account_number = get_valid_number(text=prompt_text, integer=True)
    the_account = the_bank.get_account(account_number)
    if the_account == None:
        print("Account not found.")
        return None
    else:
        return the_account


def show_menu():
    print("\n--- Bank Account Manager ---")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance")
    print("6. List accounts")
    print("7. Account transactions")
    print("8. Quit")
    choice = input("Choose an option: ").strip()
    print()
    return choice


def start_bank(the_bank):
    choice = show_menu()
    if choice == "1":  # create account
        name = input("Enter account holder name: ")
        deposit = get_valid_number("Enter initial deposit: ", False)
        the_bank.create_account(name, deposit)

    elif choice == "2":  # deposit money
        account = get_account_number_and_validate(the_bank)
        if account:
            deposit = get_valid_number("Enter deposit amount: ", False)
            account.deposit(deposit)

    elif choice == "3":  # withdraw
        account = get_account_number_and_validate(the_bank)
        if account:
            withdraw = get_valid_number("Enter withdrawal amount: ", False)
            account.withdraw(withdraw)

    elif choice == "4":  # transfer
        account1 = get_account_number_and_validate(
            the_bank=the_bank, prompt_text="Enter sender account number: "
        )
        if account1:
            account2 = get_account_number_and_validate(
                the_bank=the_bank, prompt_text="Enter receiver account number: "
            )
            if account2:
                if account1==account2:
                    print("Cannot transfer to the same account.")
                else:
                    transfer_amount = get_valid_number(
                        text="Enter transfer amount: ", integer=False
                    )
                    the_bank.transfer(
                        from_acc_num=account1.account_number, to_acc_num=account2.account_number, amount=transfer_amount
                    )

    elif choice == "5":  # check balance
        account = get_account_number_and_validate(the_bank)
        if account:
            account.get_balance()

    elif choice == "6":  # .list accounts
        the_bank.list_accounts()

    elif choice == "7":  # Account transactions
        account = get_account_number_and_validate(the_bank)
        if account:
            account.get_transactions()

    elif choice == "8":  # quit bank
        return "OFF"
    else:
        print("Invalid option! Try again.")
    return "ON"


def main():
    the_bank = Bank()
    state = "ON"
    while state != "OFF":
        state = start_bank(the_bank)


if __name__ == "__main__":
    main()
