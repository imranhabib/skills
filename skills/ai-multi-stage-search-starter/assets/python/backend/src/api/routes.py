from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from ..retrieval.coordinator import search
from ..retrieval.reasoner import RerankError, RerankMode
from .model import SearchResponse, SearchResult


def search_routes(db_path: Path, mode: RerankMode) -> APIRouter:
    router = APIRouter(prefix="/api")

    @router.get("/search")
    def get_search(
        q: Annotated[str, Query(min_length=1, max_length=300)],
        category: str | None = None,
    ) -> SearchResponse:
        query = q.strip()
        if not query:
            raise HTTPException(status_code=422, detail="Enter a search query.")
        try:
            ranked = search(db_path, query, category, mode)
        except RerankError as error:
            raise HTTPException(status_code=502, detail=str(error)) from error

        return SearchResponse(
            query=query,
            mode=mode,
            results=[
                SearchResult(
                    id=candidate.document.id,
                    title=candidate.document.title,
                    summary=candidate.document.summary,
                    source_url=candidate.document.source_url,
                    explanation=explanation,
                )
                for candidate, explanation in ranked
            ],
        )

    return router
