from pathlib import Path
from langchain_community.document_loaders import CSVLoader


def load_csv(file_path: str | Path):

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    # Check file extension
    if file_path.suffix.lower() != ".csv":
        raise ValueError("File must be a CSV file")

    # Load CSV using LangChain
    loader = CSVLoader(
        file_path=str(file_path),
        encoding="utf-8"
    )

    documents = loader.load()

    return documents

