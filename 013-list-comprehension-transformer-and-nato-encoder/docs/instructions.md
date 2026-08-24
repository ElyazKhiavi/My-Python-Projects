## Project 13 – List Comprehension Transformer & NATO Encoder (🟢 Easy)

**Based on Day 26 concepts: List comprehensions, dictionary comprehensions, sequence unpacking, `split()`.**

**Difficulty:** 🟢 Easy  
**Estimated Time:** 45m  
**Concepts:** Replacing standard `for` loops with list comprehensions, adding conditional logic (`if`/`else`) inside comprehensions, and dictionary comprehensions.

**Description:**  
This project has two parts. In Part 1, you will take pre-written, clunky `for` loops and rewrite them as clean, Pythonic one-liners using list comprehensions. In Part 2, you will build a mini NATO phonetic alphabet encoder using a dictionary comprehension to practice mapping sequences.

**Key Concepts to Practice:**
- Basic list comprehension: `[new_item for item in list]`
- Conditional list comprehension: `[item for item in list if condition]`
- `if/else` in comprehension: `[result_a if condition else result_b for item in list]`
- Dictionary comprehension: `{key: value for key in list}`

**Suggested File Structure:**
- `main.py` - Contains the `for` loops to be rewritten, the NATO dictionary, and the encoder logic.

**Acceptance Criteria:**
1. **Part 1: The Transformer:** Write a function that takes a list of numbers `[1, -5, 12, -8, 0, 7]`. Use a list comprehension to create a new list where negative numbers become `0` and positive numbers remain unchanged (e.g., `[1, 0, 12, 0, 0, 7]`).
2. **Part 2: Squares of Evens:** Given a range of numbers 1 to 15, use a list comprehension with an `if` filter to create a list of the squares of only the even numbers (e.g., `[4, 16, 36, 64, 100, 144, 196]`).
3. **Part 3: NATO Encoder:** Create a list of tuples representing letter-code pairs, e.g., `[("A", "Alpha"), ("B", "Bravo"), ("C", "Charlie")]`. 
4. Use a **dictionary comprehension** to convert this list of tuples into a dictionary mapping `{"A": "Alpha", "B": "Bravo", ...}`.
5. Ask the user for a word (e.g., "CAB"). Use a list comprehension and your dictionary to translate the word into a list of NATO phonetic codes. Print the list.

**Example Output:**
```text
--- Part 1: Negative to Zero ---
Original: [1, -5, 12, -8, 0, 7]
Converted: [1, 0, 12, 0, 0, 7]

--- Part 2: Even Squares ---
[4, 16, 36, 64, 100, 144, 196]

--- Part 3: NATO Encoder ---
Enter a word: CAB
Phonetic: ['Charlie', 'Alpha', 'Bravo']
```