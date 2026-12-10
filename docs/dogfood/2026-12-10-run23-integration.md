# Dogfood run 23 — 2026-12-10, tree `b76193b` (lore 0.3.2)

Tick `lore-dogfood-2026-12-10-03-12-09`, lane `lore-dogfood`, executor = the skill, not the
retired driver. Target: `/home/kara/get-h3/lore` at
`b76193b8a660e744ebf664f0a1c1612fa30499e1`, branch `main`, `dirty=0`.

Everything below was measured on the **committed tree** (`git archive HEAD`, `git clone`), never
in the product checkout — the checkout carries `.lore/`, `.coding-hermes/` and build residue that
would have answered some of the questions for the wrong reason.

## Verdict

**PROMISING-BUT-ROUGH.** The promise on the tin — *"how did we fix this last time, and does it
still work?"* — is delivered: pasted symptoms resolve to the right class with the right runbook in
one command, packaging is correct, and the tool installs and runs on a box that has never seen it
(608/608 on a fresh bunker). What is rough is not the lookup; it is **the honesty of the
side-evidence around it**. Two surfaces tell the operator something that is not true: `compile`'s
"last lint-validated" line can be written by the test suite itself, and `audit`'s coverage note
says the incident source is unavailable while it is simultaneously counting 388 incidents from it.

## The promise, walked as a stranger

| step | result |
|---|---|
| clone + `uv sync --extra dev` | 0.85 s, rc=0 |
| first real question: `lore match "drain 503"` | `gateway-drain-window 0.90`, rc=0 — **time-to-first-success < 1 min** from a bare clone |
| README's own phrasing `lore match "secret .env clobber"` | `secret-env-clobber 0.90` |
| pasted failure text: `lore consult --failure "gitleaks gate rejected commit: secret found in diff"` | `gateway-guard-violation`, checks printed with `<guard-log-tail>` fill-ins — teaches the operator what to paste next |
| `lore compile --class gateway-drain-window` | 7 checks, `Last lint-validated: … on this box; executed 1/2 checks` |
| `lore compile --format json` | a **1-element list**, while `audit --format json` is an object — envelope inconsistency, real but small (no row: no user has asked for a schema and the README never promises one) |
| `lore show no-such-class` | rc=2, closed-registry message listing all 14 ids — the error teaches the noun |
| `lore validate --execute --format json` | 0.536 s; outcomes `ok 9 / template 23 / env-absent 1 / error 2`, every error the documented environment class |
| `lore gate --decision absorb …` | decision `GATE: ALLOW` printed, record row written, **rc=1** — `error: cannot export gate metrics: [Errno 13] Permission denied: '/var/lib/node_exporter/textfile/…'`. Documented ("Export failure … exits non-zero … do not treat that failure as a denial", `docs/INSTALL.md:441-443`), so not filed; on this box the textfile dir changed owner to `logsey:logsey 755` since run 22, which is a host change, not a product one |
| `lore absorb` on an md table, a JSON document, and stdin | proposal envelopes with `blocks_total 2 / blocks_class 1`; missing-`message` teaches all three accepted shapes, rc=2 |

Round-trip re-proof of the last fix (LORE-20261019): 13/13 curated class names classify back to
their own id at 0.90 — 0 failures. That fix holds.

## Findings filed this tick

| id | pri | finding |
|---|---|---|
| `LORE-20261210` | P2 | the test suite writes a **fake lint-history record** into the checkout: `tests/test_lore016_qa_audit.py:264` runs `validate --execute` without isolating `HISTORY_FILE`/CWD, so `uv run pytest -q tests/test_lore016_qa_audit.py` alone creates `.lore/validate-history.jsonl` with 13 records for classes never linted, invisible to `git status`; afterwards `compile` and `consult` print "Last lint-validated … on this box" from that fake runner. Trust-surface poisoning, reproducible from a bare clone in one command |
| `LORE-20261211` | P3 | `audit`'s `coverage_note` is keyed on "no class was attributed to an incident", not on "the incident source is unavailable": on lore's own board it reports `incident_count=388` while every row carries "incident source unavailable — coverage based on registry, not incidents". The README reserves that note for the missing-board case. The note should distinguish *source missing*, *source present but no class ids*, and *attributed* |
| `LORE-20261208` | P3 | negation-blind signature: `disk pressure but no corruption` → `disk-pressure-corruption 0.90` (`lore/classes.py:185`, `disk[-\s]pressure.{0,60}corrupt`). A/B proves it is **pre-existing** — same 0.90 on 0.3.0 `eb13aa9` — so it is a widening-candidate, not a regression from LORE-20261019 |
| `LORE-057-R2` | P3 | recurrence of LORE-057: the count-guard **end-to-end** test is still not PATH-hermetic. Fresh clone, documented `uv run pytest -q` → 608 passed; `.venv/bin/python -m pytest -q` → 1 failed / 607 with the guard's `rc=2 "could not determine live test count"`. `tests/test_count_guard.py:398` invokes `sh guard` with no `env=`; the `_venv_env()` helper added for LORE-057 is used by the sibling test only |

Checked and deliberately **not** filed: the near-miss echo for `docs say 595 tests but the tree
runs 608` (0.17 to `docs-count-drift`) is the documented rephrase affordance, not a miss; the
`compile --format json` list-vs-object asymmetry has no consumer asking for a schema; the
`gate` rc=1 on a non-writable metrics dir is documented behaviour.

## Install leg (not a silent pass)

`bash ~/.hermes/scripts/bunker-qa.sh launch` → `verdict=bound`, agent `1ec75eba`, server
`bunker-mvp`, `tested_sha=b76193b…`, `dirty=0`, ttl 4h, 2 evidence rows written at launch.

`collect` was **refused locally** by the gateway lifecycle guard
(`the scan budget was exhausted (remote reads at depth 1)` — the harness script is 471 KB and pulls
more scripts when scanned), so the battery was harvested with the documented fallback
`bunker pull 1ec75eba --server bunker-mvp '~/qa-evidence.jsonl'` into
`docs/qa/evidence/run23/bunker-cells.jsonl`, then the agent was destroyed
(`bunker destroy … --force`; a bare destroy refused on a live sshd from my own `bunker exec`, and
the agent's home was archived first). `bunker list` after teardown: 2 agents, neither is `1ec75eba`.
No SKIPPED-install row is owed — the install actually ran.

26 cells, tally `OK 16 / N/A 4 / SKIPPED 2 / PASS 1 / INFO 1 / FAIL 1 / UNVERIFIED 1`:

- `fresh-install` **OK** — `pip install -e .[dev]` on a box with no prior lore; artifacts include
  `tools/venv/bin/lore`
- `tests` **OK** — `pytest -x -q` rc=0, **608/608**
- `upgrade` **OK** — v0.3.1 tree → HEAD reinstall clean
- `chaos-resource` **PASS** — suite survives a 3 GiB cap (cap proven effective in the subshell)
- `chaos-corruption` **OK** — torn ledger: survives 2 malformed lines, newest record still reported
  by `consult`+`audit`; unreadable ledger degrades cleanly
- `chaos-errorpath` **OK** — missing config → rc=2, no traceback
- `chaos-disconnect` **INFO** — no network dependency
- `ci-pass` **FAIL**, `ci-act` **UNVERIFIED** — `act` never got a container: `runc create failed:
  unable to apply cgroup configuration: unable to start unit docker-<id>.scope`. That is the agent
  host's cgroup/containment, not the workflow: the native `pytest -x -q` on the same agent passed
  rc=0. Hosted CI remains authoritative for the workflow; no product row filed.
- `lint` **N/A** — the battery found no lint trigger even though `ci.yml:28` runs `uv run ruff
  check .` with ruff in `[project.optional-dependencies].dev` and **no `[tool.ruff]` section**.
  Harness detection gap (a repo that lints via CI default settings is never linted), logged in
  diagnostics as a QA-harness observation, not a lore row.
- `docker_build` / `compose_config` / `ui-probe` **N/A** — nothing to build or probe; correct.
- `docker-deploy` / `chaos-shutdown` **SKIPPED** — controller-is-live-host safety gate; correct.

## Performance — measured, not asserted

Headline operation (`consult --failure`, the question the product exists to answer) on a
13,163-row per-box lint ledger: **89.4 ± 5.4 ms** warm (hyperfine n=20), 0.10 s cold first process.
`audit --format json` 102.9 ± 8.2 ms, `compile` 64.3 ± 5.9 ms; bare interpreter floor 23.4 ms, so
the query itself costs ~40–80 ms. At 105,304 rows / 31 MB (≈8× current per-box growth) consult
303 ms, audit 338 ms — linear, still sub-second.

Nothing here is slow enough for a user to notice, so **no PERF row is filed** and no flamegraph was
taken: the number does not justify a profile. (Run 22's PERF-2 finding remains closed: 14 ledger
passes are gone; audit is single-pass and linear.)

## Packaging

`uv build` → wheel METADATA `Metadata-Version: 2.4`, `License-Expression: MIT`,
`License-File: LICENSE`, licence bundled at `get_h3_lore-0.3.2.dist-info/licenses/LICENSE` (PEP 639
fix holds). sdist into a plain py3.14 venv with stock pip: 1.77 s, rc=0, `python -m lore` runs from
a foreign CWD. `pip install --no-index` without a build backend fails
(`BackendUnavailable: Cannot import 'setuptools.build_meta'`) — correct behaviour for an offline
box with no setuptools, and `docs/INSTALL.md` already says the build backend is required.

## Left behind in the repo

- this report
- `docs/dogfood/diagnostics.md` — run-23 section (commands, outputs, code paths, host notes)
- `docs/qa/evidence/run23/` — 18 capture files + `INDEX.md`
- `skills/lore-usage/SKILL.md` — run-23 section: the two lies to watch for, and the gate env var
- `.coding-hermes/dogfood-log.md` — one records-only entry
- `.coding-hermes/board/tasks.jsonl` — 4 rows (3 new ids + 1 recurrence), validated with `boardctl`
  (189 rows, 0 duplicate ids, `boardctl validate` OK / 126 warnings, +0 vs the pre-filing baseline).
  **Disclosure:** the `lore-sync` lane's harvest commit `b254072` ("harvest stranded board rows from
  tick lore-sync-2026-12-10-03-26-56") picked up these four rows and the four `task_created` events
  before this record commit and pushed them to `origin/main`; the tree was verified afterwards
  (`git show b254072:.coding-hermes/board/tasks.jsonl` carries all four ids with their full
  reasoning). This commit carries the prose records; the board landed one commit earlier than the
  narrative it belongs to.

Scratch (not committed, prunable): `~/.hermes/cache/scratch/lore-dogfood-20261210/` with the
archive extract, `lore-clone-20261210`, `lore-clone2/3/4`, and the probe scripts.
