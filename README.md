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
- **Dynamic Vector Indexing:** Supports adding, updating, and deleting individual book embeddings without rebuilding the entire index.
- **ID-Based Vector Management:** Uses FAISS `IndexIDMap2` to associate vector embeddings directly with database book IDs.
- **Idempotent Indexing Operations:** Supports safely repeating indexing requests without unnecessarily creating duplicate vectors.
- **MySQL Integration:** Retrieves book information from the existing library database.
- **REST API:** Exposes semantic search and dynamic indexing functionality through FastAPI.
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
| FAISS | Vector similarity search and indexing |
| IndexIDMap2 | Managing vectors using custom book IDs |
| MySQL | Book data storage |
| NumPy | Numerical operations |
| Uvicorn | ASGI server |
| python-dotenv | Environment configuration |

## Architecture

The semantic search service operates independently of the main library backend.

It is responsible for generating embeddings, maintaining the FAISS vector index, and retrieving semantically relevant book IDs.

The main Node.js/Express backend handles application business logic, book CRUD operations, and communication with the AI service.

### Initial Index Building

When the service is initialized for the first time, a searchable vector index is generated from the existing book collection.

1. Connects to the MySQL database.
2. Retrieves book information, including titles, authors, publishers, publication years, categories, and summaries.
3. Processes the retrieved information into descriptive text.
4. Generates vector embeddings using Sentence Transformers.
5. Normalizes the embeddings.
6. Creates a FAISS `IndexIDMap2` index.
7. Associates each embedding with its corresponding database book ID.
8. Saves the FAISS index to disk.

### Semantic Search Process

When a user submits a semantic search query:

1. The FastAPI service receives the search request.
2. The query is converted into an embedding using the same Sentence Transformer model.
3. The query embedding is normalized.
4. FAISS searches the existing vector index for the most similar book embeddings.
5. The service retrieves matching book IDs and similarity scores.
6. The search results are returned through the REST API.

The main Node.js/Express backend uses the returned book IDs to retrieve complete book records, including images and other related information, from the existing library database.

### Dynamic Indexing Process

The service also supports automatic updates to the FAISS index when books are created, updated, or deleted in the Library Management System.

The indexing operations are triggered by the main backend through dedicated FastAPI endpoints.

**Adding a book:**

1. The backend sends a request containing the book ID.
2. The AI service retrieves the latest book information from MySQL.
3. The book information is processed into descriptive text.
4. A new embedding is generated.
5. The embedding is added to the FAISS index using the database book ID.
6. The updated index is saved to disk.

**Updating a book:**

1. The backend sends an update request containing the book ID.
2. The AI service retrieves the latest book information.
3. A new embedding is generated.
4. The existing vector associated with the book ID is replaced.
5. The updated index is saved to disk.

**Deleting a book:**

1. The backend sends a delete request containing the book ID.
2. The corresponding vector is removed from the FAISS index.
3. The updated index is saved to disk.

These operations allow individual book embeddings to be maintained without rebuilding the entire vector index.

## Project Structure

```text
semantic-search-service/
│
├── data/
│   └── books.index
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
| `data/` | Stores the generated FAISS vector index. |
| `database.py` | Handles MySQL database connectivity. |
| `fetch_books.py` | Retrieves book records and their associated categories. |
| `book_processor.py` | Converts book information into descriptive text for embedding generation. |
| `generate_embeddings.py` | Generates vector embeddings using Sentence Transformers. |
| `build_index.py` | Builds and saves the initial FAISS vector index. |
| `semantic_search.py` | Handles query embedding generation, similarity retrieval, and dynamic index operations. |
| `main.py` | Defines the FastAPI application and its API endpoints. |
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

### 5. Build the Initial Semantic Search Index

Before starting the service, generate the embeddings and build the initial FAISS index.

Run:

```bash
python build_index.py
```

This process:

- Fetches the available books from MySQL.
- Generates embeddings using the Sentence Transformer model.
- Creates a FAISS `IndexIDMap2` vector index.
- Associates each vector with its corresponding database book ID.
- Saves the index inside the `data/` directory.

The pretrained model is downloaded automatically when it is first initialized.

**Note:** The initial index-building process is required when setting up the service for the first time or rebuilding the index from the database. Individual book changes are handled through the dynamic indexing API endpoints.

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

### 1. Health Check

**Endpoint:**

```http
GET /
```

Checks whether the semantic search service is accessible.

### 2. Semantic Search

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

The response includes the matching book IDs and similarity scores according to the service's response schema.

### 3. Add a Book to the Index

**Endpoint:**

```http
POST /books/{book_id}/index
```

Adds a book's embedding to the FAISS vector index.

**Example:**

```http
POST /books/161/index
```

The service retrieves the book information from MySQL, generates its embedding, and adds it to the index using its database ID.

### 4. Update a Book in the Index

**Endpoint:**

```http
PUT /books/{book_id}/index
```

Updates the vector embedding associated with an existing book.

**Example:**

```http
PUT /books/161/index
```

The service retrieves the latest book information, generates a new embedding, and replaces the existing vector.

### 5. Delete a Book from the Index

**Endpoint:**

```http
DELETE /books/{book_id}/index
```

Removes a book's vector embedding from the FAISS index.

**Example:**

```http
DELETE /books/161/index
```

The corresponding vector is removed using the book's database ID.

## Similarity Search

The service uses FAISS `IndexIDMap2` with an inner-product index to perform similarity searches.

Since both book embeddings and query embeddings are normalized, their inner product represents cosine similarity.

A higher similarity score indicates a closer semantic relationship between the query and the indexed book information.

The score is used to rank search results by relevance. It should not be interpreted directly as a percentage of relevance.

## Integration with the Library Management System

The semantic search service is designed to work alongside the existing Library Management System.

**Application stack:**

- Frontend: React.js
- Main Backend: Node.js and Express.js
- Database: MySQL
- AI Service: Python and FastAPI

### Semantic Search Integration

The React frontend sends semantic search requests to the existing Express backend.

The Express backend communicates with the Python FastAPI service to retrieve matching book IDs and similarity scores.

It then retrieves the complete book records from the existing library data layer.

### Automatic Index Synchronization

The backend uses the **Transactional Outbox Pattern** to synchronize book changes with the AI service.

The workflow is:

```text
Book CRUD Operation
        |
        v
Database Transaction
        |
        v
BookIndexEvent
        |
        v
Background Indexing Worker
        |
        v
Semantic Search API
        |
        v
FAISS Vector Index
```

When a book is created, updated, or deleted:

1. The backend performs the corresponding database operation.
2. An indexing event is created within the same database transaction.
3. The background worker processes pending events asynchronously.
4. The worker communicates with the appropriate FastAPI indexing endpoint.
5. The AI service updates the FAISS index.

The backend also implements retry mechanisms, failure handling, stale-event recovery, and per-book event ordering to improve the reliability of synchronization.

This architecture keeps AI indexing independent of the main CRUD operations while ensuring that changes to the library database are reflected in semantic search.

## Future Improvements

Potential enhancements include:

- Hybrid search combining keyword-based and semantic search.
- Semantic search filtering by category, author, and publication year.
- Improved relevance through reranking models.
- Search result pagination.
- Atomic FAISS index persistence.
- Index corruption detection and automatic rebuilding.
- Vector index consistency checks against MySQL.
- Docker-based deployment.
- Monitoring and performance optimization.

## License

This project is developed as part of a personal Library Management System project.