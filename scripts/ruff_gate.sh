#!/usr/bin/env bash
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
uv run --locked ruff check --fix --quiet --output-format concise >&2
status=$?
uv run --locked ruff format --quiet
[ "$status" -eq 0 ] || exit 2
