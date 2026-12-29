
from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.retrieval.retriever import create_retriever


def test_retriever():

    # Step 1: Initialize embedding model
    embedding_model = create_embedding_model()

    # Step 2: Create retriever
    retriever = create_retriever(
        embedding_model=embedding_model,
        k=3
    )

    # Step 3: Ask a question
    question = "What are the overall objectives of the report?"

    # Step 4: Retrieve relevant documents
    retrieved_documents = retriever.invoke(question)

    # Step 5: Display results
    print("\nRetrieved Documents:", len(retrieved_documents))

    for index, document in enumerate(retrieved_documents, start=1):

        print(f"\nResult {index}")
        print("Content:", document.page_content)
        print("Metadata:", document.metadata)


if __name__ == "__main__":
    test_retriever()
