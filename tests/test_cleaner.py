
from insightiq.ingestion.loaders.document_loader import load_document

from insightiq.ingestion.processors.cleaner import (
    clean_documents
)


# Load a sample document
documents = load_document(
    "data/sample/business_report.txt"
)

print("Before cleaning:")
print(documents[0].page_content)

print("\n" + "=" * 50)

# Clean documents
cleaned_documents = clean_documents(documents)

print("\nAfter cleaning:")
print(cleaned_documents[0].page_content)

print("\nMetadata:")
print(cleaned_documents[0].metadata)

print("\nTotal cleaned documents:", len(cleaned_documents))
