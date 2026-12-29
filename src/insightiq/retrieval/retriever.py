from langchain_core.embeddings import Embeddings
from insightiq.vectorstore.faiss_store import load_faiss_store

def create_retriever(embedding_model: Embeddings,k:int=4,source_filter: dict | None = None):
    if k <=0:
        raise ValueError("k must be greater than zero.")

    #step 1: Load existing Faiss index
    vector_store = load_faiss_store(embedding_model=embedding_model)

    search_kwargs = {
        "k": k
    }
    if source_filter is not None:
        search_kwargs["filter"] = source_filter

        # Search all indexed vectors before applying metadata filter.
        search_kwargs["fetch_k"] = vector_store.index.ntotal

    #step 2: Create retriver
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs=search_kwargs
    )
    return retriever
