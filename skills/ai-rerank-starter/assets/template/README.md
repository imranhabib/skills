# Rerank Starter

Supply a search query and a list of candidate texts. A local cross-encoder scores each query and candidate pair, then returns the same candidate IDs and texts in descending score order.

## Run locally

Use Python 3.12 or newer, [uv](https://docs.astral.sh/uv/), and Make.

```sh
make setup
make dev
```

Open `http://localhost:8000` and run the prefilled example or edit its query and candidates. Use `make dev PORT=8001` if you need another port. The first run downloads the MiniLM reranking model. Inference runs locally without an API key.

## Verify

```sh
make eval
```

The eval sends the fixture to `POST /api/rerank` and checks that the correct candidate moves from second to first and that the response preserves every candidate ID and its text. It runs without a separate dev server.
