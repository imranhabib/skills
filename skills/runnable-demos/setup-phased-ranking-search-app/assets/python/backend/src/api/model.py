from typing import Literal

from pydantic import BaseModel


class SearchResult(BaseModel):
    id: str
    title: str
    summary: str
    source_url: str
    explanation: str


class SearchResponse(BaseModel):
    query: str
    mode: Literal["demo", "llm"]
    results: list[SearchResult]
