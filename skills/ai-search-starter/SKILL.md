---
name: ai-search-starter
description: Scaffold a Python semantic search app for a small collection of JSON records. Use when a single stage of local embedding similarity is enough to retrieve and rank records.
---

# Scaffold semantic search

1. Choose a new project directory. Use the requested name or default to `semantic-search`. Resolve `assets/template` relative to this skill's `SKILL.md`.
2. Create the destination and copy the bundled template, including hidden files. Run `mkdir "$destination" && cp -R "$template/." "$destination/"` with those paths set. If the directory already exists, leave it in place and use a different destination only if that fits the request.
3. In the generated project, run `make setup` and `make eval`. Both paraphrased queries should return the expected top record. FastEmbed downloads its model weights on first use.
4. Start `make dev` and confirm the home page and `/api/search?q=When%20is%20my%20application%20due` respond. Use `make dev PORT=8001` or another free port if needed. Stop the verification server unless the user wants it left running.
5. Report the project location, verification results, any blockers, and `make dev` as the command to start the app.
