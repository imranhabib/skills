from fastapi.testclient import TestClient

from app import create_app


def main() -> None:
    complete = "Notice of public hearing\nAgency: Riverton Planning Office\nDeadline: June 15, 2027"
    incomplete = "Posted on June 2, 2027.\nAgency: Riverton Planning Office\nComments are welcome."
    agency = {"value": "Riverton Planning Office", "quote": "Agency: Riverton Planning Office"}

    with TestClient(create_app("demo")) as client:
        for source, deadline in (
            (complete, {"value": "June 15, 2027", "quote": "Deadline: June 15, 2027"}),
            (incomplete, None),
        ):
            response = client.post("/api/extract", json={"text": source})
            response.raise_for_status()
            assert response.json() == {
                "mode": "demo",
                "fields": {"agency": agency, "deadline": deadline},
            }, response.text

    print("PASS: API returns exact evidence and leaves a missing deadline null.")


if __name__ == "__main__":
    main()
