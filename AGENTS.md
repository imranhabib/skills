# Repository guidance for agents

- **Skill layout.** Put each skill in `skills/<collection>/<skill-name>/` with a `SKILL.md` whose `name` matches the directory. Keep each skill's bundled templates and scripts in that directory so it can be installed on its own.
- **Catalog.** Update the links and descriptions in the [root README](README.md) when adding, moving, renaming, or removing a skill.
- **Examples.** Write usage examples as natural-language prompts that work across agents. Keep agent-specific installation instructions in the root README.
- **Verification.** For a starter recipe change, scaffold into a temporary directory and follow the skill's verification steps. See [CONTRIBUTING.md](CONTRIBUTING.md) for the local checks and pull request expectations.
