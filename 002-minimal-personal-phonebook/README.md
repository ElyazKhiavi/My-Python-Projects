# Personal Phonebook

> ⏱️ **Time Spent Coding:** `40min`

## Core Concepts

- **Dictionaries**: Using key-value pairs to store data (`phone_book = {}`). Keys are names, values are numbers.
- **Dictionary Methods**: Using `.pop()` to safely remove items by key.
- **Enumerate**: Getting an index alongside items when looping: `for idx, (person, number) in enumerate(phone_book.items(), start=1)`.
- **Input Validation**: Using `.isdigit()` to ensure the user enters a numeric menu choice.

## Syntax & Examples

**Adding/Updating a dictionary:**

```python
phone_book[name] = number  # Overwrites if name exists, creates if it doesn't
```

**Deleting safely:**

```python
if name in phone_book:
    phone_book.pop(name)
```

## Review Points

- Data is lost when the program ends because it is stored in memory only. Future step: save to a `.txt` or `.json` file.
- Using inner `while True` loops for menu choices ensures the program doesn't crash if the user types a letter instead of a number.
