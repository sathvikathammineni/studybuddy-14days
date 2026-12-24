from studybuddy.chains import study_chain

result = study_chain.invoke({
    "level": "college",
    "topic": "Tokens in Large Language Models (LLMs)"
})

print("REVISION POINTS:")
print(result)