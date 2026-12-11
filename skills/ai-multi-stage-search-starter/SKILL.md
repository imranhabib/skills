---
name: ai-multi-stage-search-starter
description: Scaffold a Python or Node.js search app that ingests documents into SQLite and ranks results in stages. Use when retrieval needs SQLite candidate filtering, embedding scoring, and a separate reranking stage.
---

# Scaffold a multi-stage search app

1. Use the backend requested by the user. The bundled choices are `python` (FastAPI) and `node` (TypeScript and Fastify). Default to Python when the user leaves the backend open. If they explicitly request another backend, explain which templates are available before choosing one.
2. Use the requested destination. Otherwise, create a `multi-stage-search-app` subdirectory of the current workspace. Use a new or empty directory. If a destination contains project files, leave them in place and use a separate directory only when that still matches the request.
3. Run `node <skill-directory>/scripts/scaffold.mjs <destination> <python|node>`. Resolve the script relative to this skill's `SKILL.md`. Copy the bundled assets through this script so the shared frontend, fixtures, and lockfiles stay in sync.
4. In the generated project, run `make setup` and `make eval`. Start `make dev`, which seeds the database and builds the frontend. Check the home page and `/api/search?q=Hurricane%20forecast`. Use `make dev PORT=8001` or another free port when needed. Stop the verification server afterward unless the user wants it left running. Report any verification step that could not run.
5. Tell the user the project location, chosen backend, verification results, and how to start it with `make dev`. The demo reranker runs without an API key. The first embedding run downloads local model weights. See the generated `README.md` for enabling model-based reranking.
