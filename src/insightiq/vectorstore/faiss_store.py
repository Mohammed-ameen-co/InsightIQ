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