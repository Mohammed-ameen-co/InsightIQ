from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableLambda

from insightiq.embeddings.embedding_model import create_embedding_model
from insightiq.retrieval.retriever import create_retriever
from insightiq.generation.llm import create_llm
from insightiq.generation.prompts import RAG_PROMPT


def format_docs(documents:list[Document])->str:
    """
    Fromate retrieved documents into a single context string.
    """

    formatted_documents = []
    for document in documents:
        metadata = document.metadata

        source = metadata.get("source","Unknown source")

        source_info = f"Source: {source}"

        #Add PDF page information

        page = metadata.get("page_label")

        if page is not None:
            source_info += f" | Page: {page}"

        # Add Excel sheet information
        sheet_name = metadata.get("sheet_name")

        if sheet_name:
            source_info += f" | Sheet: {sheet_name}"

        # Add table row information
        row_start = metadata.get("row_start")
        row_end = metadata.get("row_end")

        if row_start is not None and row_end is not None:
            source_info += f" | Rows: {row_start}-{row_end}"

        formatted_document = (
            f"{source_info}\n"
            f"Content: {document.page_content}"
        )
        formatted_documents.append(formatted_document)
    return "\n\n--\n\n".join(formatted_documents)


def create_rag_chain(
    k: int = 4,
    embedding_model=None,
    llm=None,
    source_filter: dict | None = None
):
    if embedding_model is None:
        embedding_model = create_embedding_model()

    retriever = create_retriever(
        embedding_model=embedding_model,
        k=k,
        source_filter=source_filter
    )

    if llm is None:
        llm = create_llm()

    rag_chain = (
        {
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough()
        }
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    return rag_chain