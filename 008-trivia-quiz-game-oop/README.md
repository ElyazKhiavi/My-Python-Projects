# Trivia Quiz Game (OOP)

> ⏱️ **Time Spent Coding:** `~1h`

## Core Concepts

- **Data-Model Separation**: Using a simple `Question` class to hold text and answer data, converting raw dictionaries into structured objects.
- **State Management**: Encapsulating the quiz's state (current question number, score, question list) inside the `QuizBrain` class rather than using global variables.
- **Input Loops**: Using a `while True` loop inside a method to enforce strict True/False validation before proceeding.
- **Modularization**: Separating data (`data.py`), class definitions (`quizBrain.py`), and execution flow (`main.py`).

## Solved Problems & Bugs

1. **Global State Pollution**:
   - _Problem_: Initial drafts created `question_bank` and `quiz_brain` at the module level, meaning they would execute immediately upon import.
   - _Solution_: Moved object instantiation and the welcome message inside the `main()` function to keep the module clean and encapsulated.
2. **Division by Zero on Empty Lists**:
   - _Problem_: Calculating the final percentage using `self.score / self.question_number` would crash if the question list was empty.
   - _Solution_: Added an early return guard in `quiz_result()` checking `if total_questions == 0`, and used `len(self.question_list)` for math instead of the counter.
3. **Redundant Dead Code**:
   - _Problem_: `next_question()` had an internal check for an empty list, but the main loop's `still_has_questions()` already prevented this from being called.
   - _Solution_: Removed the redundant check inside `next_question()` to keep the method focused on its single responsibility.

## Syntax & Examples

**Converting raw data to objects:**

```python
question_bank = []
for q in question_data:
    question_bank.append(Question(q["text"], q["answer"]))
```

**State-aware method calling:**

```python
while quiz_brain.still_has_questions():
    quiz_brain.next_question()
```
