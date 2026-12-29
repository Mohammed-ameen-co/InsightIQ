from insightiq.generation.rag_chain import create_rag_chain
import time

def test_rag_chain():

    start_time = time.perf_counter()
    # Step 1: Create RAG chain
    rag_chain = create_rag_chain(k=3)

    print("RAG Chain initialized successfully!")

    # Step 2: Ask a question
    question = "What are the overall objectives of this report?"

    # Step 3: Generate answer
    response = rag_chain.invoke(question)

    # Step 4: Display answer
    print("\nUser Question:")
    print(question)

    print("\nInsightIQ Answer:")
    print(response)

    end_time = time.perf_counter()
    print(f"\nTotal processing time: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    test_rag_chain()