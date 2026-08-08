# Password Strength Checker
# ------------------------------------------------------------
# This program asks the user for a password, then gives it a
# score out of 5 based on five criteria:
#   - length >= 8
#   - contains uppercase letter
#   - contains lowercase letter
#   - contains digit
#   - contains special character
# If the password misses any criterion, the program prints a
# helpful suggestion.
# ------------------------------------------------------------
alphabet = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
]
alphabet_upper = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H",
    "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
]

numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

special_characters = [
    "!",
    "@",
    "#",
    "$",
    "%",
    "^",
    "&",
    "*",
    "(",
    ")",
    "_",
    "+",
    "-",
    "=",
    "[",
    "]",
    "{",
    "}",
    "|",
    ";",
    ":",
    "'",
    '"',
    ",",
    ".",
    "<",
    ">",
    "?",
    "/",
    "~",
    "`",
]


def check_password_strength(password):
    """
    Evaluate the given password and print a score out of 5
    together with suggestions for improvement.

    Note for later learning:
    A better design would return the score and the list of
    suggestions so that the calling code decides how to display
    them. For now, printing directly is perfectly fine.
    """
    # Start with 0 and turn on flags as we find matching characters
    score = 0
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_enough_char = len(password) >= 8  # length check

    # Walk through every character once, setting the flags.
    # Using `elif` ensures each character only counts for one
    # category (though using plain `if` would also be okay here).
    for char in password:
        if char in alphabet_upper:
            has_upper = True
        elif char in alphabet:
            has_lower = True
        elif char in numbers:
            has_digit = True
        elif char in special_characters:
            has_special = True

    # Build the feedback list while incrementing the score
    suggestions = []

    if has_enough_char:
        score += 1
    else:
        suggestions.append("- Add at least 8 characters")

    if has_upper:
        score += 1
    else:
        suggestions.append("- Add uppercase letters")

    if has_lower:
        score += 1
    else:
        suggestions.append("- Add lowercase letters")

    if has_digit:
        score += 1
    else:
        suggestions.append("- Add digits")

    if has_special:
        score += 1
    else:
        suggestions.append("- Add special characters")

    # Display the result
    print(f"Score: {score}/5")
    if score == 5:
        print("Your password is strong!")
    else:
        print("Suggestions:")
        for suggestion in suggestions:
            print(suggestion)


def main():
    print("Password Strength Checker")
    while True:
        # Strip whitespace so that accidental spaces don't
        # affect the input (especially the 'quit' command).
        user_password = input("Enter a password (or 'quit' to exit): ").strip()

        # Fool‑proof: treat empty input as a prompt to try again
        if user_password == "":
            print("Please enter a password or type 'quit'.")
            continue

        if user_password.lower() == "quit":  # case‑insensitive exit
            print("Goodbye!")
            break

        check_password_strength(user_password)


# Run the main function
if __name__ == "__main__":
    main()
