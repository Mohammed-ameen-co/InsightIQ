from insightiq.ingestion.loaders.document_loader import load_document
from insightiq.ingestion.processors.cleaner import clean_documents
from insightiq.ingestion.chunking.table_chunker import split_table_documents


file_path = "data/sample/Online-Store-Orders.xlsx"

# Load Excel
documents = load_document(file_path)

# Clean documents
cleaned_documents = clean_documents(documents)

# Create table chunks
chunks = split_table_documents(
    cleaned_documents,
    max_rows_per_chunk=2
)

print("Original documents:", len(documents))
print("Generated chunks:", len(chunks))

for chunk in chunks:
    print("\n" + "=" * 50)
    print("Metadata:", chunk.metadata)
    print("Content:")
    print(chunk.page_content)