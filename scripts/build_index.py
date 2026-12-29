
import argparse
from pathlib import Path

from insightiq.ingestion.pipeline import process_file
from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.vectorstore.faiss_store import (
    create_faiss_store,
    save_faiss_store
)
from insightiq.config.settings import FAISS_INDEX_DIRECTORY

def build_index(file_path: str | Path,max_rows_per_chunk: int = 10) -> None:
     # Step 1: Validate file
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    print(f"\nProcessing file: {file_path}")

    # Step 2: Load, clean and split documents
    chunks = process_file(file_path=file_path,max_rows_per_chunk=max_rows_per_chunk)

    if not chunks:
        raise ValueError("No document chunks were generated.")

    print(f"Generated chunks: {len(chunks)}")

    # Step 3: Create embedding model
    embadding_model = create_embedding_model()

    print("Embedding model initialized.")

    # Step 4: Create FAISS vector store
    vector_store = create_faiss_store(documents=chunks,embedding_model=embadding_model)

    print("FAISS index created successfully.")

    # Step 5: Save FAISS index
    save_faiss_store(vector_store=vector_store)

    print(f"Index saved successfully: {FAISS_INDEX_DIRECTORY}")


def main():
    parser = argparse.ArgumentParser(
        description="Build FAISS index from a document."
    )

    parser.add_argument(
        "file_path",
        type=Path,
        help="Path of the PDF, TXT, CSV or XLSX file."
    )
    parser.add_argument(
    "--max-rows-per-chunk",
    type=int,
    default=10,
    help="Maximum table rows per chunk (default: 10)."
    )

    args = parser.parse_args()
    build_index(
        file_path=args.file_path,
        max_rows_per_chunk=args.max_rows_per_chunk
    )

    if __name__ == "__main__":
        main()
        