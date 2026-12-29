import re
from langchain_core.documents import Document


def clean_text(text:str)->str:
    """
    Clean document text while preserving
    meaningful content and line structure.
    """

     # Remove null characters
    text = text.replace("\x00","")

    # Normalize line ending
    text = text.replace("\r\n","\n")
    text = text.replace("\r", "\n")

    # Remove unnecessary spaces and tabs

    lines = []

    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line)
        lines.append(line.strip())

    text = "\n".join(lines)

    # Replace multiple blank lines with one
    text = re.sub(r"\n{3,}","\n\n",text)

    return text.strip()



def clean_documents(documents: list[Document]) -> list[Document]:
    """
    Clean multiple LangChain documents
    while preserving their metadata.
    """

    cleaned_documents = []
    for document in documents:

        cleaned_content = clean_text(document.page_content)

        # Skip empty documents
        if not cleaned_content:
            continue
        cleaned_document = Document(
            page_content=cleaned_content,
            metadata=dict(document.metadata)
        )

        cleaned_documents.append(cleaned_document)
    return cleaned_documents

