
# Day 10 – Vector Database and Retrieval

## 1. Chroma Vector Database
- Stored document chunks in Chroma.
- Used `persist_directory` to save the vector database.
- Created `build_index()` to build the index without adding duplicate documents.
- Created `get_retriever()` to retrieve relevant chunks.

## 2. Five Questions Tested

| Question | Retrieved Source | Result |
|---|---|---|
| How are LLMs trained? | my_notes.pdf | Correct |
| What can Python be used for? | python.pdf | Partially relevant |
| What are the features of Pandas? | pandas.pdf | Relevant |
| How does Python handle lists? | python.pdf | Relevant |
| What is missing data in Pandas? | pandas.pdf | Relevant |

Four out of five questions returned relevant passages.

## 3. Retrieval Comparison

### k=2 vs k=6
- k=2 retrieves 2 chunks for each question.
- k=6 retrieves 6 chunks for each question.
- Increasing k provides more context but may also return less relevant chunks.

### Similarity Search vs MMR
- Similarity Search retrieves the most similar chunks.
- MMR retrieves relevant but more diverse chunks.
- MMR returned content from different documents in my test.

## 4. Conclusion
I learned how to store document embeddings in Chroma and retrieve relevant information using similarity search and MMR. I also compared different values of k and checked the retrieved source files and page numbers.
