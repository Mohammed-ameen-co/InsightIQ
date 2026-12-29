
from insightiq.ingestion.loaders.excel_loader import load_excel

documents = load_excel("data/sample/Online-Store-Orders.xlsx")

print("Total rows loaded:", len(documents))

for document in documents:

    print("\nContent:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)
