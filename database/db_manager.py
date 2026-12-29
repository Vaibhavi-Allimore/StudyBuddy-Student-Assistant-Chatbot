import sqlite3
import os

# Database file location
DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "studybuddy.db"
)


def create_database():
    """Create the chat history table."""

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_message(role, message):
    """Save a chat message."""

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO chat_history (role, message) VALUES (?, ?)",
        (role, message)
    )

    connection.commit()
    connection.close()


def get_chat_history():
    """Retrieve saved chat messages."""

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute(
        "SELECT role, message FROM chat_history ORDER BY id"
    )

    messages = cursor.fetchall()

    connection.close()

    return messages