from langchain_core.embeddings import Embeddings
from insightiq.vectorstore.faiss_store import load_faiss_store

def create_retriever(embedding_model: Embeddings,k:int=4):
    if k <=0:
        raise ValueError("k must be greater than zero.")

    #step 1: Load existing Faiss index
    vector_store = load_faiss_store(embedding_model=embedding_model)

    #step 2: Create retriver
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k":k}
    )
    return retriever
