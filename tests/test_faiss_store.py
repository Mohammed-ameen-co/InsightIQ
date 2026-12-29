from langchain_core.documents import Document

from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.vectorstore.faiss_store import (
    create_faiss_store,
    save_faiss_store,
    load_faiss_store
)


def test_faiss_store():

    # Step 1: Sample documents
    documents = [
        Document(
            page_content="January revenue was 500000 and profit was 120000.",
            metadata={"source": "sales_report.txt", "chunk_index": 0}
        ),
        Document(
            page_content="February revenue was 650000 and profit was 180000.",
            metadata={"source": "sales_report.txt", "chunk_index": 1}
        ),
        Document(
            page_content="March revenue was 480000 and profit was 90000.",
            metadata={"source": "sales_report.txt", "chunk_index": 2}
        )
    ]

    # Step 2: Create embedding model
    embedding_model = create_embedding_model()

    # Step 3: Create FAISS vector store
    vector_store = create_faiss_store(
        documents=documents,
        embedding_model=embedding_model
    )

    print("\nFAISS index created successfully!")

    # Step 4: Save FAISS index
    save_faiss_store(vector_store)

    print("FAISS index saved successfully!")

    # Step 5: Load FAISS index
    loaded_vector_store = load_faiss_store(
        embedding_model=embedding_model
    )

    print("FAISS index loaded successfully!")

    # Step 6: Perform similarity search
    question = "Which month had the highest revenue?"

    results = loaded_vector_store.similarity_search(
        question,
        k=2
    )

    print("\nRetrieved Documents:")

    for index, document in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Content:", document.page_content)
        print("Metadata:", document.metadata)


if __name__ == "__main__":
    test_faiss_store()