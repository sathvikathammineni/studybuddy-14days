# Day 12 – Introduction to n8n

## What I Learned

Today, I created my first AI workflow using n8n.

### 1. Triggers
A trigger starts a workflow. I used the Manual Trigger to start my workflow whenever I wanted.

### 2. Nodes
Nodes are individual steps in a workflow. I connected four nodes:
- Manual Trigger
- HTTP Request
- Edit Fields
- Basic LLM Chain

### 3. JSON Items
JSON items are data objects passed from one node to another. They help nodes share information.

### 4. Expressions
Expressions are used to access and modify data dynamically.

Examples:
- `{{ $json.title }}` – Gets the title.
- `{{ $json.extract.slice(0, 800) }}` – Gets the first 800 characters of the extract.

## Workflow Summary

I used the Wikipedia API to get information about the Transformer architecture. Then I extracted the title and text and passed them to Groq through the Basic LLM Chain to generate simple study points.

## Result

Successfully created and executed my first n8n AI workflow using Groq.