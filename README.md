# Skills

A collection of reusable skills for coding agents. Each skill includes instructions and the files it needs to run on its own.

## Installation

Install the full collection with the [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill). With Node.js 22.20 or newer, run this from the project where you want to use the skills.

```sh
npx skills@latest add imranhabib/skills --skill '*'
```

Choose your agent when prompted. Add `--global` to make the skills available across your projects, or use `--agent codex` or `--agent claude-code` to choose the agent from the command line.

To install from a local checkout, replace `imranhabib/skills` with the path to that checkout. Run `npx skills@latest update` to update skills installed from GitHub.

### Claude Code plugin

In Claude Code, add this repository as a plugin marketplace and install the plugin:

```text
/plugin marketplace add imranhabib/skills
/plugin install imranhabib-skills@imranhabib
```

On Claude Code 2.1.275 or newer, you can do both in one step:

```text
/plugin install imranhabib-skills --marketplace imranhabib/skills
```

The plugin skills are named with the plugin prefix, for example `/imranhabib-skills:setup-semantic-search-app`. Claude Code can also choose a skill when your request matches its description.

## Skills

### Runnable Demos

Scaffold small, runnable apps with a browser demo, an API, and a local eval. Each generated app includes its own setup and verification instructions.

| Skill | What it builds |
| --- | --- |
| [setup-semantic-search-app](skills/runnable-demos/setup-semantic-search-app/SKILL.md) | Rank a small collection of records by meaning using local embeddings. |
| [setup-phased-ranking-search-app](skills/runnable-demos/setup-phased-ranking-search-app/SKILL.md) | Ingest records into SQLite, score candidates with embeddings, and rerank the shortlist. Choose Python or Node.js. |
| [setup-document-extraction-app](skills/runnable-demos/setup-document-extraction-app/SKILL.md) | Extract fields from a notice and show the exact source quote for each field. |
| [setup-reranking-app](skills/runnable-demos/setup-reranking-app/SKILL.md) | Reorder a supplied list of candidates by relevance to a query. |

#### Install one demo

```sh
npx skills@latest add imranhabib/skills --skill setup-semantic-search-app
```

```sh
npx skills@latest add imranhabib/skills --skill setup-phased-ranking-search-app
```

```sh
npx skills@latest add imranhabib/skills --skill setup-document-extraction-app
```

```sh
npx skills@latest add imranhabib/skills --skill setup-reranking-app
```

## Contributing

See the [contribution guide](CONTRIBUTING.md) for reporting a problem, proposing a skill, or submitting a change.

## License

[MIT](LICENSE)
