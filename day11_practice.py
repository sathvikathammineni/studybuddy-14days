from studybuddy.rag import rag_chain

questions = [
    "What is a Large Language Model?",
    "How do LLMs work?",
    "What are common uses of LLMs?",
    "What are the basic data structures in Pandas?",
    "What are lists in Python used for?",
    "What is a transformer?",
    "What is quantum computing?"
]

for question in questions:
    print("\nQuestion:", question)
    answer = rag_chain.invoke(question)
    print("Answer:", answer)
    print("-" * 60)