# Project 11 – Personal Diary App (🟢 Easy)

**Based on Day 24 concepts: File handling (`open`, `read`, `write`, `append`), context managers (`with`), `try/except` blocks.**

**Difficulty:** 🟢 Easy  
**Estimated Time:** 45m – 1h  
**Concepts:** Reading, writing, and appending to text files, handling `FileNotFoundError` using `try/except`.

**Description:**  
A terminal-based diary application. The user can write a new entry (which creates or overwrites a file), read an existing diary entry, or append more thoughts to an existing entry. You will use `try/except` to gracefully handle cases where a user tries to read or append to a file that doesn't exist yet.

**Key Concepts to Practice:**
- Using `with open(filename, mode) as file:` to safely handle files.
- Writing mode (`'w'`) to create/overwrite.
- Append mode (`'a'`) to add text without erasing.
- Reading mode (`'r'`) to print file contents.
- Catching `FileNotFoundError` when attempting to read a missing file.

**Suggested File Structure:**
- `main.py` - Contains the menu loop and file operation logic.

**Acceptance Criteria:**
1. **Menu Loop:** Display options: 1. Create New Entry, 2. Read Entry, 3. Append to Entry, 4. Quit.
2. **Create New Entry:** Ask for a filename (e.g., `day1.txt`). Ask for diary text. Open in `'w'` mode and write the text. Print a success message.
3. **Read Entry:** Ask for a filename. Use a `try/except` block to attempt opening in `'r'` mode. If successful, read and print the contents. If a `FileNotFoundError` occurs, print "Error: Diary entry not found."
4. **Append to Entry:** Ask for a filename. Ask for text to add. Use a `try/except` block to open in `'a'` mode. *(Note: `'a'` mode usually creates the file if it doesn't exist, but for practice, require the file to exist first. If `FileNotFoundError` occurs, print an error. Otherwise, write the new text with a newline `\n` in front of it).*
5. **No external modules:** Only use built-in Python functions. No `os` module allowed.

**Example Output:**
```text
--- Personal Diary ---
1. Create New Entry
2. Read Entry
3. Append to Entry
4. Quit
Choose an option: 1

Enter filename: day1.txt
Enter your diary text: Today I started learning file I/O in Python!
Entry 'day1.txt' created successfully.

Choose an option: 3
Enter filename: day1.txt
Enter text to add: It's actually really fun!
Text appended to 'day1.txt'.

Choose an option: 2
Enter filename: day1.txt
--- Diary Contents ---
Today I started learning file I/O in Python!
It's actually really fun!
------------------------

Choose an option: 2
Enter filename: missing.txt
Error: Diary entry not found.

Choose an option: 4
Goodbye!
```