from pathlib import Path

from langchain_core.documents import Document

from .pdf_loader import load_pdf
from .text_loader import load_txt
from .csv_loader import load_csv
from .excel_loader import load_excel


def load_document(file_path:str | Path)-> list[Document]:

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )
    # Identify file extension
    extension = file_path.suffix.lower()

    # Select appropriate loader

    if extension == ".pdf":
        documents = load_pdf(file_path)
    elif extension == ".txt":
        documents = load_txt(file_path)
    elif extension == ".csv":
        documents = load_csv(file_path)
    elif extension == ".xlsx":
        documents = load_excel(file_path)
    else:
        raise ValueError(
            f"Unsupported file formate: {extension}"
        )
    return documents