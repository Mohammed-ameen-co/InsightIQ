from insightiq.generation.llm import create_llm

def test_llm():
    # Step 1: Initialize Gemini
    llm = create_llm()

    print("Gemini LLM initialized successfully!")

    # Step 2: Send a test prompt
    response = llm.invoke(
        "Explain what RAG (Retrieval Augmented Generation) is in simple words."
    )

    # Step 3: Display response
    print("\nGemini Response:")
    print(response.content)


if __name__ == "__main__":
    test_llm()
