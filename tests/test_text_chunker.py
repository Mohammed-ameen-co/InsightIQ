from insightiq.ingestion.loaders.document_loader import load_document

from insightiq.ingestion.processors.cleaner import clean_documents

from insightiq.ingestion.chunking.text_chunker import (
    split_text_documents
)


# Load document
documents = load_document(
    "data/sample/business_report.txt"
)

# Clean document
cleaned_documents = clean_documents(documents)

# Generate chunks
chunks = split_text_documents(cleaned_documents)

print("Original documents:", len(documents))
print("Generated chunks:", len(chunks))

for chunk in chunks:

    print("\n" + "=" * 50)

    print("Chunk index:", chunk.metadata["chunk_index"])
    print("Start index:", chunk.metadata["start_index"])

    print("\nContent:")
    print(chunk.page_content)

    print("\nMetadata:")
    print(chunk.metadata)
