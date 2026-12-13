# AI-Powered Semantic Search Service

A standalone AI-powered semantic search service for a Library Management System, built with **Python, FastAPI, Sentence Transformers, and FAISS**.

Unlike traditional keyword-based search, this service uses natural language processing and vector similarity to understand the meaning and context of a user's query and retrieve relevant books.

For example, instead of searching for an exact book title, users can search for:

- "Books for learning object-oriented programming"
- "Books about improving software development skills"
- "Beginner-friendly books on database management"
- "Resources for understanding clean code principles"

The service identifies books based on semantic relevance rather than relying solely on matching keywords.

## Features

- **Semantic Search:** Understands the meaning and context of natural language queries.
- **Sentence Embeddings:** Converts book information and search queries into numerical vector representations.
- **FAISS Vector Search:** Efficiently retrieves relevant books using vector similarity.
- **Precomputed Embeddings:** Generates and stores book embeddings to avoid processing the entire collection during every search.
- **MySQL Integration:** Retrieves book information from the existing library database.
- **REST API:** Exposes semantic search functionality through FastAPI.
- **Configurable Results:** Supports controlling the number of search results using `top_k`.

## Related Repositories

This service is part of an AI-powered Library Management System.

- **Frontend:** [Library Management System – React.js](https://github.com/sajid13673/library_management_system-react-express)
- **Backend:** [Library Management System – Node.js/Express](https://github.com/sajid13673/library_management_system-react-express)
- **AI Service:** This repository [Library Semantic Search 
Python/FastAPI](https://github.com/sajid13673/library-semantic-search)

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core service implementation |
| FastAPI | REST API framework |
| Sentence Transformers | Generating text embeddings |
| all-MiniLM-L6-v2 | Pretrained embedding model |
| FAISS | Vector similarity search |
| MySQL | Book data storage |
| NumPy | Numerical operations |
| Uvicorn | ASGI server |
| python-dotenv | Environment configuration |

## Architecture

The semantic search service operates independently of the main library backend.

### Indexing Process

Before searching, the service creates a searchable vector index from the existing book collection.

1. Connects to the MySQL database.
2. Retrieves book information, including titles, authors, publishers, publication years, categories, and summaries.
3. Processes the retrieved information into descriptive text.
4. Generates vector embeddings using Sentence Transformers.
5. Normalizes the embeddings.
6. Creates a FAISS index using `IndexFlatIP`.
7. Saves the FAISS index and corresponding book ID mapping to disk.

### Search Process

When a user submits a semantic search query:

1. The FastAPI service receives the search request.
2. The query is converted into an embedding using the same Sentence Transformer model.
3. The query embedding is normalized.
4. FAISS searches the existing vector index for the most similar book embeddings.
5. The service retrieves the matching book IDs and similarity scores.
6. The search results are returned through the REST API.

The main Node.js/Express backend can then use the returned book IDs to retrieve complete book records, including images and other related information, from the existing library backend.

This separation allows the AI service to focus on semantic retrieval while the existing backend remains responsible for the application's book data and business logic.

## Project Structure

```text
semantic-search-service/
│
├── data/
│   ├── books.index
│   └── book_mapping.json
│
├── .env
│
├── database.py
├── fetch_books.py
├── book_processor.py
├── generate_embeddings.py
├── build_index.py
├── semantic_search.py
├── main.py
│
└── requirements.txt
```

| File / Directory | Description |
|---|---|
| `data/` | Stores the generated FAISS index and book ID mapping. |
| `database.py` | Handles MySQL database connectivity. |
| `fetch_books.py` | Retrieves book records and their associated categories. |
| `book_processor.py` | Converts book information into descriptive text for embedding generation. |
| `generate_embeddings.py` | Generates vector embeddings using Sentence Transformers. |
| `build_index.py` | Builds and saves the FAISS vector index. |
| `semantic_search.py` | Handles query embedding generation and similarity-based retrieval. |
| `main.py` | Defines the FastAPI application and search endpoints. |
| `requirements.txt` | Contains the Python dependencies. |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd semantic-search-service
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the MySQL database connection.

Example:

```env
DB_HOST=localhost
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=your_library_database
DB_PORT=3306
```

Make sure the variable names match those expected by `database.py`.

### 5. Build the Semantic Search Index

Before starting the service, generate the embeddings and build the FAISS index.

Run:

```bash
python build_index.py
```

This process:

- Fetches the available books from MySQL.
- Generates embeddings using the Sentence Transformer model.
- Creates the FAISS vector index.
- Saves the index and book ID mapping inside the `data/` directory.

The pretrained model is downloaded automatically when it is first initialized.

**Note:** The indexing process should be executed whenever the indexed book information changes significantly, so the search results remain up to date.

### 6. Start the FastAPI Service

Run the application using Uvicorn:

```bash
uvicorn main:app --reload
```

The service will be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

For production deployment, run Uvicorn without the `--reload` option.

## API Documentation

### Base URL

```text
http://127.0.0.1:8000
```

### Health Check

**Endpoint:**

```http
GET /
```

Checks whether the semantic search service is accessible.

### Semantic Search

**Endpoint:**

```http
POST /search
```

**Request Body:**

```json
{
  "query": "Books about object-oriented programming",
  "top_k": 5
}
```

| Parameter | Type | Description |
|---|---|---|
| `query` | String | Natural language search query. |
| `top_k` | Integer | Maximum number of relevant results to retrieve. |

The service generates an embedding for the query and searches the FAISS index for the most relevant books.

The response includes the original query, the number of retrieved results, and the matching book information according to the service's current response schema.

## Similarity Search

The service uses `FAISS IndexFlatIP` to perform similarity searches.

Since both book embeddings and query embeddings are normalized, their inner product represents cosine similarity.

A higher similarity score indicates a closer semantic relationship between the query and the indexed book information.

The score is used internally to rank search results by relevance. It should not be interpreted directly as a percentage of relevance.

## Integration with the Library Management System

The semantic search service is designed to work alongside the existing Library Management System.

**Application stack:**

- Frontend: React.js
- Main Backend: Node.js and Express.js
- Database: MySQL
- AI Service: Python and FastAPI

The React frontend sends semantic search requests to the existing Express backend.

The Express backend communicates with the Python FastAPI service to retrieve matching book IDs. It then retrieves the complete book records from the existing library data layer.

This approach keeps the AI search functionality separate while allowing the frontend to reuse its existing book components and data structure.

## Future Improvements

Potential enhancements include:

- Automatic index updates when books are added, edited, or deleted.
- Background indexing for larger book collections.
- Semantic search filtering by category, author, and publication year.
- Hybrid search combining keyword-based and semantic search.
- Improved relevance through reranking models.
- Search result pagination.
- Docker-based deployment.
- Monitoring and performance optimization.

## License

This project is developed as part of a personal Library Management System project.