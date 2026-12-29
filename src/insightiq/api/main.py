import shutil
from pathlib import Path
from uuid import uuid4
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request,UploadFile,File,HTTPException
from pydantic import BaseModel,Field

from insightiq.generation.rag_chain import create_rag_chain
from insightiq.config.settings import UPLOAD_DIRECTORY

from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.generation.llm import create_llm

from insightiq.ingestion.pipeline import process_file

from insightiq.vectorstore.faiss_store import (
    add_documents_to_faiss_store
)
# Initialize RAG Chain when the application starts


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Initializing InsightIQ components...")

    # Initialize embedding model
    app.state.embedding_model = create_embedding_model()

    # Initialize Gemini LLM
    app.state.llm = create_llm()

    # Initialize RAG Chain using existing models
    app.state.rag_chain = create_rag_chain(
        k=3,
        embedding_model=app.state.embedding_model,
        llm=app.state.llm
    )

    print("InsightIQ initialized successfully!")

    yield

    print("Shutting down InsightIQ API...")


app = FastAPI(
    title="InsightIQ API",
    description="AI-powerd Business Data Assistant",
    version="2.0.0",
    lifespan=lifespan
)

# Request Question
class QuestionRequest(BaseModel):
    question:str = Field(
        min_length=3,
        max_length=2000,
        description="Ask a question about your uploaded documents."
    )
    stored_filename: str | None = Field(
        default=None,
        description="Optional filename to restrict retrieval to a specific document."
    )
@app.get("/")
def root():
    return{
        "message":"Welcome to InsightIQ API",
        "status":"running"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }


@app.post("/aks")
def ask_question(payload:QuestionRequest,request:Request):

    if payload.stored_filename is None:

        # Search across all indexed documents.
        rag_chain = request.app.state.rag_chain

    else:
        #Validate the supplied filename
        if Path(payload.stored_filename).name != payload.stored_filename:
            raise HTTPException(
                status_code=400,
                detail="Invalid filename."
            )

        extension = Path(payload.stored_filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Unsupported file format."
            )
        
        # Build the uploaded file path.
        file_path = Path(UPLOAD_DIRECTORY) / payload.stored_filename

        if not file_path.is_file():
            raise HTTPException(
                status_code=404,
                detail="Uploaded file not found."
            )

        #Create a document-specific RAG chain.

        rag_chain = create_rag_chain(
            k=3,
            embedding_model=request.app.state.embedding_model,
            llm=request.app.state.llm,
            source_filter={
                "source": str(file_path)
            }
        )

        answer = rag_chain.invoke(payload.question)
    
    
    return {
        "question": payload.question,
        "stored_filename": payload.stored_filename,
        "answer": answer
    }

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".csv", ".xlsx"}

@app.post("/upload")
def upload_document(file:UploadFile = File(...)):
    original_filename = file.filename or "uploaded_file"
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupporteed file format. Uplload PDF, TXT, CSV or XLSX."
        )

    # create upload directory
    upload_directory = Path(UPLOAD_DIRECTORY)
    upload_directory.mkdir(parents=True,exist_ok=True)

    # Generate unique filename
    stored_filename = f"{uuid4().hex}{extension}"
    file_path = upload_directory / stored_filename

    # Save uploaded file

    try:
        with file_path.open("wb")as destination:
            shutil.copyfileobj(file.file,destination)

    except OSError as error:
        
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail="Could not save uploaded file."
        )from error

    return{
        "message":"File uploaded successfully",
        "filename": original_filename,
        "stored_filename": stored_filename,
        "status": "uploaded"
    }
        

@app.post("/index/{stored_filename}")
def index_uploaded_document(
    stored_filename: str,
    request: Request
):

    # Validate filename
    if Path(stored_filename).name != stored_filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename."
        )

    extension = Path(stored_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format."
        )

    # Locate uploaded file
    upload_directory = Path(UPLOAD_DIRECTORY)
    file_path = upload_directory / stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded file not found."
        )

    # Process uploaded document
    chunks = process_file(file_path)

    if not chunks:
        raise HTTPException(
            status_code=422,
            detail="No document chunks generated."
        )

    # Add chunks to existing FAISS index
    add_documents_to_faiss_store(
        documents=chunks,
        embedding_model=request.app.state.embedding_model
    )

    # Refresh RAG Chain with updated FAISS index
    request.app.state.rag_chain = create_rag_chain(
        k=3,
        embedding_model=request.app.state.embedding_model,
        llm=request.app.state.llm
    )

    return {
        "message": "Document indexed successfully.",
        "filename": stored_filename,
        "total_chunks": len(chunks),
        "status": "indexed"
    }
