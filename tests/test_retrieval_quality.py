
import textwrap

from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.retrieval.retriever import create_retriever


def test_retrieval_quality():

    embedding_model = create_embedding_model()

    retriever = create_retriever(
        embedding_model=embedding_model,
        k=3
    )

    questions = [
        "What are the overall objectives of this report?",

        "Why does the organisation want to introduce a new product?",

        "How can marketing and operational strategies support the new product launch?",

        "What activities are involved in planning, implementing, and monitoring the new product?",

        "How will the new product create sustainable customer value in the long term?"
    ]

    for question_number, question in enumerate(questions, start=1):

        print("\n" + "=" * 80)
        print(f"QUESTION {question_number}: {question}")
        print("=" * 80)

        retrieved_documents = retriever.invoke(question)

        for rank, document in enumerate(retrieved_documents, start=1):

            metadata = document.metadata

            source = metadata.get("source", "Unknown")
            page = metadata.get("page_label", "N/A")
            chunk_index = metadata.get("chunk_index", "N/A")

            print(f"\nResult {rank}")
            print(f"Source: {source}")
            print(f"Page: {page}")
            print(f"Chunk: {chunk_index}")

            if question_number in (2, 5):
                print("Content:", document.page_content)

            else:
                content = textwrap.shorten(
                    document.page_content,
                    width=500,
                    placeholder="..."
                )

                print("Content:", content)

if __name__ == "__main__":
    test_retrieval_quality()
