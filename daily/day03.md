# Day 3 – Model Comparison and Selection

## Objective
Compare cloud-based Groq models with a locally running Ollama model and learn how to switch between model providers using LangChain.

## Tasks Completed
1. Installed Ollama and downloaded the Llama 3.2 model.
2. Installed the LangChain Ollama integration.
3. Compared three models using the same three prompts.
4. Measured response time and evaluated answer quality.
5. Updated `get_llm()` to support both Groq and Ollama.
6. Tested both providers successfully.

## Model Comparison

| Model | Provider | Response Time | Quality Score |
|---|---|---|---|
| GPT-OSS 20B | Groq | 0.45–0.74 sec | 5/5 |
| GPT-OSS 120B | Groq | 0.41–1.53 sec | 5/5 |
| Llama 3.2 | Ollama | 2.66–18.11 sec | 4/5 |

*Quality scores are subjective ratings based on the answers observed.*

## Observations
- Groq models provided faster responses.
- The local Ollama model worked without cloud inference but was slower on my laptop.
- All three models answered the same prompts.
- Different models produced answers with different levels of detail.

## Provider Switching
Updated `studybuddy/llm.py` to support two providers:
- `LLM_PROVIDER=groq`
- `LLM_PROVIDER=ollama`

Tested both settings successfully using `test_llm.py`.

## What I Learned
- Difference between open-weight and closed models.
- Difference between local and cloud model execution.
- How to compare models based on speed and answer quality.
- How LangChain integration packages connect different models.
- How to switch model providers without changing the rest of the application.

## Conclusion
Completed the Day 3 model comparison and successfully integrated Groq and Ollama provider switching into StudyBuddy.