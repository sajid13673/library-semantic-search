import json
import faiss
from sentence_transformers import SentenceTransformer
from fetch_books import fetch_books_by_ids

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

INDEX_PATH = "data/books.index"
MAPPING_PATH = "data/book_mapping.json"


class SemanticSearch:

    def __init__(self):
        print("Loading semantic search engine...")

        self.model = SentenceTransformer(MODEL_NAME)

        self.index = faiss.read_index(INDEX_PATH)

        with open(MAPPING_PATH, "r") as file:
            self.book_mapping = json.load(file)

        print("Semantic search engine ready!")

    def search(self, query, top_k=5):

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index_position in zip(scores[0], indices[0]):

            if index_position == -1:
                continue

            results.append({
                "book_id": self.book_mapping[index_position],
                "similarity_score": float(score)
            })

        book_ids = [result["book_id"] for result in results]

        books = fetch_books_by_ids(book_ids)

        # Create a lookup dictionary.
        books_by_id = {
            book["id"]: book
            for book in books
        }

        # Preserve FAISS ranking.
        final_results = []

        for result in results:

            book = books_by_id.get(result["book_id"])

            if book:
                book["similarity_score"] = result["similarity_score"]
                final_results.append(book)

        return final_results


if __name__ == "__main__":

    search_engine = SemanticSearch()

    while True:

        query = input("\nSearch for books (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        results = search_engine.search(query)

        print("\nSearch results:")

        for book in results:
            print("\n-------------------------")
            print("ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Categories:", book["categories"])
            print("Similarity:", round(book["similarity_score"], 4))