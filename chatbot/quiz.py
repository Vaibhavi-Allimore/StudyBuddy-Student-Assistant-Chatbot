import json
import os

def load_quiz():
    """Load quiz questions from the JSON file."""

    file_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "data",
        "quiz.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        quiz_data = json.load(file)

    return quiz_data["questions"]

def check_answer(question_index, selected_answer):
    """Check whether the selected answer is correct."""

    questions = load_quiz()

    correct_answer = questions[question_index]["answer"]

    return selected_answer == correct_answer