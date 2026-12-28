
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Day 5 imports
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()


# ---------------- DAY 4 CODE ----------------

# Prompt template for explaining topics
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

# Create explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()

# Prompt template for generating revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)

# Create the two-step study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# ---------------- DAY 5 CODE ----------------

# Generate five structured flashcards
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly five beginner-friendly flashcards about {topic}. "
        "Give each card a short question and a one-line answer."
    )

    return result


# Generate three structured quiz questions
def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly three beginner-friendly multiple-choice "
        f"questions about {topic}. Each question must have exactly "
        "four options. Set correct_index to the index of the correct "
        "answer, starting from 0."
    )

    # Validate the generated questions
    for question in result.questions:
        if len(question.options) != 4:
            raise ValueError("Each question must have exactly four options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Correct index must be between 0 and 3.")

    return result


# ---------------- DAY 8 CODE ----------------

# Prompt for summarising study notes
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise these study notes for a beginner "
    "using clear and simple bullet points:\n\n{text}"
)

# Create summarisation chain
summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)
