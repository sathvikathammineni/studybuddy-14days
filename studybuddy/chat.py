from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly study helper for beginners. "
        "Explain topics in simple English. Encourage the learner. "
        "Give hints when the learner is practicing. "
        "At the end of explanations, ask one short question "
        "to check the learner's understanding."
    )
)


def chat(history, user_text):

    if not history:
        history = [SYSTEM_MESSAGE]

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep the system message and last four conversation turns
    history = [history[0]] + history[1:][-8:]

    return reply.content, history