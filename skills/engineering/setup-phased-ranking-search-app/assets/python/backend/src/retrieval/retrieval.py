from dataclasses import dataclass
from pathlib import Path

from ..db.store import select_candidates
from ..enrich.pipeline import Document
from .embedding import cosine_similarity, embed_query


@dataclass(frozen=True)
class Candidate:
    document: Document
    similarity: float


def retrieve(path: Path, query: str, category: str | None) -> list[Candidate]:
    # Layer 1 uses SQLite to narrow the candidate set.
    documents = select_candidates(path, category)
    if not documents:
        return []

    # Layer 2 compares the query embedding with the stored document vectors.
    query_vector = embed_query(query)
    candidates = [
        Candidate(document, cosine_similarity(query_vector, document.embedding))
        for document in documents
    ]
    return sorted(candidates, key=lambda candidate: -candidate.similarity)[:10]
