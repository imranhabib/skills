from functools import lru_cache
from math import sqrt

from fastembed import TextEmbedding


@lru_cache(maxsize=1)
def embedding_model() -> TextEmbedding:
    return TextEmbedding(model_name="BAAI/bge-small-en-v1.5")


def embed_passages(passages: list[str]) -> list[list[float]]:
    if not passages:
        return []
    return [vector.tolist() for vector in embedding_model().passage_embed(passages)]


def embed_query(query: str) -> list[float]:
    return next(embedding_model().query_embed(query)).tolist()


def cosine_similarity(left: list[float], right: list[float]) -> float:
    denominator = sqrt(sum(value * value for value in left) * sum(value * value for value in right))
    if denominator == 0:
        return 0.0
    return sum(a * b for a, b in zip(left, right, strict=True)) / denominator
