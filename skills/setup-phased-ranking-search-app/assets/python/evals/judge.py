from typing import TypedDict

from backend.src.api.model import SearchResponse


class SearchCase(TypedDict):
    query: str
    expected_id: str
    expected_source_url: str


def judge(case: SearchCase, response: SearchResponse) -> None:
    query = case["query"]
    if response.query != query or response.mode != "demo":
        raise AssertionError(f"{query!r}: expected a demo response for the same query")
    if not response.results:
        raise AssertionError(f"{query!r}: expected a result")

    top = response.results[0]
    if top.id != case["expected_id"]:
        raise AssertionError(f"{query!r}: expected {case['expected_id']!r}, got {top.id!r}")
    if top.source_url != case["expected_source_url"] or not top.explanation.strip():
        raise AssertionError(f"{query!r}: expected the original source URL and a relevance explanation")
