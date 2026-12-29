from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.vectorstore.faiss_store import load_faiss_store

embedding_model = create_embedding_model()

vector_store = load_faiss_store(
    embedding_model=embedding_model
)

queries = [
    "Customer Id First Name Last Name",
    "List customer names and their countries",
    "Show customer company names and cities"
]

for query in queries:

    print(f"\n\n========== QUERY: {query} ==========")

    results = vector_store.similarity_search_with_score(
        query,
        k=5
    )

    for index, (document, score) in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")
        print("Distance:", round(float(score), 4))
        print("Source:", document.metadata.get("source"))
        print("Rows:", document.metadata.get("row_start"),
              "-", document.metadata.get("row_end"))
        print("Content:", document.page_content[:250])