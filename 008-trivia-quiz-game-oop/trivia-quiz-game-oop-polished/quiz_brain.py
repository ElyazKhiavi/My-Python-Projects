# quizBrain.py
# -------------
# Contains the Question and QuizBrain classes for the trivia game.

class Question:
    """Represents a single trivia question with text and correct answer."""

    def __init__(self, text, answer):
        self.text = text      # question string
        self.answer = answer  # correct answer ("True" or "False")

    def __str__(self):
        """Return the question text (useful for debugging)."""
        return f"Question: {self.text} - Answer: {self.answer}"


class QuizBrain:
    """
    Manages the quiz flow:
    - tracks question number and score
    - asks questions, checks answers, and gives feedback
    - provides final score and rating
    """

    def __init__(self, question_list):
        self.question_number = 0    # index of next question (0‑based)
        self.score = 0              # number of correct answers
        self.question_list = question_list

    def still_has_questions(self):
        """Return True if there are still questions left to ask."""
        return self.question_number < len(self.question_list)

    def next_question(self):
        """
        Ask the next question, get user input, check answer, update score,
        and print feedback.
        """
        # Get current question using the current index
        current_question = self.question_list[self.question_number]

        # Increment question number BEFORE asking, so display starts at Q.1
        self.question_number += 1

        # Ask user for their answer (validates True/False)
        user_answer = self.ask_user(current_question.text)

        # Check if answer is correct
        if self.check_answer(user_answer, current_question.answer):
            print("You got it right!")
            self.score += 1
        else:
            print("That's wrong.")
            print(f"The correct answer was {current_question.answer}")

        # Show current running score
        print(f"Current score: {self.score}/{self.question_number}")

    def ask_user(self, text):
        """
        Prompt the user for a True/False answer.
        Keeps asking until a valid answer ('true' or 'false') is given.
        Returns the lowercase, stripped answer.
        """
        while True:
            answer = input(f"\nQ.{self.question_number}: {text} (True/False)? ").strip().lower()
            if answer in ["true", "false"]:
                return answer
            print("Please enter True or False.")

    def check_answer(self, user_answer, correct_answer):
        """
        Compare the user's answer with the correct answer.
        Both are already lowercase strings, so a simple equality works.
        Returns True if correct, False otherwise.
        """
        return user_answer == correct_answer.lower()

    def get_final_score(self):
        """Return a string with the final score."""
        return f"You got {self.score}/{len(self.question_list)} correct."

    def quiz_result(self):
        """
        Calculate the percentage and return a rating string.
        Uses len(self.question_list) for total questions to avoid
        relying on question_number (which could be zero if no questions).
        """
        total_questions = len(self.question_list)
        if total_questions == 0:
            return "No questions to rate."

        percentage = (self.score / total_questions) * 100

        if percentage >= 90:
            return "Excellent!"
        elif percentage >= 70:
            return "Good job!"
        elif percentage >= 50:
            return "Not bad."
        else:
            return "Keep practicing!"