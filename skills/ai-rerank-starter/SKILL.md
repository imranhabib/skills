---
name: ai-rerank-starter
description: Scaffold a Python reranking app that takes a query and a list of already retrieved candidates, then reorders them with a local cross-encoder.
---

# Scaffold a reranker

1. Use the destination named by the user. Otherwise choose a new `rerank-app` directory in the current workspace. Create it with `mkdir` and copy `assets/template/.` from this skill only after creation succeeds. Resolve the template relative to this `SKILL.md`.
2. In the generated app, run `make setup` and `make eval`. The eval runs the supplied candidates through the API and checks that the relevant candidate moves to the top. The first run downloads local model weights.
3. Start `make dev` and check the home page. Use `make dev PORT=8001` or another free port when needed. Stop the verification server unless the user requests a running server.
4. Report the project path, verification results, any blockers, and `make dev` as the command to start the app.
