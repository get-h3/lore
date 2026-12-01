# README-13 evidence — lore README health sweep 2026-12-01

Lane: lore-readme (scheduler tick lore-readme-2026-12-01-21-03-21)
Audited tip: 8d0066f5c67a99092daab33acd137b4a8ac8c97a (origin/main parity verified pre-sweep)
README.md content sha256: 716fcf7e6c15865798b05abbda4b3baf6276a043253aff209cbe671073773d8f

## Finding (P5 — doc severity P5 by Bane ruling 2026-09-30)

README.md:417-418 says the read-only lint's `--format` flag renders the report
"as JSON or markdown **instead of the default table**". The tool has no table
format for `validate`, and its default is JSON:

- `uv run python -m lore validate --help` prints
  `--format {json,md}  output format (default: json)` (captured in
  `validate-default.txt`, first command, rc=0).
- `uv run python -m lore validate` with no flags prints a JSON array
  (captured in `validate-default.txt`, second command, rc=0) — not a table.
- Source: `lore/__main__.py:881` and `:903` both declare
  `help="output format (default: json)"` for the validate-format arguments.

Supported side: the tool's actual behavior (default json, no table option).
Fix direction: reword README.md:417-418 to say the flag renders JSON or
markdown "instead of the default JSON". Do not add a table format unless the
product wants one.

Exact probes (frozen in `validate-default.txt`, sha256
b4eda5df95961eb6bb2e490ec541d4901ec48bc935e88e659a53f23f7e51f3f9):

    $ uv run python -m lore validate --help
    usage: lore validate [-h] [--class CLASS_ID] [--format {json,md}] [--execute]
    ...
      --format {json,md}  output format (default: json)

    $ uv run python -m lore validate
    [
      {
        "class_id": "gateway-drain-window",
        "mode": "plan",
        ...

## Scope of this sweep

All documented commands in README.md were executed at the audited tip and
matched their promised output except this finding and README-14: match /
match --explain / compile / consult (json + text + --failure, both match and
no-match) / validate (plan + md) / show (--evidence, unknown-class exit 2) /
gate (ALLOW + DENY + --record JSONL + prom export) / absorb / audit (table +
json bucket marker) / `uv run pytest -q` (593 passed) / `uv run ruff check .`
(All checks passed) / stranger clone + `uv sync --extra dev` + `uv tool
install git+https://github.com/get-h3/lore` + `lore match "key rotation
expired"` / bare-`uv sync` pytest fail-fast reminder. Release boundary:
v0.3.0 tag -> c769be4 (matches README), GitHub Release v0.3.0 published
2026-11-21, pyproject 0.3.0. Links: 12/12 local resolve, 1/1 external answers
200; CHANGELOG anchor `#030--2026-11-21` resolves.
