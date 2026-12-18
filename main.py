from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from semantic_search import SemanticSearch

app = FastAPI(
    title="Library Semantic Search API",
    description="AI-powered semantic book search",
    version="1.0.0"
)

# Load the model and FAISS index once when the application starts.
search_engine = SemanticSearch()


class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)


@app.get("/")
def home():
    return {
        "message": "Library Semantic Search API is running"
    }


@app.post("/search")
def search_books(request: SearchRequest):

    try:
        results = search_engine.search(
            request.query,
            request.top_k
        )

        return {
            "query": request.query,
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while searching books"
        )

@app.post("/books/{book_id}/index")
def add_book_to_index(book_id: int):

    try:
        success = search_engine.add_book(book_id)

        if not success:
            raise HTTPException(
                status_code=404,
                detail=f"Book with ID {book_id} not found"
            )

        return {
            "message": "Book successfully added to search index",
            "book_id": book_id
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to add book to search index"
        )

@app.put("/books/{book_id}/index")
def update_book_in_index(book_id: int):

    try:
        success = search_engine.update_book(book_id)

        if not success:
            raise HTTPException(
                status_code=404,
                detail=f"Book with ID {book_id} not found"
            )

        return {
            "message": "Book index successfully updated",
            "book_id": book_id
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to update book index"
        )

@app.delete("/books/{book_id}/index")
def delete_book_from_index(book_id: int):

    try:
        success = search_engine.delete_book(book_id)

        if not success:
            raise HTTPException(
                status_code=404,
                detail=f"Book with ID {book_id} not found in index"
            )

        return {
            "message": "Book successfully removed from search index",
            "book_id": book_id
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to remove book from search index"
        )

