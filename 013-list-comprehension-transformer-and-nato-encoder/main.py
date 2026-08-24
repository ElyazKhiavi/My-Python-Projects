"""
Project 13 – List Comprehension Transformer & NATO Encoder
-----------------------------------------------------------
This script demonstrates list comprehensions and dictionary comprehensions:
1. Replace negative numbers with 0.
2. Generate squares of even numbers from 1 to 15.
3. Build a NATO phonetic dictionary and encode a user's word.
"""

# ---------- Part 1: Negative to Zero ----------

def transform_negatives_to_zero(numbers):
    """
    Take a list of numbers and return a new list where negative numbers
    are replaced with 0; positive numbers and zero remain unchanged.
    Uses a conditional list comprehension.
    """
    return [num if num >= 0 else 0 for num in numbers]


# ---------- Part 2: Squares of Evens ----------

def squares_of_evens(start, end):
    """
    Return a list of squares of all even numbers in the inclusive range
    from start to end (inclusive of start, exclusive of end like range).
    Uses a list comprehension with a filter condition.
    """
    return [num**2 for num in range(start, end) if num % 2 == 0]


# ---------- Part 3: NATO Encoder ----------

# List of tuples: (letter, NATO code word)
nato_tuples = [
    ("A", "Alpha"), ("B", "Bravo"), ("C", "Charlie"), ("D", "Delta"),
    ("E", "Echo"), ("F", "Foxtrot"), ("G", "Golf"), ("H", "Hotel"),
    ("I", "India"), ("J", "Juliett"), ("K", "Kilo"), ("L", "Lima"),
    ("M", "Mike"), ("N", "November"), ("O", "Oscar"), ("P", "Papa"),
    ("Q", "Quebec"), ("R", "Romeo"), ("S", "Sierra"), ("T", "Tango"),
    ("U", "Uniform"), ("V", "Victor"), ("W", "Whiskey"), ("X", "X-ray"),
    ("Y", "Yankee"), ("Z", "Zulu")
]

def build_nato_dict(tuples):
    """Convert list of (letter, code) tuples into a dictionary via comprehension."""
    return {letter: code for letter, code in tuples}


def encode_word(word, nato_dict):
    """
    Convert a word into a list of NATO phonetic codes.
    Handles non-alphabetic characters by using a dash '-'.
    """
    # Uppercase the input to match dictionary keys
    word = word.upper()
    # For each character, if it's a letter in the dict, use its code; else '-'
    return [nato_dict.get(char, "-") for char in word]


def main():
    """Run all three demonstrations."""
    # Part 1
    print("--- Part 1: Negative to Zero ---")
    original_numbers = [1, -5, 12, -8, 0, 7]
    converted = transform_negatives_to_zero(original_numbers)
    print(f"Original: {original_numbers}")
    print(f"Converted: {converted}")

    # Part 2
    print("\n--- Part 2: Even Squares ---")
    squares = squares_of_evens(1, 16)   # range 1 to 15
    print(squares)

    # Part 3
    print("\n--- Part 3: NATO Encoder ---")
    nato_dict = build_nato_dict(nato_tuples)
    while True:
        word = input("Enter a word: ").strip()
        if word:
            break
        print("Input cannot be empty. Try again.")

    phonetic = encode_word(word, nato_dict)
    print(f"Phonetic: {phonetic}")


if __name__ == "__main__":
    main()