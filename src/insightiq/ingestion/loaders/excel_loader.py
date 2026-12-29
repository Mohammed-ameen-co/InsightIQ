from pathlib import Path

import pandas as pd
from langchain_core.documents import Document


def load_excel(file_path: str | Path) -> list[Document]:

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"Excel file not found: {file_path}"
        )

    # Check file extension
    if file_path.suffix.lower() != ".xlsx":
        raise ValueError("File must be an XLSX file")

    documents = []

    # Open Excel workbook
    workbook = pd.ExcelFile(file_path,engine="openpyxl")

    # Process every sheet
    for sheet_name in workbook.sheet_names:

        dataframe = pd.read_excel(
            workbook,
            sheet_name=sheet_name
        )

        # Process every row
        for index, row in dataframe.iterrows():

            row_content = []

            for column, value in row.items():

                if pd.isna(value):
                    continue

                row_content.append(
                    f"{column}: {value}"
                )

            # Skip completely empty rows
            if not row_content:
                continue

            page_content = "\n".join(row_content)

            document = Document(
                page_content=page_content,
                metadata={
                    "source": str(file_path),
                    "sheet_name": sheet_name,
                    "row": int(index) + 2
                }
            )

            documents.append(document)

    return documents
