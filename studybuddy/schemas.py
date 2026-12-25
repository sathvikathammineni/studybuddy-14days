
from pydantic import BaseModel, Field


# Model for one flashcard
class Flashcard(BaseModel):
    question: str = Field(
        description="A short study question"
    )
    answer: str = Field(
        description="A one-line answer"
    )


# Model for five flashcards
class FlashcardSet(BaseModel):
    topic: str = Field(
        description="The topic of the flashcards"
    )
    cards: list[Flashcard] = Field(
        description="Exactly five flashcards",
        min_length=5,
        max_length=5
    )


# Model for one quiz question
class QuizQuestion(BaseModel):
    question: str = Field(
        description="A multiple-choice question"
    )
    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(
        description="Index of the correct answer (0 to 3)",
        ge=0,
        le=3
    )


# Model for three quiz questions
class QuizSet(BaseModel):
    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions",
        min_length=3,
        max_length=3
    )
