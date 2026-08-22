# personal-diary-app

DIARY_FOLDER_NAME = "./diary/"


def display_menu():
    print("--- Personal Diary ---")
    print("1. Create New Entry")
    print("2. Read Entry")
    print("3. Append to Entry")
    print("4. Quit")


def get_choice():
    while True:
        ans = input("Choose an option: ")
        if ans in ["1", "2", "3", "4"]:
            return ans
        else:
            print("Invalid answer enter 1,2,3 or 4.")


def create_entry():
    exists, filename = check_file_name()
    # check if file exists break out
    if exists:
        print("A file with this name already exists")
        return False

    text = input("Enter your diary text: ")
    with open(f"{DIARY_FOLDER_NAME}{filename}", "w") as f:
        f.write(text)

    print(f"Entry '{filename}' created successfully.\n")
    return True


def read_entry():
    exists, filename = check_file_name()
    if not exists:
        return False

    with open(f"{DIARY_FOLDER_NAME}{filename}", "r") as f:
        content = f.read()
    print("\n--- Diary Contents ---")
    print(content)
    print("-----------------------\n")


def append_to_entry():
    exists, filename = check_file_name()
    if not exists:
        return False

    text = input("Enter text to add: ")
    with open(f"{DIARY_FOLDER_NAME}{filename}", "a") as f:
        # Comment:
        f.write(f"\n{text}")
    print(f"Text appended to '{filename}'.\n")
    return True


def check_file_name():
    filename = input("Enter filename: ").strip()
    try:
        with open(f"{DIARY_FOLDER_NAME}{filename}", "r") as f:
            f.read()
            return True, filename
    except FileNotFoundError:
        print("Error: Diary entry not found.\n")
        return False, filename


def run_diary():
    display_menu()
    choice = get_choice()
    if choice == "1":
        create_entry()
    elif choice == "2":
        read_entry()
    elif choice == "3":
        append_to_entry()
    elif choice == "4":
        print("Goodbye.")
        return False
    return True


def main():
    program_running = True
    while program_running:
        program_running = run_diary()


if __name__ == "__main__":
    main()
