from pathlib import Path

import yaml

from ..base import SourceRecord


class SeedAdapter:
    def __init__(self, path: Path) -> None:
        self.path = path

    def fetch(self) -> list[SourceRecord]:
        contents = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        return [SourceRecord.model_validate(record) for record in contents["records"]]
