# Personal Phonebook
# ------------------------------------------------------------
# A terminal‑based program that stores names and phone numbers
# in a dictionary. It offers a menu with five actions.
# The data is lost when the program ends (no file storage).
# ------------------------------------------------------------

# The main dictionary: keys = contact names, values = phone numbers
phone_book = {}


def add_contact():
    """Prompt for a name and number. If the name exists, ask whether to overwrite."""
    while True:
        name = input("Enter name: ").strip()
        # Fool‑proof: don't allow empty names
        if not name:
            print("Name cannot be empty. Please try again.")
            continue

        number = input("Enter number: ").strip()
        if not number:
            print("Number cannot be empty. Please try again.")
            continue

        # If the contact already exists, confirm overwrite
        if name in phone_book:
            overwrite = input(
                f"Do you want to overwrite the {name}'s number? y/n: "
            ).strip().lower()
            if overwrite == "y":
                phone_book[name] = number
                print("Contact updated successfully!")
                break
            else:
                print("Okay, fill in the information again.")
                # Continue the loop to re‑enter both name and number
                continue
        else:
            # New contact
            phone_book[name] = number
            print("Contact added successfully!")
            break


def lookup():
    """Ask for a name and display the associated phone number."""
    name = input("Enter name: ").strip()
    if name in phone_book:
        print(f"{name}: {phone_book[name]}")
    else:
        print("Contact not found.")


def delete_contact():
    """Remove a contact by name, if it exists."""
    name = input("Enter name: ").strip()
    if name in phone_book:
        # .pop() removes the key and returns its value, but we don't need the value.
        phone_book.pop(name)
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")


def list_all():
    """Print all contacts with a numbered list."""
    if phone_book:
        print(" --- Phonebook Contacts ---")
        # Using enumerate to get a number automatically
        for idx, (person, number) in enumerate(phone_book.items(), start=1):
            print(f" - {idx} - {person}: {number}")
    else:
        print("Phonebook is empty!")


# ---------- Main program loop ----------
while True:
    # Inner loop: keep asking until a valid numeric choice is entered
    while True:
        answer = input("""
Phonebook ☎️
- 1. Add contact
- 2. Look up
- 3. List all
- 4. Delete
- 5. Quit
==> Choose: """).strip()

        # Check that the input consists only of digits
        if answer.isdigit():
            answer = int(answer)
            break
        else:
            print("Please enter a digit (1-5).")

    # Dispatch to the appropriate function
    if answer == 1:
        add_contact()
    elif answer == 2:
        lookup()
    elif answer == 3:
        list_all()
    elif answer == 4:
        delete_contact()
    elif answer == 5:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")