# Imran Habib's Skills

[![skills.sh](https://skills.sh/b/imranhabib/skills)](https://skills.sh/imranhabib/skills)

Agent skills that build small, runnable AI apps you can try in minutes.

Each skill scaffolds a working app with a browser demo, an API, and a local eval that checks the feature through that API. The apps are small on purpose: read them in one sitting, change them, and use them as the starting point for your own work. They run locally without an API key by default.

## Installation

### 1. Get the skills

<details>
<summary><strong>Claude Code</strong></summary>

```text
/plugin marketplace add imranhabib/skills
/plugin install imranhabib-skills@imranhabib
```

</details>

<details>
<summary><strong>Any other agent, or editable files</strong> (manual updates)</summary>

Run this from the project where you want to use the skills:

```sh
npx skills@latest add imranhabib/skills -a <agent>  # codex, cursor, opencode, windsurf, amp; omit -a to choose
```

When the installer asks which skills to take, include `setup-imran-habib-skills`. Add `--global` to make the skills available across your projects. To update, run `npx skills@latest update`, and re-run `add` to pick up new skills.

</details>

### 2. Run `/setup-imran-habib-skills`

Run it once on each machine. It will:

- Check for the tools the demos need: Python 3.12 or newer, uv, Make, Node.js 24.12 or newer, and npm
- Suggest an install command for each missing tool, and run it only after you approve it
- Tell you which demos are ready

With the Claude Code plugin, the full name is `/imranhabib-skills:setup-imran-habib-skills`.

### 3. Ask for a demo

Describe the app you want, for example:

> Build a small app that searches sample records by meaning using local embeddings.

The agent picks the matching skill, generates the app, and runs its checks. Each app supports `make setup`, `make dev`, and `make eval`.

## Reference

### Engineering

Scaffold small, runnable apps with a browser demo, an API, and a local eval.

- **[setup-semantic-search-app](./skills/engineering/setup-semantic-search-app/SKILL.md)**: Rank a small collection of records by meaning using local embeddings.
- **[setup-phased-ranking-search-app](./skills/engineering/setup-phased-ranking-search-app/SKILL.md)**: Ingest records into SQLite, score candidates with embeddings, and rerank the shortlist. Choose Python or Node.js.
- **[setup-document-extraction-app](./skills/engineering/setup-document-extraction-app/SKILL.md)**: Extract fields from a notice and show the exact source quote for each field.
- **[setup-reranking-app](./skills/engineering/setup-reranking-app/SKILL.md)**: Reorder a supplied list of candidates by relevance to a query.

## Contributing

See the [contribution guide](CONTRIBUTING.md) for reporting a problem, proposing a skill, or submitting a change.

## License

[MIT](LICENSE)
