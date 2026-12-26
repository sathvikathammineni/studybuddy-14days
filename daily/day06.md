# Day 6 - Chat History and Memory

## What I learned
- LLMs are stateless and do not remember previous calls automatically.
- Chat history helps the LLM remember previous messages.
- System messages define the assistant's personality and behaviour.
- Longer conversation history uses more tokens.
- Trimming helps manage conversation history.

## What I built
Created a terminal-based StudyBuddy chatbot using LangChain.

Features:
- Maintains conversation history.
- Remembers user information during the conversation.
- Uses a friendly StudyBuddy personality.
- Keeps the system message and last four conversation turns.

## Testing
I told StudyBuddy my name and exam date.
After discussing Python loops and Machine Learning, I asked it to recall my details.

Result: StudyBuddy correctly remembered my name as Sathvika and my exam date as January 10.

## History trimming
Before trimming, the conversation history could continue growing.
After trimming, it keeps only:
- 1 system message
- Last 8 messages (4 conversation turns)

Total: Maximum 9 messages.

## Conclusion
I learned how conversation history helps LLMs maintain context and how trimming controls the history size.