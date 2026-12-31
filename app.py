
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, retriever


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

if "summary" not in st.session_state:
    st.session_state.summary = None


# ---------------- SIDEBAR ----------------

st.sidebar.title("Study Tools")

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="Example: Python Loops"
)


# Explain button
if st.sidebar.button("Explain"):
    if topic.strip():
        with st.spinner("Preparing explanation..."):
            st.session_state.explanation = study_chain.invoke({
                "topic": topic,
                "level": "beginner"
            })

            st.session_state.flashcards = None
            st.session_state.summary = None
    else:
        st.sidebar.warning("Please enter a topic.")


# Flashcards button
if st.sidebar.button("Flashcards"):
    if topic.strip():
        with st.spinner("Creating flashcards..."):
            st.session_state.flashcards = make_flashcards(topic)

            st.session_state.explanation = None
            st.session_state.summary = None
    else:
        st.sidebar.warning("Please enter a topic.")


# Summarise notes button
if st.sidebar.button("Summarise my notes"):
    with st.spinner("Loading and summarising your notes..."):
        try:
            documents = load_all("data")

            if documents:
                combined_text = "\n\n".join(
                    document.page_content
                    for document in documents
                )

                st.session_state.summary = summarise_chain.invoke({
                    "text": combined_text
                })

                st.session_state.explanation = None
                st.session_state.flashcards = None

            else:
                st.sidebar.warning(
                    "No PDF or text files found in data folder."
                )

        except Exception as e:
            st.error(f"Error while summarising notes: {e}")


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


# ---------------- SUMMARY ----------------

if st.session_state.summary:
    st.subheader("Your Notes Summary")
    st.write(st.session_state.summary)


# ---------------- DAY 11: ASK MY NOTES ----------------

st.subheader("Ask my notes")

question = st.text_input(
    "Ask a question from your study materials",
    placeholder="Example: What is a Large Language Model?"
)

if st.button("Get answer"):
    if question.strip():
        try:
            with st.spinner("Searching your notes..."):
                answer = rag_chain.invoke(question)
                source_docs = retriever.invoke(question)

            with st.expander("Answer and Sources", expanded=True):
                st.write("**Answer:**")
                st.write(answer)

                st.write("**Sources used:**")

                sources = set()

                for doc in source_docs:
                    source = doc.metadata.get(
                        "source", "Unknown"
                    )
                    page = doc.metadata.get(
                        "page", "Not available"
                    )

                    sources.add(f"{source} — Page {page}")

                for source in sorted(sources):
                    st.write(f"- {source}")

        except Exception as e:
            st.error(f"Error while searching notes: {e}")

    else:
        st.warning("Please enter a question.")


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
