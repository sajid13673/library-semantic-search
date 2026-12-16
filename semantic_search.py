import faiss
from sentence_transformers import SentenceTransformer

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


if __name__ == "__main__":

    search_engine = SemanticSearch()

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