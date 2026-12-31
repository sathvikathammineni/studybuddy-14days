import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

models = {
    "Large Groq": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3,
        api_key=api_key
    ),
    "Second Groq": ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    api_key=api_key
),
    "Small Groq": ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3,
        api_key=api_key
    ),
    "Local Ollama": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

prompts = [
    "What is generative AI? Answer in one line.",
    "Explain machine learning in simple words.",
    "What is the difference between AI and ML? Answer briefly."
]

for name, model in models.items():
    print(f"\n--- {name} ---")

    for prompt in prompts:
        start = time.time()

        try:
            answer = model.invoke(prompt).content
            elapsed = time.time() - start

            print(f"\nQuestion: {prompt}")
            print(f"Time: {elapsed:.2f} seconds")
            print(f"Answer: {answer}")

        except Exception as e:
            print(f"\nError with {name}: {e}")
            break