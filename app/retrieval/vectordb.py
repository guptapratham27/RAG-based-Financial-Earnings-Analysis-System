from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from app.retrieval.embeddings import get_embeddings
import json

DATA_PATH = "data/processed/all_chunks.json"
PERSIST_DIR = "data/chroma_db"

BATCH_SIZE = 20  # 🔥 key change


def load_documents():
    with open(DATA_PATH, encoding="utf-8") as f:
        records = json.load(f)

    return [
        Document(
            page_content=r["text"],
            metadata=r["metadata"]
        )
        for r in records
    ]


def build_vector_store():

    docs = load_documents()
    embeddings = get_embeddings()

    db = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings
    )

    print(f"Total docs: {len(docs)}")

    for i in range(0, len(docs), BATCH_SIZE):

        batch = docs[i:i+BATCH_SIZE]

        print(f"Processing batch {i} → {i+len(batch)}")

        db.add_documents(batch)

    db.persist()

    print("Vector DB built successfully.")