# Quiz Brain


class Question:
    def __init__(self, text, answer):
        self.text = text  # string: the question text
        self.answer = answer  # string: "True" or "False" (or the correct choice)

    def __str__(self):
        return f"Question:{self.text} - Answer: {self.answer}"


class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0  # current question index (0-based)
        self.score = 0  # number of correct answers
        self.question_list = question_list

    def still_has_questions(self):
        return self.question_number != len(self.question_list)

    def next_question(self):
        """next_question() – get the current question, increment question_number, ask user for answer, check it, update score, print feedback."""
        if len(self.question_list) == 0:
            print("No questions available.")
            return False
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = self.ask_user(current_question.text)
        if self.check_answer(user_answer, current_question.answer):
            print("You got it right!")
            self.score += 1
        else:
            print("That's wrong.")
            print(f"The correct answer was {current_question.answer}")
        print(f"Current score: {self.score}/{self.question_number}")

    def ask_user(self, text):
        """clean the user input and compare it to the possible answers if otherwise prompt them for answer again until they provide either true or false"""
        while True:
            answer = (
                input(f"\nQ.{self.question_number}: {text} (True/False)? ")
                .strip()
                .lower()
            )
            if answer in ["true", "false"]:
                return answer
            else:
                print("Please enter True or False.")

    def check_answer(self, user_answer, correct_answer):
        """compare (case‑insensitive, strip whitespace) and return True/False."""
        return user_answer == correct_answer.lower()

    def get_final_score(self):
        """return a string with final results (e.g., "You got 7/10 correct.")."""
        return f"You got {self.score}/{len(self.question_list)} correct."

    def quiz_result(self):
        if self.question_number == 0:
            return "Zero division check!"
        total_questions = self.question_number
        correct_answers = self.score
        per_score = round(correct_answers / total_questions, 2) * 100

        if per_score >= 90:
            return "Excellent!"
        elif per_score >= 70:
            return "Good job!"
        elif per_score >= 50:
            return "Not bad."
        else:
            return "Keep practicing!"
