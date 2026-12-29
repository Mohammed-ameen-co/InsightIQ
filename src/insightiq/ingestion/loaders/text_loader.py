from pathlib import Path
from langchain_community.document_loaders import TextLoader

def load_txt(file_path:str|Path):

    file_path = Path(file_path)

    #check wether the file exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Text file not found: {file_path}"
        )

     # Check file extension
    if file_path.suffix.lower() != ".txt":
        raise ValueError("File must be a TXT")

    loader = TextLoader(str(file_path),encoding="utf-8",autodetect_encoding=True)

    documents = loader.load()

    return documents