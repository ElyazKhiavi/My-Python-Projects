# Personal Diary App
# -------------------
# A simple terminal diary using only built-in file handling.
# Files are stored in the current directory.
# No external modules are used (no os, no pathlib).
#
# Modes:
#   'r' - read (raises FileNotFoundError if missing)
#   'w' - write (creates/overwrites)
#   'a' - append (creates if missing, but we require existence)

def display_menu():
    """Show the main menu."""
    print("\n--- Personal Diary ---")
    print("1. Create New Entry")
    print("2. Read Entry")
    print("3. Append to Entry")
    print("4. Quit")


def get_choice():
    """Return a valid menu choice (1-4)."""
    while True:
        ans = input("Choose an option: ").strip()
        if ans in ["1", "2", "3", "4"]:
            return ans
        print("Invalid answer. Please enter 1, 2, 3, or 4.")


def get_filename():
    """
    Ask user for a filename.
    - Strip whitespace.
    - Reject empty names.
    Returns the valid filename.
    """
    while True:
        filename = input("Enter filename: ").strip()
        if filename:
            return filename
        print("Filename cannot be empty.")


def file_exists(filename):
    """
    Return True if the file can be opened for reading (i.e., it exists).
    This uses a try/except FileNotFoundError.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            # We don't need to read anything, just check it opens.
            pass
        return True
    except FileNotFoundError:
        return False


def create_entry():
    """Create a new diary entry. Refuses to overwrite an existing file."""
    filename = get_filename()

    # Check if file already exists – we don't want to overwrite without warning.
    if file_exists(filename):
        print("A file with this name already exists.")
        return

    text = input("Enter your diary text: ")
    # 'w' mode creates the file (or overwrites, but we already checked).
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Entry '{filename}' created successfully.\n")


def read_entry():
    """Read and display an existing diary entry."""
    filename = get_filename()

    if not file_exists(filename):
        print("Error: Diary entry not found.\n")
        return

    with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
    print("\n--- Diary Contents ---")
    print(content)
    print("----------------------\n")


def append_to_entry():
    """Append text to an existing diary entry."""
    filename = get_filename()

    # First ensure the file exists (since we don't want 'a' to create it).
    if not file_exists(filename):
        print("Error: Diary entry not found.\n")
        return

    text = input("Enter text to add: ")
    # 'a' mode appends to the end.
    with open(filename, "a", encoding="utf-8") as f:
        f.write("\n" + text)   # newline before the new text

    print(f"Text appended to '{filename}'.\n")


def run_diary():
    """Show menu, handle one choice, return False if user wants to quit."""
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
    """Main program loop."""
    running = True
    while running:
        running = run_diary()


if __name__ == "__main__":
    main()