from sentence_transformers import SentenceTransformer

# Load the pretrained model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Sample book information
books = [
    "Clean Code by Robert C. Martin. "
    "A book about writing clean and maintainable software.",

    "The Psychology of Money by Morgan Housel. "
    "A book about personal finance and financial behaviour."
]

# Generate embeddings
embeddings = model.encode(books)

print("Embedding shape:", embeddings.shape)

print("First book embedding:")
print(embeddings[0])