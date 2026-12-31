
# Day 11 – RAG (Retrieval-Augmented Generation)

## Objective
Build a RAG system that answers questions using my study notes and identifies the sources.

## Tasks Completed

1. Created `studybuddy/rag.py`.
2. Connected the retriever, prompt, and language model.
3. Used Chroma vector database to retrieve relevant document chunks.
4. Added instructions to answer only from the provided context.
5. Added the response "I don't know from these notes." for unsupported questions.
6. Tested seven questions.
7. Added an "Ask my notes" feature to the Streamlit application.
8. Displayed answers and source filenames with page numbers.

## Test Results

### Questions answered from notes

1. What is a Large Language Model?
2. How do LLMs work?
3. What are common uses of LLMs?
4. What are the basic data structures in Pandas?
5. What are lists in Python used for?

### Questions not answered from notes

1. What is a transformer?
2. What is quantum computing?

For unsupported questions, StudyBuddy correctly responded:

"I don't know from these notes."

## Streamlit Update

Added the Ask my notes feature to the StudyBuddy application.

Users can enter questions about their study materials and view answers with source filenames and page numbers.

## Files Updated

- `studybuddy/rag.py`
- `studybuddy/kb.py`
- `app.py`
- `day11_practice.py`
- `daily/day11.md`

## Learning Outcome

Learned how Retrieval-Augmented Generation works, how to retrieve relevant information from documents, and how to build a question-answering feature using LangChain and Chroma.

**Day 11 completed.**
