from insightiq.ingestion.loaders.pdf_loader import load_pdf


documents = load_pdf("data/sample/business_report_sample.pdf")

print("Total pages:", len(documents))

for document in documents[:2]:
    print("\nContent:")
    print(document.page_content[:300])

    print("\nMetadata:")
    print(document.metadata)