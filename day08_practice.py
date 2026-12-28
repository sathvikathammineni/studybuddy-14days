from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

# Load PDF
pdf_pages = PyPDFLoader("data/my_notes.pdf").load()

# Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

# Load text file
text_docs = TextLoader(
    "data/my_notes.txt",
    encoding="utf-8"
).load()

# Print document counts
print("PDF Documents:", len(pdf_pages))
print("Web Documents:", len(web_docs))
print("Text Documents:", len(text_docs))

# Print metadata
print("\nPDF Metadata:", pdf_pages[0].metadata)
print("\nWeb Metadata:", web_docs[0].metadata)
print("\nText Metadata:", text_docs[0].metadata)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

prompt = ChatPromptTemplate.from_template(
    "Summarise for a beginner in 5 bullets:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()

# Stuff method: Summarise web page
print("\n----- WEB PAGE SUMMARY (STUFF) -----")

web_summary = summarise.invoke({
    "text": web_docs[0].page_content[:8000]
})

print(web_summary)


# Map-Reduce method: Summarise PDF
print("\n----- PDF SUMMARY (MAP-REDUCE) -----")

page_summaries = summarise.batch([
    {"text": page.page_content}
    for page in pdf_pages
])

pdf_summary = summarise.invoke({
    "text": "\n\n".join(page_summaries)
})

print(pdf_summary)