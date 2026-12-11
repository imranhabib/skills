---
name: ai-extract-starter
description: Scaffold a Python extraction app that turns a supplied document into named fields with exact supporting quotes. Use when the app should return structured data from the document text.
---

# Scaffold a structured extraction app

1. Use the requested project location or a new `ai-extract-app` subdirectory. Create that directory and copy the contents of `assets/template/` into it, including dotfiles. Resolve the template relative to this `SKILL.md`. If the target exists, preserve its contents and use a new directory when that fits the request.
2. In the generated project, run `make setup` and `make eval`. Start `make dev` and load the home page. Submit the prefilled notice and check that the response includes the agency and source quote. Use `make dev PORT=8001` or another free port when needed. Stop the verification server unless the user wants it left running.
3. Report the project location, check results, any blockers, and `make dev` as the startup command. The demo handles labeled lines without credentials. The generated README explains how to enable OpenAI structured extraction for prose.
