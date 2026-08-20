# Multi-Unit Converter

> ⏱️ **Time Spent Coding:** `1h 30m`

## Core Concepts

- **Functions with Outputs**: Writing functions that perform a calculation and `return` the result instead of printing directly.
- **Higher-Order Functions**: Passing functions as arguments to other functions (e.g., passing `celsius_to_fahrenheit` into `run_conversion`).
- **Try/Except Blocks**: Catching `ValueError` when converting strings to floats to prevent crashes on bad input.
- **Code Reusability**: Using a generic `run_conversion` helper to handle the flow for all 3 categories, eliminating repeated logic.

## Syntax & Examples

**Returning values:**

```python
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32
```

**Passing functions as arguments:**

```python
def run_conversion(unit1, unit2, func_1_to_2, func_2_to_1):
    result = func_1_to_2(value)  # Calling the passed function
```

**Input validation with try/except:**

```python
try:
    return float(user_input)
except ValueError:
    print("Invalid input. Please enter a valid number.")
```

## Review Points

- The `run_conversion` function acts as a wrapper, keeping the main menu clean and avoiding code duplication.
- Formatting outputs with `:.2f` ensures clean, readable results (e.g., `212.00` instead of `212.00000001`).
