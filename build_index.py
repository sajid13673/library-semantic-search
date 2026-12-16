import os
import json
import faiss
from sentence_transformers import SentenceTransformer

from fetch_books import fetch_books
from book_processor import prepare_book_text
import numpy as np


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

INDEX_DIR = "data"
INDEX_PATH = os.path.join(INDEX_DIR, "books.index")
MAPPING_PATH = os.path.join(INDEX_DIR, "book_mapping.json")


def build_index():
    os.makedirs(INDEX_DIR, exist_ok=True)

    print("Fetching books from MySQL...")
    books = fetch_books()

    if not books:
        print("No books found.")
        return

    print(f"Fetched {len(books)} books.")

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Preparing book descriptions...")
    book_texts = [
        prepare_book_text(book)
        for book in books
    ]

    print("Generating embeddings...")
    embeddings = model.encode(
        book_texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # Create FAISS index using inner product.
    dimension = embeddings.shape[1]

    # Create FAISS index with direct MySQL book ID mapping.
    base_index = faiss.IndexFlatIP(dimension)
    index = faiss.IndexIDMap2(base_index)

    # Extract MySQL book IDs.
    book_ids = np.array(
        [book["id"] for book in books],
        dtype=np.int64
    )

    # Add embeddings with their corresponding book IDs.
    index.add_with_ids(embeddings, book_ids)

    # Save index.
    faiss.write_index(index, INDEX_PATH)

    # Save corresponding MySQL IDs.
    book_mapping = [
        book["id"]
        for book in books
    ]

    with open(MAPPING_PATH, "w") as file:
        json.dump(book_mapping, file)

    print("\nFAISS index created successfully!")
    print("Total indexed books:", index.ntotal)
    print("Embedding dimensions:", dimension)
    print("Index saved:", INDEX_PATH)
    print("Mapping saved:", MAPPING_PATH)


if __name__ == "__main__":
    build_index()