# List Comprehension Transformer & NATO Encoder

> ⏱️ **Time Spent Coding:** `~51m`

## Core Concepts
- **List Comprehensions**: Replacing clunky `for` loops with Pythonic one-liners using `[expression for item in iterable]`.
- **Conditional Logic Placement**: 
  - Using `if/else` as an *expression* (before the `for`): `[A if condition else B for item in list]`.
  - Using `if` as a *filter* (after the iterable): `[item for item in list if condition]`.
- **Dictionary Comprehensions**: Building dictionaries on the fly from lists of tuples using `{key: value for key, value in iterable}`.
- **Safe Dictionary Lookups**: Using `dict.get(key, default)` inside a comprehension to handle non-alphabetic characters gracefully.

## Solved Problems & Bugs
1. **Placement of `if/else` in Comprehensions**:
   - *Problem*: Remembering whether the condition goes before or after the `for` statement.
   - *Solution*: Learned that if you are transforming the value (`if/else`), it goes *before* the `for` (e.g., `num if num >= 0 else 0`). If you are filtering items out entirely, it goes *after* the iterable (e.g., `if num % 2 == 0`).
2. **Handling Non-Alphabetic Characters in NATO Encoder**:
   - *Problem*: Using `dict[char]` would crash if the user input numbers, spaces, or symbols.
   - *Solution*: Used `nato_dict.get(char, "-")` inside the list comprehension to safely substitute unknown characters with a dash.

## Syntax & Examples
**`if/else` expression vs `if` filter:**
```python
# Transforming: if/else BEFORE the for
[num if num >= 0 else 0 for num in numbers]

# Filtering: if AFTER the iterable
[num**2 for num in range(1, 16) if num % 2 == 0]
```

**Dictionary comprehension with `get()`:**
```python
phonetic = [nato_dict.get(char, "-") for char in word]
```
