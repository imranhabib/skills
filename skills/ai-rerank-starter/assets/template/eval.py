from fastapi.testclient import TestClient

from app import app


def main():
    with TestClient(app) as client:
        example = client.get("/api/example")
        example.raise_for_status()
        payload = example.json()
        response = client.post("/api/rerank", json=payload)
        response.raise_for_status()
        ranked = response.json()

    assert payload["candidates"][0]["id"] != "2", "The relevant candidate must start below first."
    assert ranked[0]["id"] == "2", f"Expected candidate 2 first, got {ranked[0]['id']}."
    assert len(ranked) == len(payload["candidates"]), "Result count changed."
    original_text = {candidate["id"]: candidate["text"] for candidate in payload["candidates"]}
    ranked_text = {candidate["id"]: candidate["text"] for candidate in ranked}
    assert ranked_text == original_text, "The candidate identities or text changed."
    scores = [candidate["score"] for candidate in ranked]
    assert scores == sorted(scores, reverse=True), "Scores are out of order."
    print("PASS: The API promoted candidate 2 and preserved all candidates.")


if __name__ == "__main__":
    main()
