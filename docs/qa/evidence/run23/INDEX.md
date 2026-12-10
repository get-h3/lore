# run23 evidence — dogfood of lore @ b76193b (2026-12-10)

Every file here is a raw capture produced by the tick `lore-dogfood-2026-12-10-03-12-09`
against the committed tree `b76193b8a660e744ebf664f0a1c1612fa30499e1` (the product checkout
was never written to). Files are `.txt`/`.json`, not `.log` — the evidence-residue count pin
(LORE-20261018) counts files under `docs/qa/evidence/`.

| file | what it proves |
|---|---|
| `f1-fabricated-lint-record.txt` | one test file run through the *documented* `uv run pytest` path writes 13 lint-history records into the checkout; `git status` is clean (`.lore/` is gitignored); `lore compile` then reports "Last lint-validated … on this box; executed 2/7 checks" from a **fake** runner |
| `f1-pytest-only016.txt` | the suite result of that isolated run (rc=0) |
| `f2-coverage-note.txt` | `lore audit --format json` on lore's own board: `incident_count=388`, every row `incident_seen=false`, every `coverage_note="incident source unavailable"`; the events file exists; 0 events carry `class_id`; the code condition and the README sentence that reserves the note for a *missing* board |
| `f2-audit.json` | the full audit document that produced those numbers |
| `f3-negation-ab.txt` | A/B of the negation-blind signature: `disk pressure but no corruption` → `disk-pressure-corruption 0.90` on **both** 0.3.0 (`eb13aa9`) and HEAD (`b76193b`) — pre-existing, not caused by the LORE-20261019 fix; plus the signature line `lore/classes.py:185` |
| `f4-countguard-env.txt` | fresh clone: `uv run pytest -q` rc=0 (608), `.venv/bin/python -m pytest -q` rc=1 (607 passed, 1 failed) with the guard's `rc=2 "could not determine live test count"`; the failing test's `subprocess.run(["sh", guard])` at `tests/test_count_guard.py:398` passes no `env=`; the sibling helper `_venv_env()` exists but is used only by another test |
| `f4-uvrun.txt`, `f4-venv.txt`, `pytest-clone-uvrun.txt` | the two full runs and the clean documented-path run |
| `workflow.txt`, `workflow2.txt` | real-use workflow shapes: `match`, `consult --failure` (template fill-ins), `compile` md/json (json is a 1-element **list**), `show <unknown>` rc=2 closed registry, `gate` rc=1 on metrics export, `validate --execute` tally |
| `probe2-roundtrip.txt` | LORE-20261019 re-proof: 13/13 curated class names classify back to their own id at 0.90, 0 failures |
| `probe3-collisions.txt` | natural-phrasing probe incl. the near-miss echo for `docs say 595 tests but the tree runs 608` (0.17 docs-count-drift — acceptable, no row) |
| `perf.txt` | headline operations on the 13,163-row per-box ledger: consult 89.4 ± 5.4 ms, audit 102.9 ± 8.2 ms, compile 64.3 ± 5.9 ms (hyperfine n=20, 3 warmup); cold first-process 0.06–0.10 s; interpreter floor 23.4 ms |
| `perf-scale.txt` | the same two verbs on a 105,304-row / 31 MB ledger (~8× current per-box growth): consult 303 ms, audit 338 ms — still linear, still sub-second |
| `bunker-cells.jsonl` | the 26 install cells from agent `1ec75eba` (bunker-mvp, ttl 4h, binding `b76193b`, `dirty=0`), harvested by `bunker pull` after `bunker-qa.sh collect` was refused by the lifecycle guard's scan-budget (see diagnostics run-23) |
| `packaging.txt`, `packaging-pip.txt` | `uv build` wheel METADATA `Metadata-Version: 2.4` / `License-Expression: MIT` / `License-File: LICENSE`; sdist installed into a plain py3.14 venv in 1.77 s and runs `python -m lore` from a foreign CWD |

Not captured here on purpose: the bunker spawn bundle (contains a credential — value never
written to disk, log, row or report), and `.lore/validate-history.jsonl` (per-box state).
