from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from insightiq.config.settings import CHUNK_SIZE, OVERLAP

def split_text_documents(documents:list[Document])->list[Document]:
    if CHUNK_SIZE <= 0:
         raise ValueError("CHUNK_SIZE must be greater than zero")

    if OVERLAP < 0 or OVERLAP >= CHUNK_SIZE:
        raise ValueError(
            "OVERLAP must be non-negative and smaller than CHUNK_SIZE"
        )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size= CHUNK_SIZE,
        chunk_overlap=OVERLAP,
        separators=["\n\n","\n"," ", ""],
        add_start_index=True
    )

    all_chunks = []

    for documnet in documents:
        chunks = splitter.split_documents([documnet])

        for index, chunk in enumerate(chunks):
            chunk.metadata={
                **chunk.metadata,
                "chunk_index": index
            }
            all_chunks.append(chunk)
    return all_chunks