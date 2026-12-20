import hashlib
from pathlib import Path

import chromadb
from pypdf import PdfReader

from config import (
    DATABASE_PATH,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

from embeddings import create_embeddings


DOCUMENTS_PATH = Path("documents")


def load_documents():

    all_pages = []

    for file_path in DOCUMENTS_PATH.iterdir():

        if file_path.suffix.lower() == ".pdf":

            reader = PdfReader(str(file_path))

            for page_number, page in enumerate(
                reader.pages, start=1
            ):

                text = page.extract_text() or ""

                if text.strip():
                    all_pages.append({
                        "text": text,
                        "source": file_path.name,
                        "page": page_number
                    })

        elif file_path.suffix.lower() == ".txt":

            text = file_path.read_text(
                encoding="utf-8"
            )

            if text.strip():
                all_pages.append({
                    "text": text,
                    "source": file_path.name,
                    "page": 1
                })

    return all_pages


def split_into_chunks(text):

    chunks = []

    start = 0

    while start < len(text):

        end = start + CHUNK_SIZE

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def main():

    client = chromadb.PersistentClient(
        path=DATABASE_PATH
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    pages = load_documents()

    if not pages:
        print("No readable PDF or TXT documents found.")
        return

    total_chunks = 0

    for page_data in pages:

        chunks = split_into_chunks(
            page_data["text"]
        )

        if not chunks:
            continue

        source = page_data["source"]

        page_number = page_data["page"]

        # Remove previous chunks from this source page
        collection.delete(
            where={
                "$and": [
                    {"source": source},
                    {"page": page_number}
                ]
            }
        )

        # Generate vectors
        embeddings = create_embeddings(chunks)

        ids = []

        metadatas = []

        for index, chunk in enumerate(chunks):

            unique_text = (
                f"{source}|{page_number}|{index}"
            )

            chunk_id = hashlib.sha1(
                unique_text.encode("utf-8")
            ).hexdigest()

            ids.append(chunk_id)

            metadatas.append({
                "source": source,
                "page": page_number,
                "chunk": index
            })

        # Save chunks, vectors and metadata
        collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

        total_chunks += len(chunks)

        print(
            f"Processed {source}, page {page_number}: "
            f"{len(chunks)} chunks"
        )

    print("\nDocument ingestion completed.")
    print(f"Total chunks stored: {total_chunks}")
    print(f"Database location: {DATABASE_PATH}")


if __name__ == "__main__":
    main()