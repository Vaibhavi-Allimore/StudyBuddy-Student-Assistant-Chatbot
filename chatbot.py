import json
from pathlib import Path
from typing import TypedDict


class KnowledgeBase(TypedDict):
    subject_answers: dict[str, str]
    greeting_keywords: list[str]
    greeting_answer: str
    empty_question: str
    fallback: str


def load_knowledge_base() -> KnowledgeBase:
    """Read the chatbot's answers from the JSON file."""
    file_path = Path(__file__).parent / "data" / "knowledge.json"
    with file_path.open(encoding="utf-8") as knowledge_file:
        return json.load(knowledge_file)


def get_response(question: str, knowledge: KnowledgeBase) -> str:
    """Choose an answer by looking for a keyword in the question."""
    question = question.lower().strip()

    if not question:
        return knowledge["empty_question"]

    if question in knowledge["greeting_keywords"]:
        return knowledge["greeting_answer"]

    for keyword, answer in knowledge["subject_answers"].items():
        if keyword in question:
            return answer

    return knowledge["fallback"]


def main() -> None:
    knowledge = load_knowledge_base()
    print("StudyBuddy: Hello! I can answer a few basic subject questions.")
    print("Type 'exit' when you want to stop.")

    while True:
        question = input("You: ")
        if question.strip().lower() in {"exit", "quit"}:
            print("StudyBuddy: Bye! Good luck with your studies.")
            break

        print(f"StudyBuddy: {get_response(question, knowledge)}")


if __name__ == "__main__":
    main()
