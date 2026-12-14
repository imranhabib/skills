# Agent Recipes

Skills for Codex and Claude Code that scaffold small, runnable AI projects. Each starter includes a local demo and an eval that exercises the feature through its API.

| Skill | What it builds |
| --- | --- |
| [setup-semantic-search-app](skills/setup-semantic-search-app/SKILL.md) | Search two in-memory records using local sentence embeddings and cosine similarity. |
| [setup-phased-ranking-search-app](skills/setup-phased-ranking-search-app/SKILL.md) | Ingest and enrich records, select candidates with SQLite, score them with embeddings, and rerank them. Choose Python or Node.js. |
| [setup-document-extraction-app](skills/setup-document-extraction-app/SKILL.md) | Read a short notice and return fields with exact quotes as evidence. |
| [setup-reranking-app](skills/setup-reranking-app/SKILL.md) | Score and reorder a supplied list of candidates against a query. |

## Use a recipe

Each folder under `skills/` is an independent install. From the repository root, link the whole recipe folder into your tool's personal skills directory so it can read the template and supporting files. These commands install the semantic search skill.

### Codex

```sh
mkdir -p ~/.agents/skills
ln -s "$PWD/skills/setup-semantic-search-app" ~/.agents/skills/setup-semantic-search-app
```

### Claude Code

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/setup-semantic-search-app" ~/.claude/skills/setup-semantic-search-app
```

For a project-only setup, put the link under that project's `.claude/skills/` directory. Run `/skills` in Claude Code to check which recipes it loaded. [Claude Code skills documentation](https://code.claude.com/docs/en/skills#choose-where-skills-load)

### Try a request

> Build a small app that searches sample records by meaning using local embeddings.

The skill copies a bundled template and verifies the generated app. Each project supports `make setup`, `make dev`, and `make eval`. See the generated README for setup, model downloads, and any optional provider configuration.

## Evaluate the recipes

The maintainer suite is kept locally in `evals/skills/`. If you have a local copy, run these commands from the repository root.

### Standalone installs

```sh
python3 evals/skills/run.py standalone
```

The runner copies just one skill at a time into a temporary workspace and generates the app from its bundled files. It checks for the expected files, runs `make setup` and `make eval`, and checks that `make dev` serves the home page. It covers all four recipes and both backends for the phased ranking app. The local checks need `make`, `uv`, and Node.js with npm. The first run may download dependencies and local model weights.

Add `--host codex` or `--host claude` to test explicit skill invocation through that CLI before running the same app checks.

### Cross-recipe routing

```sh
python3 evals/skills/run.py routing --host codex
python3 evals/skills/run.py routing --host claude
```

Each case installs all four recipes in a fresh workspace and sends a prompt without a skill name. The runner checks the recipe used in the tool trace and verifies the generated app. Use `--case semantic-search`, `--case phased-ranking-python`, `--case phased-ranking-node`, `--case document-extraction`, or `--case reranking` to run one case.

Host runs use real model calls. Codex can reuse file-based `codex login` credentials. For an isolated Claude Code run, provide `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` in the environment. The runner creates temporary CLI homes so personal skills and settings stay out of the test.

The Claude Code runner requires its Bash sandbox. [Claude Code sandbox setup](https://code.claude.com/docs/en/sandboxing)
