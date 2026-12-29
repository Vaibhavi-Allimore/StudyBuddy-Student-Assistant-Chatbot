# 🎓 StudyBuddy – Student Assistant Chatbot

StudyBuddy is a Python-based student assistant chatbot designed to help students learn programming concepts, create study plans, and practice through quizzes.

## 🚀 Features

- 💬 **Smart Chatbot:** Ask questions about Python, Java, SQL, HTML, CSS, AI, DBMS and more.
- 🧠 **NLP-Based Question Matching:** Understands user questions using text processing and similarity matching.
- 🔄 **Conversation Memory:** Supports follow-up questions.
- 📚 **Study Planner:** Creates a daily study schedule based on subjects and available hours.
- 📝 **Interactive Quiz:** Tests students' knowledge with multiple-choice questions.
- 💾 **Chat History:** Stores previous questions using SQLite.
- 🎨 **User-Friendly Interface:** Simple blue-and-white design built with Streamlit.

## 🛠️ Technologies Used

- Python
- Streamlit
- NLTK
- Scikit-learn
- SQLite
- JSON

## 📁 Project Structure

```text
Student_Assistant_Chatbot/
│
├── app.py
├── chatbot/
│   ├── processor.py
│   ├── response.py
│   ├── study_planner.py
│   └── quiz.py
│
├── database/
│   └── db_manager.py
│
├── data/
│   ├── knowledge.json
│   └── quiz.json
│
├── assets/
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

2. Open the project folder:

```bash
cd Student_Assistant_Chatbot
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## 🎯 Project Objective

The main objective of StudyBuddy is to provide students with a simple learning assistant that combines chatbot-based learning, study planning, and interactive quizzes in one application.

## 👩‍💻 Developed By

**Vaibhavi Allimore**

BCA Student | Python | SQL | AI/ML Enthusiast