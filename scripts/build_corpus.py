import json
from pathlib import Path

from app.ingestion.parser import parse_pdf
from app.ingestion.chunker import chunk_text
from app.ingestion.metadata import extract_metadata


PDF_DIR=Path("data/raw/earning_pdfs")
OUTPUT="data/processed/all_chunks.json"

all_documents=[]


for pdf in PDF_DIR.glob("*.pdf"):

    print(f"Processing {pdf.name}")

    pages=parse_pdf(pdf)

    full_text=" ".join(
        p["text"]
        for p in pages
    )

    chunks=chunk_text(full_text)

    base_metadata=extract_metadata(
        pdf.name
    )

    for i,chunk in enumerate(chunks):

        all_documents.append(
            {
                "text":chunk,
                "metadata":{
                    **base_metadata,
                    "chunk_id":i,
                    "source_file":pdf.name
                }
            }
        )


with open(
OUTPUT,
"w",
encoding="utf-8"
) as f:

    json.dump(
        all_documents,
        f,
        indent=2
    )


print(
f"Total chunk documents: {len(all_documents)}"
)