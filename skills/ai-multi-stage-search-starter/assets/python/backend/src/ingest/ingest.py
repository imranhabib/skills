from pathlib import Path

from ..adapters.base import SourceAdapter
from ..adapters.source.seed import SeedAdapter
from ..db.connect import BACKEND_DIR, DEFAULT_DB, initialize
from ..db.store import upsert_documents
from ..enrich.pipeline import enrich

SEED_PATH = BACKEND_DIR / "data" / "seed.yaml"


def ingest(adapter: SourceAdapter, db_path: Path) -> int:
    documents = enrich(adapter.fetch())
    initialize(db_path)
    upsert_documents(db_path, documents)
    return len(documents)


if __name__ == "__main__":
    count = ingest(SeedAdapter(SEED_PATH), DEFAULT_DB)
    print(f"Seeded {count} records in {DEFAULT_DB}")
