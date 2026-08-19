## Project 8 – Trivia Quiz Game (OOP)

**Based on Day 17 concepts: classes, objects, attributes, methods, instance variables.**

### 📌 Overview

Build a quiz game that asks the player a series of true/false or multiple‑choice questions. The game reads questions from a data structure (you define a list of dictionaries or use a `Question` class directly). The program will:

- Create question objects from data.
- Use a `QuizBrain` class to manage the quiz flow: keep track of question number, score, and ask questions.
- Allow the player to answer and get immediate feedback.
- At the end, show the final score and a rating.

No external files needed – define questions in code.

---

### 🧱 Class Specifications

#### 1. `Question`

```python
class Question:
    def __init__(self, text, answer):
        self.text = text          # string: the question text
        self.answer = answer      # string: "True" or "False" (or the correct choice)
```

**Methods:**
- `__str__()` – return the question text (optional, but helpful).

#### 2. `QuizBrain`

```python
class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0       # current question index (0-based)
        self.score = 0                 # number of correct answers
        self.question_list = question_list
```

**Methods:**
- `still_has_questions()` – return `True` if there are more questions, else `False`.
- `next_question()` – get the current question, increment question_number, ask user for answer, check it, update score, print feedback.
- `check_answer(user_answer, correct_answer)` – compare (case‑insensitive, strip whitespace) and return `True`/`False`.
- `get_final_score()` – return a string with final results (e.g., `"You got 7/10 correct."`).

---

### 🧾 Data (Question List)

Create a list of at least 10 questions in this format:

```python
question_data = [
    {"text": "A slug's blood is green.", "answer": "True"},
    {"text": "The loudest animal is the African Elephant.", "answer": "False"},
    {"text": "Approximately one quarter of human bones are in the feet.", "answer": "True"},
    # ... add more
]
```

Then convert to `Question` objects:

```python
question_bank = []
for q in question_data:
    question_bank.append(Question(q["text"], q["answer"]))
```

---

### 🖥️ Program Flow

1. Print a welcome message.
2. Create `question_bank` from data.
3. Create `quiz_brain = QuizBrain(question_bank)`.
4. While `quiz_brain.still_has_questions()`:
   - Ask the next question: display `"Q.{n}: {text} (True/False)? "`.
   - Get user input, validate it's one of `True`, `False` (case‑insensitive). If invalid, keep asking.
   - Check answer and print `"You got it right!"` or `"That's wrong."` and show correct answer.
   - Print current score: `"Current score: {score}/{question_number}"`.
5. After loop, print final score and a rating:
   - 90%+ → "Excellent!"
   - 70‑89% → "Good job!"
   - 50‑69% → "Not bad."
   - <50% → "Keep practicing!"

---

### 🧪 Edge Cases

- User enters `"true"`, `" TRUE "`, `"T"`? Strictly accept only `"true"` or `"false"` (case‑insensitive, stripped). If they enter something else, re‑prompt.
- Empty question list (shouldn't happen, but you can handle by printing `"No questions available."` and exiting).

---

### 📟 Sample Output

```
Welcome to the Quiz!

Q.1: A slug's blood is green. (True/False)? true
You got it right!
Current score: 1/1

Q.2: The loudest animal is the African Elephant. (True/False)? false
You got it right!
Current score: 2/2

Q.3: Approximately one quarter of human bones are in the feet. (True/False)? true
You got it right!
Current score: 3/3

...

You've completed the quiz!
Your final score was: 8/10
Good job!
```

---

### ✅ Evaluation Criteria

- `Question` and `QuizBrain` classes exist and are used.
- No global variables except `question_data` and objects in main.
- Input validation works.
- Score tracking accurate.
- Clear output.

---
