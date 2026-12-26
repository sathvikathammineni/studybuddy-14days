from studybuddy.chat import chat

history = []

print("StudyBuddy Chat")
print("Type 'quit' to exit.\n")

while True:
    user_text = input("You: ").strip()

    if user_text.lower() in {"quit", "exit"}:
        print("StudyBuddy: Goodbye!")
        break

    if not user_text:
        continue

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)
    print(f"[Messages in history: {len(history)}]\n")