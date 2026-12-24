# Day 4 – Prompt Templates and Your First Chain

## Objective
Learn how to create reusable prompt templates and build AI workflows using LangChain.

## Tasks Completed
1. Created a reusable prompt template using ChatPromptTemplate.
2. Connected the prompt template with an LLM using LCEL.
3. Used StrOutputParser to convert AI responses into plain text.
4. Built explain_chain to explain topics at different learning levels.
5. Built study_chain to generate three revision points from an explanation.
6. Used .batch() to process three topics together.

## Topics Tested
- Tokens in LLMs
- Temperature in LLMs
- Context Window in LLMs

## Workflow vs Agent
A workflow follows fixed steps designed by the developer, whereas an agent allows the AI model to decide which steps or actions to take.

## What I Learned
- How prompt templates make prompts reusable.
- How the LCEL pipe operator connects different components.
- How output parsers format AI responses.
- How to create a two-step AI workflow.
- How to process multiple inputs using .batch().

## Conclusion
Successfully created and tested explain_chain and study_chain in the StudyBuddy project. Learned how to build reusable AI workflows using LangChain.