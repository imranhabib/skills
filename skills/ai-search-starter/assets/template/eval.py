from fastapi.testclient import TestClient

from app import app


def main():
    cases = {
        "When is my application due?": "filing-cutoff",
        "Where can I listen to the public meeting?": "hearing-audio",
    }
    with TestClient(app) as client:
        for query, expected_id in cases.items():
            response = client.get("/api/search", params={"q": query})
            response.raise_for_status()
            results = response.json()["results"]
            actual_id = results[0]["id"] if results else None
            if actual_id != expected_id:
                raise SystemExit(f"FAIL {query!r} expected {expected_id}, got {actual_id}")
            print(f"PASS {query!r} → {expected_id}")


if __name__ == "__main__":
    main()
