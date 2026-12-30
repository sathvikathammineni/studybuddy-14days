from studybuddy.kb import build_index, get_retriever
from studybuddy.loaders import load_all

# Load documents
docs = load_all("data")
print("Total documents loaded:", len(docs))

# Build Chroma index
store = build_index(docs)

# Five questions
questions = [
    "How are LLMs trained?",
    "What can Python be used to do, and what are its applications?",
    "What are the features of Pandas?",
    "How does Python handle lists?",
    "What is missing data in Pandas?"
]

# Search questions
for question in questions:
    print("\nQuestion:", question)

    retriever = get_retriever(store, k=6)
    results = retriever.invoke(question)

    for doc in results:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:200])

        # Compare Similarity Search and MMR
question = "What are the features of Pandas?"

print("\n--- Similarity Search ---")
similarity_retriever = get_retriever(
    store, k=3, search_type="similarity"
)
similarity_results = similarity_retriever.invoke(question)

for doc in similarity_results:
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])


print("\n--- MMR Search ---")
mmr_retriever = get_retriever(
    store, k=3, search_type="mmr"
)
mmr_results = mmr_retriever.invoke(question)

for doc in mmr_results:
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:200])