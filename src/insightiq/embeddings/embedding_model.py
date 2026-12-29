from langchain_huggingface import HuggingFaceEmbeddings

from insightiq.config.settings import EMBEDDING_MODEL_NAME

def create_embedding_model()-> HuggingFaceEmbeddings:
    embedding_model = HuggingFaceEmbeddings(
        model_name= EMBEDDING_MODEL_NAME
    )
    return embedding_model