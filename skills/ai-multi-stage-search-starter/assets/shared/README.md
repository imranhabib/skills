# Multi-stage AI Search Starter

Search a small public-source collection with three stages of retrieval and inspect how each stage affects the result. The sample records describe the National Hurricane Center and the USGS Earthquake Hazards Program. They are fixed examples for the demo.

## Start locally

Use Node.js 24.12 or newer, npm, and Make. For the Python backend, install [uv](https://docs.astral.sh/uv/) and use Python 3.12 or newer.

```sh
make setup
make dev
```

Open `http://localhost:8000` and try **Hurricane forecast** and **Recent earthquakes**. The first run downloads embedding model weights. The app builds and serves the React page and API on the same port. If port 8000 is occupied, run `make dev PORT=8001` and open `http://localhost:8001`. Restart `make dev` after frontend changes to rebuild the page.

## How search works

1. `make seed` loads `backend/data/seed.yaml` through the source adapter. Ingestion cleans each record, computes an embedding, and saves it to SQLite. Running it again updates rows with the same IDs.
2. `GET /api/search?q=Hurricane%20forecast` selects candidates from SQLite. Pass `category=weather` to see an optional SQL filter in action.
3. The embedding stage compares the query vector to the stored vectors and orders the candidates by similarity.
4. The reasoner reranks the shortlist and explains the results. Source links come from the stored records.

The default demo reasoner uses term matches and similarity scores. To try the OpenAI reranker, export `RERANK_MODE=llm`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in the shell before starting the app. `.env.example` lists the settings. Model-based reranking sends the query and shortlisted record details to OpenAI.

## Verify the pipeline

```sh
make eval
```

The eval seeds a temporary database and sends both example searches through the API in demo mode. It checks the first result and its source link against `evals/traces.yaml`. It runs without a dev server or an API key.
