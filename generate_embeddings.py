from sentence_transformers import SentenceTransformer
from fetch_books import fetch_books
from book_processor import prepare_book_text

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def generate_embeddings():
    books = fetch_books()

    if not books:
        print("No books found in database.")
        return

    model = SentenceTransformer(MODEL_NAME)

    book_texts = [
        prepare_book_text(book)
        for book in books
    ]

    embeddings = model.encode(
        book_texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    print("\nEmbedding generation successful!")
    print("Total books:", len(books))
    print("Embedding shape:", embeddings.shape)

    print("\nFirst book text:")
    print(book_texts[0])

    print("\nFirst embedding (first 10 values):")
    print(embeddings[0][:10])


if __name__ == "__main__":
    generate_embeddings()