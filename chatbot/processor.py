
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK resources
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("punkt_tab")


def clean_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    # Split sentence into words
    words = word_tokenize(text)

    # Remove common words
    stop_words = set(stopwords.words("english"))
    words = [word for word in words if word not in stop_words]

    return words
