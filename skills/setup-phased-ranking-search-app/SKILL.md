---
name: setup-phased-ranking-search-app
description: Scaffold a Python or Node.js app for phased ranking or multi-stage retrieval. Use when a new search app needs record ingestion, SQLite candidate filtering, embedding scoring, and a final reranking pass.
---

# Set up a phased ranking search app

Generate a working phased ranking search app with ingestion, retrieval, a simple frontend, and seeded evals.

- The app ingests sample records from `backend/data/seed.yaml`.
- The demo reranker uses term matching and embedding scores without an API key.
- `GET /api/search` serves ranked results with source links and explanations.

## Process

Both templates need Node.js for scaffolding and the frontend. The Python template also needs `uv`. The first embedding run downloads model weights. See the [project README](assets/shared/README.md), included in the generated app, for exact requirements and optional OpenAI reranking.

1. Use the requested backend, `python` (FastAPI) or `node` (TypeScript and Fastify). Default to `python` when the user leaves the choice open. If the user explicitly requests an unsupported backend, ask which bundled option they want before scaffolding.
2. Set `destination` to the requested path or `phased-ranking-search-app` in the current workspace. Use a new or empty directory. Preserve existing project files and use a separate directory only if it fits the request.
3. Set `skill_dir` to the directory containing this `SKILL.md` and `backend` to `python` or `node`. Run the bundled [scaffold script](scripts/scaffold.mjs) to copy the selected backend and shared files together.

   ```sh
   node "$skill_dir/scripts/scaffold.mjs" "$destination" "$backend"
   ```

### Verify the generated app

In the generated project:

1. Run `make setup` to install dependencies.
2. Run `make eval` to check the top result and source link for both seeded queries in `evals/traces.yaml`.
3. Start `RERANK_MODE=demo make dev` to seed SQLite, build the frontend, and serve the app. Check that the home page loads and `/api/search?q=Hurricane%20forecast` returns `hurricane-forecast` first with its source link. If the default port is busy, use `RERANK_MODE=demo make dev PORT=8001` or another free port. Stop the verification server unless the user asks to keep it running.
4. Report the absolute project path, selected backend, check results, and any blockers. Start the startup code block with `cd "<absolute project path>"`, using the actual path and quoting it for the shell. Put `make dev` on the next line.

## Usage Examples

- “Set up a search app that loads documents, finds candidates with embeddings, and reranks the best matches.”
- “Build a Python search demo that filters by category, reranks the top matches, and shows where each result came from.”
- “Scaffold a phased ranking search with sample data and evals.”
- “I want to try search with a reranking step locally. Can you set up a demo that works without an API key?”
