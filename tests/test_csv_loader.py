
from insightiq.ingestion.loaders.csv_loader import load_csv

documents = load_csv("data/sample/sales_data.csv")

print("Total rows loaded:", len(documents))

for document in documents:

    print("\nContent:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)

