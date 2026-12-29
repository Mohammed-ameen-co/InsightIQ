
from insightiq.ingestion.loaders.text_loader import load_txt

documents = load_txt("data/sample/business_report.txt")

print("Documents loaded:", len(documents))

for document in documents:
    print("\nContent:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)
