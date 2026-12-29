
from insightiq.ingestion.loaders.document_loader import load_document


files = [
    "data/sample/business_report_sample.pdf",
    "data/sample/business_report.txt",
    "data/sample/sales_data.csv",
    "data/sample/Online-Store-Orders.xlsx"
]

for file_path in files:

    print("\n" + "=" * 50)
    print("FILE:", file_path)

    documents = load_document(file_path)

    print("Total documents:", len(documents))

    if documents:
        print("\nFirst document:")
        print(documents[0].page_content[:200])

        print("\nMetadata:")
        print(documents[0].metadata)
