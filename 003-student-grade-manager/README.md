# Student Grade Manager

> ⏱️ **Time Spent Coding:** `45min`

## Core Concepts

- **Nested Data Structures**: Storing lists inside dictionaries (`grades = {"Alice": [85, 90]}`).
- **List Operations**: Using `.append()` to add new grades to a student's record.
- **Math Functions**: Using `sum()` and `len()` to calculate averages, and `round()` for formatting.

## Syntax & Examples

**Adding to a nested list:**

```python
if name in grades:
    grades[name].append(new_grade)
```

**Calculating an average safely:**

```python
student_grades = grades[name]
if student_grades:  # Check if list is non-empty
    average = round(sum(student_grades) / len(student_grades), 2)
```

## Review Points

- Fool-proofing logic: Checking if `grade_str.isdigit()` and if `0 <= grade <= 100` ensures the program doesn't crash on bad input.
- Edge case handling: If a student isn't found, the program prompts to create them first before falling through to grade entry.
