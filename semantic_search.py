import faiss
from sentence_transformers import SentenceTransformer

import os
import numpy as np

from fetch_books import fetch_book_by_id
from book_processor import prepare_book_text

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

INDEX_PATH = "data/books.index"


class SemanticSearch:

    def __init__(self):
        print("Loading semantic search engine...")

        self.model = SentenceTransformer(MODEL_NAME)

        self.index = faiss.read_index(INDEX_PATH)

        print("Semantic search engine ready!")

    def search(self, query, top_k=5):

        # Convert user query into an embedding.
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        # Search FAISS.
        scores, book_ids = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, book_id in zip(scores[0], book_ids[0]):

            if book_id == -1:
                continue

            results.append({
                "book_id": int(book_id),
                "similarity_score": float(score)
            })

        return results
    
    def generate_embedding(self, book):
        book_text = prepare_book_text(book)

        embedding = self.model.encode(
            [book_text],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return embedding

    def save_index(self):
        os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
        faiss.write_index(self.index, INDEX_PATH)

    def add_book(self, book_id):

        book = fetch_book_by_id(book_id)

        if not book:
            print(f"Book {book_id} not found. Removing from index.")
            return self.delete_book(book_id)

        existing_ids = faiss.vector_to_array(self.index.id_map)

        if book_id in existing_ids:
            return self.update_book(book_id)

        embedding = self.generate_embedding(book)

        self.index.add_with_ids(
            embedding,
            np.array([book_id], dtype=np.int64)
        )

        self.save_index()

        return True


    def update_book(self, book_id):

        book = fetch_book_by_id(book_id)

        if not book:
            print(f"Book {book_id} not found. Removing from index.")
            return self.delete_book(book_id)

        embedding = self.generate_embedding(book)

        existing_ids = faiss.vector_to_array(self.index.id_map)

        if book_id in existing_ids:
            self.index.remove_ids(
                np.array([book_id], dtype=np.int64)
            )

        self.index.add_with_ids(
            embedding,
            np.array([book_id], dtype=np.int64)
        )

        self.save_index()

        return True


    def delete_book(self, book_id):

        removed = self.index.remove_ids(
            np.array([book_id], dtype=np.int64)
        )

        if removed == 0:
            print(f"Book {book_id} does not exist in the index.")
            return True

        self.save_index()

        return True


if __name__ == "__main__":

    search_engine = SemanticSearch()

    print("Adding:", search_engine.add_book(32))
    print("Updating:", search_engine.update_book(32))
    print("Deleting:", search_engine.delete_book(32))

    while True:

        query = input("\nSearch for books (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        results = search_engine.search(query)

        print("\nSearch results:")

        for result in results:
            print(
                f"Book ID: {result['book_id']} | "
                f"Similarity: {result['similarity_score']:.4f}"
            )



