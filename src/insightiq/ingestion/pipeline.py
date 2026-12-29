from pathlib import Path
from langchain_core.documents import Document

from insightiq.ingestion.loaders.document_loader import load_document
from insightiq.ingestion.processors.cleaner import clean_documents
from insightiq.ingestion.chunking.text_chunker import split_text_documents
from insightiq.ingestion.chunking.table_chunker import split_table_documents


def process_file(file_path:str | Path,max_rows_per_chunk: int=10)->list[Document]:

    # Step 1: Load document
    documents = load_document(file_path)

    # Step 2: Clean documents
    cleaned_documents = clean_documents(documents)

    # Step 3: Select appropriate chunker
    extension = Path(file_path).suffix.lower()

    if extension in [".pdf",".txt"]:
        chunks = split_text_documents(cleaned_documents)
    elif extension in [".csv",".xlsx"]:
        chunks = split_table_documents(cleaned_documents,max_rows_per_chunk=max_rows_per_chunk)
    else:
        raise ValueError(f"Unsupported file format: {extension}")
    return chunks
