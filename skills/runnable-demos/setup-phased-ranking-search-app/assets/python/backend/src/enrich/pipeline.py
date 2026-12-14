from textwrap import shorten

from ..adapters.base import SourceRecord
from ..retrieval.embedding import embed_passages


class Document(SourceRecord):
    summary: str
    embedding: list[float]


def enrich(records: list[SourceRecord]) -> list[Document]:
    passages = [f"{record.title}. {record.text}" for record in records]
    return [
        Document.model_validate(
            {
                **record.model_dump(),
                "tags": sorted({tag.strip().casefold() for tag in record.tags if tag.strip()}),
                "summary": shorten(record.text, width=240, placeholder="…"),
                "embedding": vector,
            }
        )
        for record, vector in zip(records, embed_passages(passages), strict=True)
    ]
