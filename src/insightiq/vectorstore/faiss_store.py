from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from insightiq.config.settings import FAISS_INDEX_DIRECTORY


def create_faiss_store(
    documents: list[Document],
    embedding_model: Embeddings
) -> FAISS:

    if not documents:
        raise ValueError("No documents provided to create FAISS index.")

    vector_store = FAISS.from_documents(
        documents=documents,
        embedding=embedding_model
    )

    return vector_store


def save_faiss_store(
    vector_store: FAISS,
    index_directory: str | Path = FAISS_INDEX_DIRECTORY
) -> None:

    index_path = Path(index_directory)

    index_path.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(str(index_path))


def load_faiss_store(
    embedding_model: Embeddings,
    index_directory: str | Path = FAISS_INDEX_DIRECTORY
) -> FAISS:

    index_path = Path(index_directory)

    if not (index_path / "index.faiss").exists():
        raise FileNotFoundError("FAISS index file not found.")

    if not (index_path / "index.pkl").exists():
        raise FileNotFoundError("FAISS metadata file not found.")

    vector_store = FAISS.load_local(
        str(index_path),
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vector_store


def add_documents_to_faiss_store(
    documents: list[Document],
    embedding_model: Embeddings,
    index_directory: str | Path = FAISS_INDEX_DIRECTORY
) -> FAISS:

    if not documents:
        raise ValueError("No documents provided.")

    index_path = Path(index_directory)
    
    index_file = index_path / "index.faiss"
    metadata_file = index_path / "index.pkl"

    # Check whether the existing index is complete
    if index_file.exists() != metadata_file.exists():
        raise FileNotFoundError("FAISS index is incomplete.")

    if index_file.exists():
        vector_store = load_faiss_store(embedding_model=embedding_model,index_directory=index_path)

        # Add new documents to existing index
        vector_store.add_documents(documents)

    else:

        vector_store = create_faiss_store(
            documents=documents,
            embedding_model=embedding_model
        )

    # Save updated index
    save_faiss_store(
        vector_store=vector_store,
        index_directory=index_path
    )

    return vector_store
