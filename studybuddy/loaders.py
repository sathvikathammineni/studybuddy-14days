from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
import pytesseract
from pdf2image import convert_from_path
from langchain_core.documents import Document

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def load_all(folder):
    documents = []
    folder_path = Path(folder)

    for pdf_file in folder_path.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        pdf_docs = loader.load()

        if not any(doc.page_content.strip() for doc in pdf_docs):
            images = convert_from_path(
                str(pdf_file),
                poppler_path=r"C:\Users\sathv\Downloads\Release-26.09.0-0\poppler-26.09.0\Library\bin"
            )

            for page_num, image in enumerate(images):
                text = pytesseract.image_to_string(image)

                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": str(pdf_file),
                            "page": page_num
                        }
                    )
                )
        else:
            documents.extend(pdf_docs)

    for text_file in folder_path.glob("*.txt"):
        loader = TextLoader(str(text_file), encoding="utf-8")
        documents.extend(loader.load())

    return documents