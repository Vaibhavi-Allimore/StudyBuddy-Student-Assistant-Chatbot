import streamlit as st

from chatbot.response import get_response
from chatbot.study_planner import create_study_plan
from chatbot.quiz import load_quiz

from database.db_manager import (
    create_database,
    save_message,
    get_chat_history
)

# Initialize database
create_database()

# Website settings
st.set_page_config(
    page_title="StudyBuddy - Student Assistant",
    page_icon="🎓",
    layout="centered"
)


# -----------------------------------
# CUSTOM STUDYBUDDY DESIGN
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FC;
}

h1 {
    color: #244A7C !important;
    text-align: center;
    font-weight: bold;
}

h2, h3 {
    color: #315B8C !important;
}

p, label {
    color: #344054;
}

/* Welcome banner */
.welcome-banner {
    background: linear-gradient(135deg, #244A7C, #5688C7);
    padding: 30px 20px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 20px;
}

.welcome-banner h1,
.welcome-banner h3,
.welcome-banner p {
    color: white !important;
}

.welcome-banner h1 {
    margin-bottom: 8px;
}

.welcome-banner h3 {
    margin-bottom: 10px;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #315B8C !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 600 !important;
    transition: 0.2s ease;
}

.stButton > button p,
.stFormSubmitButton > button p {
    color: white !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #244A7C !important;
    color: white !important;
}

/* Suggested questions */
.stButton > button {
    min-height: 42px;
    font-size: 14px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Chat input form */
[data-testid="stForm"] {
    background-color: white;
    padding: 18px;
    border: 1px solid #DCE4EF;
    border-radius: 14px;
}

/* Text input */
div[data-baseweb="input"] input {
    background-color: white !important;
    color: #244A7C !important;
    border-radius: 8px;
}

div[data-baseweb="input"] input::placeholder {
    color: #7B8794 !important;
}

/* Radio options */
.stRadio label {
    color: #344054 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #315B8C;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# HOMEPAGE WELCOME BANNER
# -----------------------------------

st.markdown("""
<div class="welcome-banner">
    <h1>🎓 StudyBuddy</h1>
    <h3>Your Personal Student Assistant</h3>
    <p>Learn smarter, plan better and test your knowledge!</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Hello! 👋 Welcome to StudyBuddy. "
    "Choose a feature below to get started."
)


# -----------------------------------
# CREATE FOUR SEPARATE TABS
# -----------------------------------

chat_tab, planner_tab, quiz_tab, history_tab = st.tabs([
    "💬 Chatbot",
    "📚 Study Planner",
    "📝 Quiz",
    "🕘 Chat History"
])


# -----------------------------------
# INITIALIZE CURRENT CHAT SESSION
# -----------------------------------

# Start with an empty conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -----------------------------------
# TAB 1: CHATBOT
# -----------------------------------

with chat_tab:

    st.header("💬 StudyBuddy Chatbot")

    st.caption(
        "Your learning companion for programming, "
        "computers and technology."
    )

    # Keep suggested questions separate from the text input
    if "pending_question" not in st.session_state:
        st.session_state.pending_question = None

    # Suggested questions
    st.markdown("### 💡 Suggested questions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🐍 What is Python?", use_container_width=True):
            st.session_state.pending_question = "What is Python?"

        if st.button("🌐 What is HTML?", use_container_width=True):
            st.session_state.pending_question = "What is HTML?"

    with col2:

        if st.button("🗄️ What is DBMS?", use_container_width=True):
            st.session_state.pending_question = "What is DBMS?"

        if st.button("🤖 What is AI?", use_container_width=True):
            st.session_state.pending_question = "What is AI?"

    st.divider()

    # Conversation area
    st.markdown("### 💬 Conversation")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Text input uses a separate key from suggested questions
    with st.form("chat_form", clear_on_submit=True):

        user_question = st.text_input(
            "Ask StudyBuddy anything",
            placeholder="Type your question here...",
            key="chat_input_box"
        )

        send_button = st.form_submit_button(
            "➤ Send Message",
            use_container_width=True
        )

    # Decide which question should be processed
    question_to_process = None

    if st.session_state.pending_question is not None:
        question_to_process = st.session_state.pending_question
        st.session_state.pending_question = None

    elif send_button:
        question_to_process = user_question.strip()

    # Generate and save the answer
    if question_to_process:

        answer = get_response(
            question_to_process,
            st.session_state.chat_history
        )

        st.session_state.messages.append({
            "role": "user",
            "content": question_to_process
        })

        st.session_state.chat_history.append({
            "role": "user",
            "content": question_to_process
        })

        save_message("user", question_to_process)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

        save_message("assistant", answer)

        st.rerun()

    elif send_button:
        st.warning("Please enter a question!")


# -----------------------------------
# TAB 2: STUDY PLANNER
# -----------------------------------

with planner_tab:

    st.header("📚 Daily Study Planner")

    st.write(
        "Create a simple timetable "
        "for your daily studies."
    )

    with st.form("planner_form"):

        subjects_input = st.text_input(
            "Enter subjects separated by commas",
            placeholder="Python, SQL, AI/ML"
        )

        study_hours = st.number_input(
            "How many hours can you study today?",
            min_value=1,
            max_value=12,
            value=3
        )

        create_plan_button = st.form_submit_button(
            "Create My Study Plan"
        )

    if create_plan_button:

        subjects = [
            subject.strip()
            for subject in subjects_input.split(",")
            if subject.strip()
        ]

        if subjects:

            study_plan = create_study_plan(
                subjects,
                study_hours
            )

            st.success(study_plan)

        else:

            st.warning(
                "Please enter at least one subject!"
            )


# -----------------------------------
# TAB 3: STUDENT QUIZ
# -----------------------------------

with quiz_tab:

    st.header("📝 Test Your Knowledge")

    st.write(
        "Answer the questions and check your score!"
    )

    questions = load_quiz()

    # Initialize quiz state
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    if "quiz_attempt" not in st.session_state:
        st.session_state.quiz_attempt = 0

    # Display quiz questions
    for index, question in enumerate(questions):

        st.write(
            f"**Q{index + 1}. {question['question']}**"
        )

        selected_option = st.radio(
            "Choose your answer:",
            question["options"],
            key=f"quiz_question_{st.session_state.quiz_attempt}_{index}",
            disabled=st.session_state.quiz_submitted
        )

        st.session_state.quiz_answers[index] = selected_option

    # Submit quiz
    if not st.session_state.quiz_submitted:

        if st.button("Submit Quiz"):

            st.session_state.quiz_submitted = True
            st.rerun()

    # Display quiz result
    if st.session_state.quiz_submitted:

        score = 0

        for index, question in enumerate(questions):

            if (
                st.session_state.quiz_answers.get(index)
                == question["answer"]
            ):
                score += 1

        st.success(
            f"🎉 Your Score: {score}/{len(questions)}"
        )

        if score == len(questions):

            st.balloons()

            st.write(
                "Excellent! You got all answers correct! 🏆"
            )

        elif score >= 3:

            st.write(
                "Good job! Keep practising! 😊"
            )

        else:

            st.write(
                "Keep learning! You can improve your score! 💪"
            )

        # Try again button
        if st.button("Try Again"):

            st.session_state.quiz_submitted = False
            st.session_state.quiz_answers = {}
            st.session_state.quiz_attempt += 1

            st.rerun()


# -----------------------------------
# TAB 4: CHAT HISTORY
# -----------------------------------

with history_tab:

    st.header("🕘 Your Previous Questions")

    st.write(
        "Here you can view the questions "
        "you have previously asked StudyBuddy."
    )

    # Retrieve saved messages from database
    saved_messages = get_chat_history()

    # Extract only student questions
    previous_questions = [
        message
        for role, message in saved_messages
        if role == "user"
    ]

    if previous_questions:

        for index, question in enumerate(
            previous_questions,
            start=1
        ):

            st.markdown(
                f"**{index}.** {question}"
            )

    else:

        st.info(
            "No previous questions available yet."
        )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.markdown("""
<div class="footer">
    🎓 StudyBuddy | Learn • Plan • Practice
</div>
""", unsafe_allow_html=True)