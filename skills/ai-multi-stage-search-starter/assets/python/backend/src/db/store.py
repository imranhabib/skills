import json
from contextlib import closing
from pathlib import Path

from ..enrich.pipeline import Document
from .connect import connect


def upsert_documents(path: Path, documents: list[Document]) -> None:
    with closing(connect(path)) as connection, connection:
        connection.executemany(
            """
            INSERT INTO documents (id, title, category, text, summary, source_url, tags, embedding)
            VALUES (:id, :title, :category, :text, :summary, :source_url, :tags, :embedding)
            ON CONFLICT(id) DO UPDATE SET
                title = excluded.title,
                category = excluded.category,
                text = excluded.text,
                summary = excluded.summary,
                source_url = excluded.source_url,
                tags = excluded.tags,
                embedding = excluded.embedding
            """,
            [
                {
                    **document.model_dump(),
                    "tags": json.dumps(document.tags),
                    "embedding": json.dumps(document.embedding),
                }
                for document in documents
            ],
        )


def select_candidates(path: Path, category: str | None) -> list[Document]:
    with closing(connect(path)) as connection:
        rows = connection.execute(
            """
            SELECT id, title, category, text, summary, source_url, tags, embedding
            FROM documents
            WHERE (? IS NULL OR category = ?)
            ORDER BY id
            LIMIT 50
            """,
            (category, category),
        ).fetchall()

    return [
        Document.model_validate(
            {**dict(row), "tags": json.loads(row["tags"]), "embedding": json.loads(row["embedding"])}
        )
        for row in rows
    ]
