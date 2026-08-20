# Password Strength Checker

> ⏱️ **Time Spent Coding:** `1h`

## Core Concepts

- **String Iteration**: Looping through a string character by character.
- **Boolean Flags**: Using `True`/`False` variables to track if a condition (like `has_upper`) was met during a loop.
- **List Lookups**: Checking if an item exists in a list using `in` (e.g., `char in alphabet`).
- **Fool-proofing**: Using `.strip()` and `.lower()` to handle accidental spaces and case differences in user input.

## Syntax & Examples

**Checking character types:**

```python
has_digit = False
for char in password:
    if char in numbers:  # 'numbers' is a list of string digits
        has_digit = True
```

**Building dynamic feedback:**

```python
suggestions = []
if not has_digit:
    suggestions.append("- Add digits")
```

## Review Points

- Currently, the script prints directly inside the function. A better design would `return` the score and suggestions list so the calling code can decide how to display them.
- `elif` vs `if`: Using `elif` ensures a character only counts for one category, though for this specific logic, plain `if` would yield the same result.
