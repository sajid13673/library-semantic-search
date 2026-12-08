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