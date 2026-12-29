from collections import defaultdict
from langchain_core.documents import Document


def split_table_documents(documents: list[Document],max_rows_per_chunk: int = 10) -> list[Document]:

    if max_rows_per_chunk <= 0:
        raise ValueError("max_rows_per_chunk must be greater than zero")

    grouped_documents = defaultdict(list)

    # Group documents by source and sheet name
    for document in documents:
        source = document.metadata.get("source", "unknown")
        sheet_name = document.metadata.get("sheet_name")

        key = (source, sheet_name)
        grouped_documents[key].append(document)

    all_chunks = []

    # Process each table separately
    for (source, sheet_name), rows in grouped_documents.items():

        for chunk_index, start in enumerate(
            range(0, len(rows), max_rows_per_chunk)
        ):
            batch = rows[start:start + max_rows_per_chunk]

            row_contents = []
            row_numbers = []

            for fallback_row, row_document in enumerate(
                batch, start=start + 1
            ):
                row_number = row_document.metadata.get(
                    "row", fallback_row
                )

                row_numbers.append(row_number)

                row_contents.append(
                    f"Row {row_number}:\n{row_document.page_content}"
                )

            metadata = {
                "source": source,
                "chunk_index": chunk_index,
                "row_count": len(batch),
                "row_start": row_numbers[0],
                "row_end": row_numbers[-1],
                "document_type": "table"
            }

            if sheet_name is not None:
                metadata["sheet_name"] = sheet_name

            chunk = Document(
                page_content="\n\n".join(row_contents),
                metadata=metadata
            )

            all_chunks.append(chunk)

    return all_chunks