# Repository guidance for agents

- **Skill layout.** Put each skill in `skills/<collection>/<skill-name>/` with a `SKILL.md` whose `name` matches the directory. Keep each skill's bundled templates and scripts in that directory so it can be installed on its own.
- **Catalog.** Update the links and descriptions in the [root README](README.md) when adding, moving, renaming, or removing a skill. Leave `setup-imran-habib-skills` out of the Reference list, because the Installation section covers it.
- **Plugin manifest.** List each skill's path in the `skills` array of [.claude-plugin/plugin.json](.claude-plugin/plugin.json). Claude Code loads only the skills listed there. Run `claude plugin validate .` after you change it.
- **Examples.** Write usage examples as natural-language prompts that work across agents. Keep agent-specific installation instructions in the root README.
- **Verification.** For a runnable demo change, scaffold into a temporary directory and follow the skill's verification steps. See [CONTRIBUTING.md](CONTRIBUTING.md) for the local checks and pull request expectations.
