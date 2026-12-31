from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
import pytesseract
from pdf2image import convert_from_path
from langchain_core.documents import Document


pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

POPPLER_PATH = (
    r"C:\Users\sathv\Downloads\Release-26.09.0-0"
    r"\poppler-26.09.0\Library\bin"
)


def load_all(folder):
    documents = []
    folder_path = Path(folder)

    for pdf_file in folder_path.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        pdf_docs = loader.load()

        images = None

        for page_num, doc in enumerate(pdf_docs):
            text = doc.page_content.strip()

            # Use OCR if the page has very little extractable text
            if len(text) < 100:
                if images is None:
                    images = convert_from_path(
                        str(pdf_file),
                        poppler_path=POPPLER_PATH
                    )

                if page_num < len(images):
                    text = pytesseract.image_to_string(
                        images[page_num]
                    ).strip()

            if text:
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            **doc.metadata,
                            "source": str(pdf_file),
                            "page": page_num
                        }
                    )
                )

    for text_file in folder_path.glob("*.txt"):
        loader = TextLoader(
            str(text_file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

    return documents