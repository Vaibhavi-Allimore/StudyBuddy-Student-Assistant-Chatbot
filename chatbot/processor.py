import re

# Common English words to ignore
STOP_WORDS = {
    "what", "is", "a", "an", "the",
    "of", "for", "to", "in", "on",
    "and", "or", "are", "was", "were",
    "how", "does", "do", "can", "you",
    "me", "it", "this", "that", "with",
    "about", "explain", "tell"
}


def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Split sentence into words
    words = text.split()

    # Remove common words
    words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    return words