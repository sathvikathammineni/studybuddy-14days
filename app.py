import streamlit as st

from langchain_core.messages import HumanMessage

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.write("Your friendly AI study assistant!")


# Initialize session state
if "history" not in st.session_state:
    st.session_state.history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# ---------------- SIDEBAR ----------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="Example: Python Loops"
)

if st.sidebar.button("Explain"):
    if topic.strip():
        with st.spinner("Preparing explanation..."):
            st.session_state.explanation = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })
            st.session_state.flashcards = None
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            st.session_state.flashcards = make_flashcards(topic)
            st.session_state.explanation = None
    else:
        st.sidebar.warning("Please enter a topic.")


# ---------------- EXPLANATION ----------------

if st.session_state.explanation:
    st.subheader("Topic Explanation")
    st.write(st.session_state.explanation)


# ---------------- FLASHCARDS ----------------

if st.session_state.flashcards:
    st.subheader("Your Flashcards")

    for index, card in enumerate(
        st.session_state.flashcards.cards, start=1
    ):
        with st.expander(f"Flashcard {index}: {card.question}"):
            st.write("**Answer:**", card.answer)


# ---------------- CHAT SECTION ----------------

st.subheader("Chat with StudyBuddy")

# Display previous messages
for message in st.session_state.history:
    if message.type == "human":
        with st.chat_message("user"):
            st.write(message.content)

    elif message.type == "ai":
        with st.chat_message("assistant"):
            st.write(message.content)


# Chat input
if prompt := st.chat_input("Ask me anything you are studying"):

    with st.chat_message("user"):
        st.write(prompt)

    with st.spinner("StudyBuddy is thinking..."):
        reply, updated_history = chat(
            st.session_state.history,
            prompt
        )

        st.session_state.history = updated_history

    with st.chat_message("assistant"):
        st.write(reply)