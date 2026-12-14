---
name: setup-semantic-search-app
description: Scaffold a Python app for semantic search over a small collection of JSON records. Use when a new app needs to find records by meaning and rank them in one pass with local embeddings and cosine similarity.
---

# Set up a semantic search app

Generate a working semantic search app with local embeddings, a simple frontend, and seeded evals.

- The app loads sample records from `records.json` and embeds them in memory at startup.
- FastEmbed runs locally without an API key.
- `GET /api/search` returns ranked records with cosine similarity scores.

## Process

The FastAPI template needs Python 3.12 or newer, `uv`, and Make. The first embedding run downloads model weights. See the [project README](assets/template/README.md), included in the generated app, for setup and usage.

1. Set `destination` to the requested path or `semantic-search-app` in the current workspace. Use a new or empty directory. Preserve existing project files and use a separate directory only if it fits the request.
2. Set `template` to [assets/template](assets/template/) relative to this `SKILL.md`. Copy the template contents, including dotfiles.

   ```sh
   mkdir -p "$destination" && cp -R "$template/." "$destination/"
   ```

### Verify the generated app

In the generated project:

1. Run `make setup` to install dependencies.
2. Run `make eval` to check that the deadline query ranks `filing-cutoff` first and the recording query ranks `hearing-audio` first.
3. Start `make dev` and check that the home page loads and `/api/search?q=When%20is%20my%20application%20due%3F` returns `filing-cutoff` first. If the default port is busy, use `make dev PORT=8001` or another free port. Stop the verification server unless the user asks to keep it running.
4. Report the absolute project path, check results, and any blockers. Start the startup code block with `cd "<absolute project path>"`, using the actual path and quoting it for the shell. Put `make dev` on the next line.

## Usage Examples

- “Set up a small app that searches a JSON file by meaning so people can find records even if they use different words.”
- “Build a Python semantic search demo with sample records and a page where I can try a few queries.”
- “I want to try local embeddings for search without an API key. Can you set up a simple demo that sorts the matches by similarity?”
