
# Day 9 - Document Chunking and Embeddings

## 1. Document Chunking Results

| Chunk Size | Number of Chunks |
|---|---:|
| 300 | 14 |
| 1000 | 3 |
| 2000 | 2 |

**Selected Chunk Size:** 1000

**Reason:** It provides a good balance between the number of chunks and the amount of text in each chunk.

## 2. Sentence Embeddings

Model used: sentence-transformers/all-MiniLM-L6-v2

Six sentences were converted into embeddings.

## 3. Cosine Similarity Results

| Sentence Pair | Similarity Score |
|---|---:|
| 1 and 2 | 0.1591 |
| 1 and 3 | 0.5722 |
| 1 and 4 | 0.0967 |
| 1 and 5 | 0.0090 |
| 1 and 6 | 0.0788 |
| 2 and 3 | 0.1496 |
| 2 and 4 | 0.0373 |
| 2 and 5 | -0.0143 |
| 2 and 6 | 0.0282 |
| 3 and 4 | -0.0209 |
| 3 and 5 | -0.0173 |
| 3 and 6 | 0.0630 |
| 4 and 5 | 0.0872 |
| 4 and 6 | 0.1286 |
| 5 and 6 | 0.0185 |

## 4. Observation

- The highest similarity score was 0.5722 between sentences 1 and 3.
- The lowest similarity score was -0.0209 between sentences 3 and 4.
- Sentences 1 and 2 discuss LLMs, but their similarity score was only 0.1591.

## 5. Learning Outcome

- Learned document chunking.
- Understood text embeddings.
- Calculated cosine similarity.
- Learned how embeddings identify semantic similarity.
