
### 🔹 Project 2: Quiz Master

- Create 5 question functions, each returns `True` for correct answer, `False` otherwise.
- Store functions in a list: `questions = [q1, q2, q3, q4, q5]`.
- Loop through list, call each function, update score, print correct/wrong.
- After all, print score and a rating (5/5 = Perfect, etc.).
- (Optional) Shuffle list using `random.shuffle(questions)`.

Create a quiz game where each question is a function that returns `True` if the answer is correct, else `False`. Track the score.

**Requirements:**

- Define at least 5 question functions, each with no arguments, returning `True`/`False`. E.g., `def question_1():` – asks user, compares answer.
- The main loop calls each function in order, increments score if return is `True`, and prints “Correct!” or “Wrong!”.
- After all questions, display final score and a rating (e.g., 5/5 → “Perfect!”, 4/5 → “Great!”, etc.).
- Optional: shuffle the order of questions (you know `random.shuffle` or just pick from a list randomly).
- Use a list of function references: `questions = [question_1, question_2, ...]` and loop through it – this will show you how functions can be stored and called dynamically, just like in the dictionary method you discussed.

**Example:**

```
Question 1: What is 2 + 2? 4
Correct!
Question 2: Capital of France? Paris
Correct!
...
You scored 4/5. Great job!
```

Understood. I apologize for the unnecessary verbosity. Here is the direct feedback you asked for.
