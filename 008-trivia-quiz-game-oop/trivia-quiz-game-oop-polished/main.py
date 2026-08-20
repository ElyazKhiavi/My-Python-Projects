# main.py
# --------
# Entry point for the Trivia Quiz Game.
# Creates question bank from data, initialises QuizBrain, and runs the quiz.

from data import question_data
from quiz_brain import QuizBrain, Question


def main():
    """Set up the quiz and run it."""
    print("Welcome to the Quiz!")
    # Convert question_data (list of dicts) into Question objects
    question_bank = []
    for q in question_data:
        question_bank.append(Question(q["text"], q["answer"]))

    # Create the quiz brain with the question bank
    quiz_brain = QuizBrain(question_bank)

    # Main quiz loop
    while quiz_brain.still_has_questions():
        quiz_brain.next_question()

    # Quiz finished – show final score and rating
    print("\nYou've completed the quiz!")
    print(quiz_brain.get_final_score())
    print(quiz_brain.quiz_result())


if __name__ == "__main__":
    main()
