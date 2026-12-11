from pathlib import Path

from .reasoner import Ranked, RerankMode, rerank
from .retrieval import retrieve


def search(path: Path, query: str, category: str | None, mode: RerankMode) -> Ranked:
    return rerank(query, retrieve(path, query, category), mode)
