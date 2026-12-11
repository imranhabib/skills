# Agent Recipes

Skills for Codex and Claude Code that scaffold small, runnable AI projects. Each starter includes a local demo and an eval that exercises the feature through its API.

| Skill | What it builds |
| --- | --- |
| [ai-search-starter](skills/ai-search-starter/SKILL.md) | Search two in-memory records using local sentence embeddings and cosine similarity. |
| [ai-multi-stage-search-starter](skills/ai-multi-stage-search-starter/SKILL.md) | Ingest and enrich records, select candidates with SQLite, score them with embeddings, and rerank them. Choose Python or Node.js. |
| [ai-extract-starter](skills/ai-extract-starter/SKILL.md) | Read a short notice and return fields with exact quotes as evidence. |
| [ai-rerank-starter](skills/ai-rerank-starter/SKILL.md) | Score and reorder a supplied list of candidates against a query. |

## Use a recipe

Each folder under `skills/` is an independent install. From the repository root, link the whole recipe folder into your tool's personal skills directory so it can read the template and supporting files. These examples install the basic search starter.

### Codex

```sh
mkdir -p ~/.agents/skills
ln -s "$PWD/skills/ai-search-starter" ~/.agents/skills/ai-search-starter
```

Invoke it in Codex with a destination name.

```text
$ai-search-starter Create a project named semantic-search-demo.
```

### Claude Code

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/ai-search-starter" ~/.claude/skills/ai-search-starter
```

Invoke it at the Claude Code prompt.

```text
/ai-search-starter Create a project named semantic-search-demo.
```

For a project-only setup, put the link under that project's `.claude/skills/` directory. Run `/skills` in Claude Code to check which recipes it loaded. [Claude Code skills documentation](https://code.claude.com/docs/en/skills#choose-where-skills-load)

The skill copies a bundled template and verifies the generated app. Each project supports `make setup`, `make dev`, and `make eval`. See the generated README for setup, model downloads, and any optional provider configuration.

## Evaluate the recipes

The maintainer suite lives in [`evals/skills/`](evals/skills/). Run these commands from the repository root.

### Standalone installs

```sh
python3 evals/skills/run.py standalone
```

The runner copies just one skill at a time into a temporary workspace and generates the app from its bundled files. It checks for the expected files, runs `make setup` and `make eval`, and checks that `make dev` serves the home page. It covers all four recipes and both multi-stage backends. The local checks need `make`, `uv`, and Node.js with npm. The first run may download dependencies and local model weights.

Add `--host codex` or `--host claude` to test explicit skill invocation through that CLI before running the same app checks.

### Cross-recipe routing

```sh
python3 evals/skills/run.py routing --host codex
python3 evals/skills/run.py routing --host claude
```

Each case installs all four recipes in a fresh workspace and sends a prompt without a skill name. The runner checks the recipe used in the tool trace and verifies the generated app. Use `--case search`, `--case multi-stage-python`, `--case multi-stage-node`, `--case extract`, or `--case rerank` to run one case.

Host runs use real model calls. Codex can reuse file-based `codex login` credentials. For an isolated Claude Code run, provide `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` in the environment. The runner creates temporary CLI homes so personal skills and settings stay out of the test.

The Claude Code runner requires its Bash sandbox. [Claude Code sandbox setup](https://code.claude.com/docs/en/sandboxing)
