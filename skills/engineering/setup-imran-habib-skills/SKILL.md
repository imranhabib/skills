---
name: setup-imran-habib-skills
description: Check that this machine has the tools the runnable demo skills need (Python 3.12+, uv, Make, Node.js 24.12+, npm) and help install any that are missing. Run once before first use of the other skills.
disable-model-invocation: true
---

# Set up Imran Habib's skills

Check the tools that the runnable demo skills need, and help the user install what is missing. This skill writes no project files.

| Tool | Needed by |
| --- | --- |
| uv, Python 3.12 or newer, Make | Every Python demo |
| Node.js 24.12 or newer, npm | `setup-phased-ranking-search-app`, for both backends: it scaffolds with Node.js and builds a React frontend |

## Process

1. Set `skill_dir` to the directory containing this `SKILL.md`, and run the bundled [check script](scripts/check-tools.sh):

   ```sh
   sh "$skill_dir/scripts/check-tools.sh"
   ```

   It prints one line per tool with the required version, the version found, and a state of `ok`, `missing`, or `too-old`. On Windows without a POSIX shell, run `uv --version`, `python --version`, `make --version`, `node --version`, and `npm --version` instead, and compare them with the table above.

2. If every state is `ok`, tell the user that all the demo skills are ready, and stop.

3. Otherwise, show the results and propose one install command for each tool that is not `ok`. Match the command to the operating system and to a package manager that is already installed. Prefer these sources:

   - **uv**: Homebrew (`brew install uv`) or the [official installer](https://docs.astral.sh/uv/getting-started/installation/).
   - **Python**: with uv installed, `uv python install 3.12`. The demos use the Python that uv manages, so the system Python can stay as it is.
   - **Make**: on macOS, `xcode-select --install`. On Linux, the `make` package, for example `sudo apt install make`.
   - **Node.js and npm**: a version manager that is already installed, such as `fnm`, `nvm`, or `volta`. Otherwise Homebrew (`brew install node`) or the installer from [nodejs.org](https://nodejs.org/). npm comes with Node.js.

   If the user only wants some of the demos, say which tools they can skip.

4. Run an install command only after the user approves that command. Commands that need `sudo` or that open a system dialog, such as `xcode-select --install`, may need the user to run them in their own terminal: give the exact command and wait for them.

5. Run the check script again and report the final results. Name any demo skill that still cannot run, and the tool it is missing.
