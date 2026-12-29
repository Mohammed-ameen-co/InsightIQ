import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL_NAME=os.getenv("GEMINI_MODEL_NAME","gemini-3.1-flash-lite")
EMBEDDING_MODEL_NAME=os.getenv("EMBEDDING_MODEL_NAME","sentence-transformers/all-MiniLM-L6-v2")
CHUNK_SIZE=int(os.getenv("CHUNK_SIZE","1000"))
OVERLAP=int(os.getenv("OVERLAP","150"))
FAISS_INDEX_DIRECTORY=os.getenv("FAISS_INDEX_DIRECTORY","./storage/faiss_index")
UPLOAD_DIRECTORY=os.getenv("UPLOAD_DIRECTORY","./data/uploads")

