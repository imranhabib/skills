import argparse
import json
import os
from pathlib import Path
import re
import shutil
import signal
import socket
import subprocess
import tempfile
import time
from urllib.error import URLError
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "skills"
CASES = json.loads((HERE / "cases.json").read_text())
RECIPE_NAMES = {skill.parent.name for skill in SKILLS.glob("*/SKILL.md")}


def stop(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=5)
    except ProcessLookupError:
        pass
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()


def run(command, directory, *, env=None, timeout=300):
    with subprocess.Popen(
        command, cwd=directory, env=env, start_new_session=True,
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True,
    ) as process:
        try:
            output, errors = process.communicate(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            stop(process)
            raise
        if process.returncode:
            raise RuntimeError(f"{command[0]} exited {process.returncode}\n{output}\n{errors}")
        return output


def check_app(project, case):
    paths = [".gitignore", "Makefile", "README.md", *case["files"]]
    missing = [path for path in paths if not (project / path).is_file()]
    if missing:
        raise RuntimeError(f"Missing generated files: {', '.join(missing)}")

    env = os.environ | {"EXTRACT_MODE": "demo", "RERANK_MODE": "demo"}
    run(["make", "setup"], project, env=env)
    run(["make", "eval"], project, env=env)

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
    with tempfile.TemporaryFile(mode="w+t") as log, subprocess.Popen(
        ["make", "dev", f"PORT={port}"], cwd=project, env=env,
        start_new_session=True, stdout=log, stderr=subprocess.STDOUT,
    ) as server:
        try:
            deadline = time.monotonic() + 120
            while server.poll() is None and time.monotonic() < deadline:
                try:
                    with urlopen(f"http://127.0.0.1:{port}/", timeout=2) as response:
                        if f"<title>{case['title']}</title>" in response.read().decode():
                            return
                except (URLError, TimeoutError):
                    pass
                time.sleep(0.25)
            log.seek(0)
            raise RuntimeError(f"Expected home page title: {case['title']}\n{log.read()}")
        finally:
            stop(server)


def scaffolded_skills(command, names):
    copied = re.search(r"\b(?:cp|ditto|rsync|copytree|cpSync)\b", command)
    ran_node = re.search(r"\bnode\b", command)
    return {
        name for name in names
        if (copied and f"{name}/assets/template" in command)
        or (ran_node and f"{name}/scripts/scaffold.mjs" in command)
    }


def selected_skills(trace, host, suite, names):
    selected = set()
    calls = {}
    for line in trace.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if host == "codex":
            item = event.get("item", {})
            if event.get("type") != "item.completed" or item.get("type") != "command_execution":
                continue
            if item.get("exit_code") != 0:
                continue
            command = item["command"]
            output = item.get("aggregated_output", "")
            selected.update(scaffolded_skills(command, names))
            selected.update(name for name in names if
                            f"{name}/SKILL.md" in command and f"name: {name}\n" in output)
            continue

        if event.get("type") == "user":
            result = event.get("tool_use_result")
            if isinstance(result, dict) and result.get("success"):
                name = result.get("commandName")
                if name in names:
                    selected.add(name)
            if suite == "standalone":
                for block in event.get("message", {}).get("content", []):
                    if block.get("type") == "tool_result" and not block.get("is_error"):
                        selected.update(calls.get(block["tool_use_id"], set()))
        # An explicit Claude slash invocation loads the skill before the first model call.
        if suite == "standalone" and event.get("type") == "assistant":
            for block in event["message"]["content"]:
                if block.get("type") == "tool_use" and block.get("name") == "Bash":
                    calls[block["id"]] = scaffolded_skills(block["input"]["command"], names)
    return selected


def run_agent(host, work, home, prompt):
    home.mkdir()
    env = os.environ | {"HOME": str(home), "XDG_CONFIG_HOME": str(home / ".config")}
    if host == "codex":
        config = home / ".codex"
        config.mkdir()
        auth = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
        if auth.is_file():
            shutil.copyfile(auth, config / "auth.json")
            (config / "auth.json").chmod(0o600)
        env["CODEX_HOME"] = str(config)
        command = ["codex", "-a", "never", "exec", "--json", "--ephemeral",
                   "--ignore-user-config", "--ignore-rules", "--sandbox", "workspace-write"]
    else:
        env["CLAUDE_CONFIG_DIR"] = str(home / ".claude")
        settings = json.dumps({"sandbox": {
            "enabled": True, "autoAllowBashIfSandboxed": True,
            "allowUnsandboxedCommands": False, "failIfUnavailable": True,
        }})
        command = ["claude", "--print", "--verbose", "--output-format", "stream-json",
                   "--no-session-persistence", "--setting-sources", "project,local",
                   "--strict-mcp-config", "--settings", settings,
                   "--tools", "Bash,Read,Glob,Grep,Skill"]
    run(["git", "init", "-q"], work)
    return run([*command, "--", prompt], work, env=env)


def evaluate(case, suite, host):
    expected = case["skill"]
    names = RECIPE_NAMES if suite == "routing" else {expected}
    with tempfile.TemporaryDirectory(prefix="agent-recipes-") as directory:
        root = Path(directory).resolve()
        work = root / "workspace"
        install = work / {"codex": ".agents/skills", "claude": ".claude/skills"}.get(host, "skills")
        for name in names:
            shutil.copytree(SKILLS / name, install / name)
        project = work / "demo"

        if host:
            prompt = case["prompt"] + " Put the starter as-is in a new directory named demo. I will run setup and checks afterward."
            if suite == "standalone":
                prefix = {"codex": "$", "claude": "/"}[host]
                prompt = f"{prefix}{expected} {prompt}"
            trace = run_agent(host, work, root / "home", prompt)
            selected = selected_skills(trace, host, suite, names)
            if selected != {expected}:
                raise RuntimeError(f"Expected {expected} in the trace, saw {', '.join(sorted(selected)) or 'no recipe'}")
        else:
            skill = install / expected
            if "backend" in case:
                run(["node", str(skill / "scripts/scaffold.mjs"), str(project), case["backend"]], work)
            else:
                shutil.copytree(skill / "assets/template", project)

        shutil.rmtree(install)
        check_app(project, case)


def main():
    parser = argparse.ArgumentParser(description="Evaluate recipe isolation and routing.")
    parser.add_argument("suite", choices=("standalone", "routing"))
    parser.add_argument("--host", choices=("codex", "claude"))
    parser.add_argument("--case", choices=CASES)
    args = parser.parse_args()
    if args.suite == "routing" and not args.host:
        parser.error("routing requires --host")
    uncovered = RECIPE_NAMES ^ {case["skill"] for case in CASES.values()}
    if uncovered:
        parser.error(f"Recipe folders and cases differ for: {', '.join(sorted(uncovered))}")

    failed = False
    for name in [args.case] if args.case else CASES:
        print(f"Running {args.suite} / {args.host or 'local'} / {name}", flush=True)
        try:
            evaluate(CASES[name], args.suite, args.host)
        except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
            print(f"FAIL {name}\n{error}", flush=True)
            failed = True
        else:
            print(f"PASS {name}", flush=True)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
