
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever
from studybuddy.loaders import load_all


# Load documents and build vector database
docs = load_all("data")
store = build_index(docs)

# Create retriever
retriever = get_retriever(store, k=4)


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer the question using the provided context. "
     "If the context contains the answer, explain it clearly. "
     "If the answer is not present in the context, say "
     "\"I don't know from these notes.\" "
     "Include the source file and page number from the context.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])


# Format retrieved documents
def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source')} "
        f"| Page: {d.metadata.get('page', '-') }]\n"
        f"{d.page_content}"
        for d in docs
    )


# Build RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)
