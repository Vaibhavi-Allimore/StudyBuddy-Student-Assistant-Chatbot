import json
import os

from chatbot.processor import clean_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_knowledge():
    """Load questions and answers from the knowledge base."""

    file_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "data",
        "knowledge.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        knowledge = json.load(file)

    return knowledge["questions"]


def find_best_match(user_question, questions):
    """Find the closest matching question."""

    cleaned_question = " ".join(clean_text(user_question))

    if not cleaned_question:
        return None

    all_questions = [
        " ".join(clean_text(item["question"]))
        for item in questions
    ]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        all_questions + [cleaned_question]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_match = similarity.argmax()
    best_score = similarity[0][best_match]

    if best_score >= 0.20:
        return questions[best_match]

    return None


def get_topic(chat_history):
    """Find the original topic from previous conversation."""

    follow_up_phrases = [
        "it",
        "this",
        "that",
        "tell me more",
        "explain more",
        "give me an example",
        "give an example",
        "example",
        "what is it used for",
        "how does it work"
    ]

    if not chat_history:
        return None

    for message in reversed(chat_history):

        if message["role"] == "user":

            question = message["content"].lower().strip()

            is_follow_up = any(
                phrase in question
                for phrase in follow_up_phrases
            )

            if not is_follow_up:
                return message["content"]

    return None


def get_response(user_question, chat_history=None):
    """Generate answers and understand follow-up questions."""

    questions = load_knowledge()

    if not user_question.strip():
        return "Please enter a question so I can help you! 😊"

    question = user_question.lower().strip()

    # Follow-up question detection
    example_phrases = [
        "give me an example",
        "give an example",
        "example"
    ]

    explain_phrases = [
        "explain more",
        "tell me more",
        "more details"
    ]

    follow_up_phrases = [
        "what is it used for",
        "what is this used for",
        "how does it work",
        "why is it used"
    ]

    topic = get_topic(chat_history)

    if topic:

        matched_topic = find_best_match(topic, questions)

        if matched_topic:

            topic_name = matched_topic["question"].lower()

            # Give an example
            if any(
                phrase in question
                for phrase in example_phrases
            ):

                examples = {
                    "python": "For example, Python can be used to create a calculator, a website or an AI chatbot.",
                    "html": "For example, HTML is used to create headings, paragraphs, images and links on a webpage.",
                    "css": "For example, CSS can change a webpage's background colour, font size and layout.",
                    "java": "For example, Java can be used to develop Android applications and desktop software.",
                    "sql": "For example, SQL can retrieve student names from a student database.",
                    "dbms": "For example, a college uses a DBMS to store and manage student records.",
                    "machine learning": "For example, a machine learning system can learn to identify spam emails.",
                    "artificial intelligence": "For example, a chatbot uses AI to understand questions and provide answers.",
                    "computer network": "For example, computers connected through Wi-Fi form a network.",
                    "cybersecurity": "For example, using strong passwords helps protect your online accounts.",
                    "cloud computing": "For example, Google Drive lets you store files online using cloud computing.",
                    "algorithm": "For example, a recipe is like an algorithm because it follows steps to complete a task.",
                    "database": "For example, a student database stores names, roll numbers and marks."
                }

                for key, example in examples.items():

                    if key in topic_name:
                        return example

                return (
                    "For example, " + matched_topic["answer"]
                    + " This concept is used in practical computer applications."
                )

            # Explain more
            if any(
                phrase in question
                for phrase in explain_phrases
            ):

                return (
                    matched_topic["answer"]
                    + "\n\nIn simple words, this concept helps "
                    "us understand and solve real-world problems "
                    "using computers and technology."
                )

            # Questions about usage or working
            if any(
                phrase in question
                for phrase in follow_up_phrases
            ):

                return matched_topic["answer"]

    # Normal question matching
    matched_question = find_best_match(
        user_question,
        questions
    )

    if matched_question:
        return matched_question["answer"]

    return (
        "I'm still learning! 😊 I couldn't find a suitable answer. "
        "Try asking in a different way."
    )