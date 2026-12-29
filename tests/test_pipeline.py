from insightiq.ingestion.pipeline import process_file

# file_path = "data/sample/Online-Store-Orders.xlsx"
file_path = "data/sample/business_report_sample.pdf"

chunks = process_file(
    file_path,
    max_rows_per_chunk=10
)

print("Generated chunks:", len(chunks))

# Display only first 3 chunks
for chunk in chunks[:3]:
    print("\n" + "=" * 50)
    print("Metadata:", chunk.metadata)
    print("Content:")
    print(chunk.page_content)