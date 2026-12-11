from pathlib import Path
from tempfile import TemporaryDirectory

import yaml
from fastapi.testclient import TestClient

from backend.src.adapters.source.seed import SeedAdapter
from backend.src.api.model import SearchResponse
from backend.src.ingest.ingest import SEED_PATH, ingest
from backend.src.main import create_app

from .judge import SearchCase, judge


def main() -> None:
    traces = Path(__file__).with_name("traces.yaml")
    cases: list[SearchCase] = yaml.safe_load(traces.read_text(encoding="utf-8"))["cases"]
    with TemporaryDirectory() as temporary_directory:
        db_path = Path(temporary_directory) / "eval.sqlite3"
        ingest(SeedAdapter(SEED_PATH), db_path)
        with TestClient(create_app(db_path, mode="demo")) as client:
            for case in cases:
                response = client.get("/api/search", params={"q": case["query"]})
                response.raise_for_status()
                judge(case, SearchResponse.model_validate(response.json()))
                print(f"PASS: {case['query']} → {case['expected_id']}")


if __name__ == "__main__":
    main()
