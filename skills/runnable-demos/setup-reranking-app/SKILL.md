---
name: setup-reranking-app
description: Scaffold a Python app that reranks a supplied list of candidates with a local cross-encoder. Use when the user already has a query and candidates and wants to reorder them by relevance.
---

# Set up a reranking app

Generate a working reranking app with a simple frontend and a seeded eval.

- The demo uses an editable query and candidate list from `example.json`.
- A local MiniLM cross-encoder scores each query and candidate pair without an API key.
- `POST /api/rerank` returns every candidate with its original ID and text, ordered from highest to lowest score.

## Process

The FastAPI template needs Python 3.12 or newer, `uv`, and Make. The first run downloads model weights. See the [project README](assets/template/README.md), included in the generated app, for setup and usage.

1. Set `destination` to the requested path or `reranking-app` in the current workspace. Use a new or empty directory. Preserve existing project files and use a separate directory only if it fits the request.
2. Set `template` to [assets/template](assets/template/) relative to this `SKILL.md`. Copy the template contents, including dotfiles.

   ```sh
   mkdir -p "$destination" && cp -R "$template/." "$destination/"
   ```

### Verify the generated app

In the generated project:

1. Run `make setup` to install dependencies.
2. Run `make eval` to check that candidate `2` moves to first, every candidate keeps its ID and text, and scores are in descending order.
3. Start `make dev`. Check that the home page loads and the prefilled query ranks the passport renewal passage first. If the default port is busy, use `make dev PORT=8001` or another free port. Stop the verification server unless the user asks to keep it running.
4. Report the absolute project path, check results, and any blockers. Start the startup code block with `cd "<absolute project path>"`, using the actual path and quoting it for the shell. Put `make dev` on the next line.

## Usage Examples

- “Build a demo where I can paste a query and a list of passages, then see the passages ranked by relevance.”
- “I already have search results. Can you set up a local app that puts the best matches first?”
- “Set up a reranking API that scores a list of candidates and keeps their original IDs and text.”
