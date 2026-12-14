# Contributing

Use [GitHub Issues](https://github.com/imranhabib/skills/issues) to report a bug or propose a new skill. For a bug, include the skill name, the prompt or steps you used, and what happened. For a new skill, describe the task it would help an agent complete.

## Submit a change

1. Fork the repository and create a branch for your change.
2. Keep the change focused. If the public skill list changes, update the [README](README.md).
3. For a starter recipe change, generate the app in a temporary directory and run `make setup` and `make eval`. If you change the app or its template, also run `make dev` and try the sample in the browser. Follow the skill's verification steps for expected results.
4. Open a pull request that explains the change and lists the checks you ran.

Maintainers with a local copy of the repository eval suite can run `python3 evals/skills/run.py standalone` from the repository root.
