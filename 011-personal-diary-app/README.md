# Personal Diary App

> ⏱️ **Time Spent Coding:** `40m`

## Core Concepts
- **File I/O Modes**: Using `'w'` to create/overwrite, `'r'` to read, and `'a'` to append text to files.
- **Context Managers**: Utilizing `with open(...) as f:` to automatically handle opening and safely closing files, preventing resource leaks.
- **Exception Handling**: Catching `FileNotFoundError` using `try/except` blocks to gracefully handle missing diary entries instead of crashing the program.
- **Pure Python Constraints**: Adhering to strict constraints (no `os` module) by manually testing file existence through attempting to open files in read mode.

## Solved Problems & Bugs
1. **Preventing Silent Overwrites**:
   - *Problem*: Using `'w'` mode silently overwrites existing files. Also, `'a'` mode silently creates a file if it doesn't exist.
   - *Solution*: Created a custom `file_exists()` helper function that attempts to open a file in `'r'` mode inside a `try/except` block. Checked this before writing or appending to protect user data.
2. **Append Formatting**:
   - *Problem*: Appending text directly clumps it onto the same line as the previous text.
   - *Solution*: Prepended a newline character (`"\n" + text`) when writing in append mode to ensure new entries start on their own line.

## Syntax & Examples
**Safely checking if a file exists (without the `os` module):**
```python
def file_exists(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            pass
        return True
    except FileNotFoundError:
        return False
```

**Appending to a file safely:**
```python
with open(filename, "a", encoding="utf-8") as f:
    f.write("\n" + text)
```