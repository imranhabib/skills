#!/bin/sh
# Check the tools that the runnable demo skills need.
# Prints one line per tool. Exits 1 if a required tool is missing or too old.

status=0

# Print "ok" when version $1 is at least $2 (both in X.Y or X.Y.Z form).
at_least() {
  printf '%s\n%s\n' "$2" "$1" | sort -t. -k1,1n -k2,2n -k3,3n -C
}

report() {
  # $1 tool, $2 required, $3 found, $4 state
  printf '%-8s %-10s %-24s %s\n' "$1" "$2" "$3" "$4"
  [ "$4" = "ok" ] || status=1
}

version_of() {
  "$@" 2>/dev/null | grep -Eo '[0-9]+\.[0-9]+(\.[0-9]+)?' | head -n 1
}

printf '%-8s %-10s %-24s %s\n' TOOL REQUIRED FOUND STATE

if command -v uv >/dev/null 2>&1; then
  report uv any "$(version_of uv --version)" ok
else
  report uv any "-" missing
fi

python_version=$(version_of python3 --version)
if [ -n "$python_version" ] && at_least "$python_version" 3.12; then
  report python 3.12+ "$python_version" ok
elif command -v uv >/dev/null 2>&1 && uv python find '>=3.12' >/dev/null 2>&1; then
  report python 3.12+ "managed by uv" ok
elif [ -n "$python_version" ]; then
  report python 3.12+ "$python_version" too-old
else
  report python 3.12+ "-" missing
fi

if command -v make >/dev/null 2>&1; then
  report make any "$(version_of make --version)" ok
else
  report make any "-" missing
fi

node_version=$(version_of node --version)
if [ -z "$node_version" ]; then
  report node 24.12+ "-" missing
elif at_least "$node_version" 24.12; then
  report node 24.12+ "$node_version" ok
else
  report node 24.12+ "$node_version" too-old
fi

if command -v npm >/dev/null 2>&1; then
  report npm any "$(version_of npm --version)" ok
else
  report npm any "-" missing
fi

exit "$status"
