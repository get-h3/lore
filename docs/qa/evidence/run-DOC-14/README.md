# DOC-14 — evidence record (run lore-foreman-2026-11-29-16-44-11)

Row: `.coding-hermes/board/tasks.jsonl` DOC-14 (P5 docs) — README freshness
sentence carried a stale `in v0.1` qualifier at the v0.3.0 stamp.
Fix commit: c90649c (`docs: reword README freshness qualifier to version-stable phrasing`).

## Red/green

- RED (pre-fix, live census by lore-pm tick lore-pm-2026-11-29-14-10-44 at HEAD 0317460):
  `grep -n 'never auto-populated in v0.1' README.md` hit line 469; premise confirmed true at
  the same HEAD (`lore/compiler.py:20` `last_validated=None`, never a fabricated date;
  `pyproject.toml` version 0.3.0).
- GREEN (post-fix, this tick, implementation tip c90649c):

| Arm | Command | Result | rc |
|---|---|---|---|
| 1 (absence) | `grep -c 'never auto-populated in v0.1' README.md` | 0 matches | 1 (no match) |
| 1b (replacement) | `grep -n 'never auto-populated (unchanged since v0.1)' README.md` | line 469 | 0 |
| 2 (premise) | `grep -n 'last_validated=None' lore/compiler.py` | line 20, "(never a fabricated date)" | 0 |
| 3 | `PATH=$PWD/.venv/bin:$PATH bash scripts/check-test-count.sh` | `PASS: canonical=588 matches live=588; class-count=13; no stale count literals in living docs` | 0 |
| 4 | `PATH=$PWD/.venv/bin:$PATH pytest -x -q` | `588 passed in 11.71s` | 0 |
| 5 | `PATH=$PWD/.venv/bin:$PATH ruff check .` | `All checks passed!` | 0 |

## Fix shape

README.md line 469 (the `lore audit` bullet, "Shipped — runs today" section):

- before: `` `last_validated` is never auto-populated in v0.1 — no code path writes it ``
- after: `` `last_validated` is never auto-populated (unchanged since v0.1) — no code path writes it ``

The replacement is version-stable per the row's own suggested wording: it keeps the
historical note ("unchanged since v0.1") without letting a v0.3.0 reader read `in v0.1`
as a claim about the current version. The honesty-law sentence ("a lint run is not
operator attestation") is untouched.

## Environment notes

- Gates run as CI does, with `PATH=<repo>/.venv/bin:$PATH` (ambient python3 lacks pytest;
  environmental, not drift — runbook note).
- GitReins guard on the fix commit: Tier 1 DEGRADED PASS (lint lane legitimately skipped —
  no staged code files; tests full suite ran): guard log
  `.gitreins/logs/guard-20261129T165251.429159Z.log`.
- Not submitted to off-by-one: mechanical one-file docs reword, no debugging occurred;
  discover for the class answered not_found (no cache existed).

## Foreman decision notes

- QA-LORE-9 (P3, higher-numbered priority) was the other pending row but is
  `deferred: true` / OWNER-ROUTED to coding-hermes-tools/QA (bunker-qa.sh lives outside
  this repo) — not dispatchable here, left untouched.
- This tick ran foreman-direct under the runbook's direct docs/mechanical-fix clause
  (one bounded file); plan-review exempt as a pre-approved mechanical closure: the PM tick
  had already red/green-proven both arms at HEAD, and the row's ACs were executed verbatim.
