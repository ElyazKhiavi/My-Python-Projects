## Project 8 – Trivia Quiz Game (OOP)

from data import question_data
from quiz_brain import QuizBrain, Question


def main():
    print("Welcome to the Quiz!")
    question_bank = []
    for question in question_data:
        question_bank.append(Question(question["text"], question["answer"]))

    quiz_brain = QuizBrain(question_bank)

    while quiz_brain.still_has_questions():
        quiz_brain.next_question()

    print("\nYou've completed the quiz!")
    print(quiz_brain.get_final_score())
    print(quiz_brain.quiz_result())


if __name__ == "__main__":
    main()
