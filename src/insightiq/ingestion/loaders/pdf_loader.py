from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path:str|Path):

    file_path = Path(file_path)

    #check wether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

     # Check file extension
    if file_path.suffix.lower() != ".pdf":
        raise ValueError("File must be a PDF")

    loader = PyPDFLoader(str(file_path))

    documents = loader.load()

    return documents
