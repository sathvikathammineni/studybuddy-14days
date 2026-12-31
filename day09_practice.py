import numpy as np

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.loaders import load_all


# PART 1: DOCUMENT CHUNKING

docs = load_all("data")

chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    print("\nChunk Size:", size)
    print("Number of Chunks:", len(chunks))


# PART 2: TEXT EMBEDDINGS

sentences = [
    "Large language models generate human-like text.",
    "LLMs are used for answering questions.",
    "Artificial intelligence models learn from text data.",
    "Dogs are friendly domestic animals.",
    "The weather is sunny today.",
    "Football is a popular sport."
]

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectors = emb.embed_documents(sentences)


# PART 3: COSINE SIMILARITY

def cosine(x, y):
    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


print("\n----- COSINE SIMILARITY SCORES -----")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = cosine(vectors[i], vectors[j])

        print(f"\nSentence {i+1} and Sentence {j+1}")
        print("Similarity:", round(float(score), 4))