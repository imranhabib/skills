from typing import Protocol
from urllib.parse import urlsplit

from pydantic import BaseModel, field_validator


class SourceRecord(BaseModel):
    id: str
    title: str
    category: str
    text: str
    source_url: str
    tags: list[str]

    @field_validator("source_url")
    @classmethod
    def validate_source_url(cls, value: str) -> str:
        parsed = urlsplit(value)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("source_url must be an HTTP or HTTPS URL")
        return value


class SourceAdapter(Protocol):
    def fetch(self) -> list[SourceRecord]: ...
