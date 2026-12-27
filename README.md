# StudyBuddy – 14 Days of AI Agents

# StudyBuddy – AI-Powered Learning Assistant

StudyBuddy is an AI-powered learning assistant designed to help students learn Data Science concepts, understand Python programming, explore Machine Learning algorithms, summarize study materials, and answer questions using learning documents.

Through this 14-day challenge, I will gradually build and improve StudyBuddy by exploring AI agents and their capabilities.

## Day 1 – Introduction to AI
- Learned the difference between AI agents and chatbots.
- Explored AI, ML, Deep Learning and Generative AI.
- Tested chatbot responses using the same question.
- Observed how incorrect assumptions can affect chatbot answers.

## Day 2 – First LLM Interaction
- Created a Python virtual environment.
- Connected to Groq using LangChain.
- Successfully sent my first message to an LLM.
- Tested three system messages: Patient Teacher, Strict Examiner and Cricket Friend.
- Compared LLM responses at temperature 0 and temperature 1.
- Created and tested `studybuddy/llm.py`.

## Technologies Used
- Python
- LangChain
- Groq API
- Git and GitHubgit add README.md

## Day 3 – Model Comparison and Selection

- Installed Ollama and downloaded the Llama 3.2 model.
- Compared three models: GPT-OSS 20B, GPT-OSS 120B and Llama 3.2.
- Tested the same prompts and measured response times.
- Learned the differences between cloud-based and locally running models.
- Updated `get_llm()` to support both Groq and Ollama.
- Successfully tested switching between both model providers.

Conclusion:Learned how to compare AI models based on speed and answer quality and successfully integrated cloud and local model switching into StudyBuddy.

## Application Screenshots

### StudyBuddy Chat
![StudyBuddy Chat](screenshots/studybuddy_chat.jpeg)

### Topic Explanation
![StudyBuddy Explanation](screenshots/studybuddy_explaination.jpeg)

### Flashcards
![StudyBuddy Flashcards](screenshots/studybuddy_flashcards.jpeg)