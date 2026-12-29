from insightiq.embeddings.embedding_model import create_embedding_model

def test_embedding_model():
    
    # Step 1: Create embedding model
    embedding_model = create_embedding_model()

    # Step 2: Sample text
    text = "Our company generated 500000 revenue in January."

    # Step 3: Convert text into embedding
    vector = embedding_model.embed_query(text)

    # Step 4: Display results
    print("\nEmbedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 5 values:", vector[:5])


if __name__ == "__main__":
    test_embedding_model()