from studybuddy.chains import study_chain

topics = [
    {"level": "college", "topic": "Tokens in LLMs"},
    {"level": "college", "topic": "Temperature in LLMs"},
    {"level": "college", "topic": "Context Window in LLMs"}
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print("\nTopic:", topic["topic"])
    print("Revision Points:")
    print(result)
    print("----------------------")