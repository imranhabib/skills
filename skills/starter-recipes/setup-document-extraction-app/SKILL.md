---
name: setup-document-extraction-app
description: Scaffold a Python document extraction app. Use when a new app needs to pull structured fields from supplied text and show an exact quote for each value.
---

# Set up a document extraction app

Generate a working document extraction app with a FastAPI backend, a page for pasting notices, and seeded evals.

- `POST /api/extract` returns the issuing agency and submission deadline with exact source quotes. Missing fields are `null`.
- The default demo reads labeled `Agency` and `Deadline` lines without an API key.
- Optional OpenAI extraction reads prose and checks the returned values and quotes against the input.

## Process

The FastAPI template needs Python 3.12 or newer, `uv`, and Make. See the [project README](assets/template/README.md), included in the generated app, for setup and optional OpenAI extraction.

1. Set `destination` to the requested path or `document-extraction-app` in the current workspace. Use a new or empty directory. Preserve existing project files and use a separate directory only if it fits the request.
2. Set `template` to [assets/template](assets/template/) relative to this `SKILL.md`. Copy the template contents, including dotfiles.

   ```sh
   mkdir -p "$destination" && cp -R "$template/." "$destination/"
   ```

### Verify the generated app

In the generated project:

1. Run `make setup` to install dependencies.
2. Run `make eval` to check exact values and quotes for a complete notice and a `null` deadline for a notice with only a posting date.
3. Start `EXTRACT_MODE=demo make dev`. Check that the home page loads and the prefilled notice returns Riverton Planning Office and June 15, 2027 with their exact source quotes. If the default port is busy, use `EXTRACT_MODE=demo make dev PORT=8001` or another free port. Stop the verification server unless the user asks to keep it running.
4. Report the absolute project path, check results, and any blockers. Start the startup code block with `cd "<absolute project path>"`, using the actual path and quoting it for the shell. Put `make dev` on the next line.

## Usage Examples

- “Build a small app where I can paste a public notice and see who issued it and when submissions are due.”
- “Set up a document extraction demo that shows the exact words in the notice behind each field.”
- “I want to extract the agency and deadline from labeled notices locally. Can you set up an app I can try without an API key?”
- “Scaffold an extraction API and add a check that a posting date alone leaves the deadline blank.”
