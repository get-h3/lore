# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.2] — 2026-12-11

### Fixed

- **A negated disk-pressure report no longer classifies as corruption**
  (LORE-20261208). Text such as "disk pressure but no corruption" matched the
  `disk-pressure-corruption` class, because the signature matched
  `disk[-\s]pressure.{0,60}corrupt` and the keyword fallback re-affirmed it.
  The signature now carries a bounded negator lookahead and the keyword
  fallback shares the same `no|not|without|never` check, so a denial sitting
  between the phrase and the word "corrupt" can no longer become a weaker
  affirmative classification. Pinned by
  `tests/test_lore20261208_disk_pressure_negation.py`.
- **`audit` tells an unreadable incident source apart from an empty one**
  (LORE-20261211). The coverage note used to read "incident source
  unavailable" whenever zero class attributions were found, even when the
  source had been read successfully — which is the healthy empty case. The
  note now reports "incident source was read — zero class attributions in the
  audit window" when the source opens and parses, and reserves the
  unavailable wording for a source that is missing, unreadable
  (`OSError`/`UnicodeError`) or absent as a module (`ImportError`). Pinned by
  `tests/test_lore067_incident_audit.py`.

### Added

- **Release documentation now has a drift gate** (DOC-10-R2-R2).
  `scripts/check_release_docs.py` asserts the README development-stamp and
  release-state claim, its "latest release tag" line, and the tag inventory in
  `docs/RELEASE.md` against the real annotated tags, tagger dates and peeled
  commits. `--self-test` proves five negative controls (stale README, wrong
  state, stale latest tag, missing inventory entry, wrong tag commit) still
  fail, and CI runs both forms on every push.

### Changed

- Documentation corrections that bring the usage skill, README and
  `docs/INSTALL.md` back in line with what the CLI actually prints (DOC-16,
  DOC-17): the `match` fallback output description, the unclassified-row
  claim, and duplicated wording.
- Test-only hardening: the count guard is subprocess PATH-hermetic
  (LORE-057-R2) and QA lint history is isolated per run (LORE-20261210). No
  runtime dependency changed.

### Known issues

- The QA harness rows open at this cut, `QA-LORE-9` (a chaos-errorpath cell
  grades OK while its own per-cell log shows an argparse mismatch) and
  `QA-LORE-10` (the ci-act replay is unauthenticated against the GitHub API and
  dies on rate limits), are owned by the tools harness, not by lore runtime.
- The host-level `uv tool install` of `get-h3-lore` is pinned to a tag and does
  not follow the newest published release on its own (the RELEASE-LORE-008 /
  RELEASE-LORE-014 recurrence). Consumers who pinned a tag keep that tag until
  it is re-pinned deliberately.

## [0.3.1] — 2026-12-07

### Added

- **LORE-20261012** — the dep-drift timer now makes missed runs honest:
  `scripts/dep-drift.sh` writes a heartbeat timestamp, a dedicated
  `lore-dep-drift-failure.service` + `dep-drift-failure-notice.sh` unit pair
  fires `OnFailure`, and the systemd README documents the run-18 verification
  checks — an armed weekly schedule that silently misses its first run is now
  visible instead of quiet.

### Changed

- `pyproject.toml` declares the license as a PEP 639 SPDX expression
  (`license = "MIT"`) instead of the deprecated license table, silencing the
  setuptools deprecation warning.
- Dev dependency refresh: six dev deps bumped minor/patch per check-deps
  2026-12-01. No runtime dependency changed.

### Fixed

- **Logsey export ingestion** — `lore absorb` now parses the export shapes
  logsey actually ships, not just its own idealized form:
  - LORE-020-R2: the shipped logsey **Markdown** export shape
    (`tests/fixtures/logsey-export-021-md.md`).
  - LORE-20261015 / DOC-13: the markdown-**table** export (not only the
    fenced-block form), with the export-status wording corrected.
  - LORE-20261016: **JSON document** exports parse into evidence blocks.
  - LORE-20261017: JSON document handling hardened and the "row has no
    message" error enriched with the row's identifying context.
  - LORE-020-R2-R2: a markdown-table header is dropped structurally via the
    alignment row instead of by position, so header-like first data rows are
    no longer misclassified.
- **LORE-20261019** — class-name matching dominance fix in `lore/classes.py`:
  a query name that round-trips to a different curated class no longer steals
  the match (the worktree-reap signature case); exact round-trip matches
  dominate.
- **LORE-072** — `lore audit` reports the `unclassified` bucket as
  compiled-by-design instead of as a compile gap in the audit matrix.
- **README-14** — `lore audit` summary counts rows, not classes.
- **QA-LORE-7 / LORE-HYGIENE-20261122** — the `*.log` scratch ignore rule no
  longer shadows tracked QA evidence logs (`.gitignore` unshadow rule plus a
  belt-and-braces legacy-path rule, each with a regression test); the
  QA-LORE-7 regression test dropped its global evidence-log count pin that
  broke on unrelated evidence commits.

### Documentation

- `README.md` / `docs/INSTALL.md` accuracy pass: the `validate` default output
  is JSON (not a table), the freshness qualifier is version-stable phrasing,
  the `lore compile` sample now renders Check 1 exactly as the binary prints
  it, the `--help` paste is refreshed (DOC-5-R2-R2), and INSTALL's test-file
  count tracks the suite (51 → 52).
- `README.md` / `docs/RELEASE.md` release claims refreshed for the v0.3.0 cut
  (DOC-10-R2 residue).
- `docs/ABSORB-TRIGGER.md` documents the Auger adapter's read method.
- `skills/lore-usage/SKILL.md` synced to the shipped LORE-051 bucket-marker
  behavior and corrected five stale completed-issue citations (LORE-20261206).

## [0.3.0] — 2026-11-21

### Added

- **LORE-EXPORT-1** — `lore gate` exports its runs as a Prometheus textfile
  (`lore/prom_export.py`). Each run increments `lore_gate_runs_total` and sets
  `lore_gate_last_success` to 0 when the verdict is denied, so a gate that has
  started refusing is visible in a scrape instead of only in an exit code. The
  write is atomic and serialized: the read/modify/write is guarded by a file
  lock and published with a temp file in the target directory plus a rename, so
  concurrent invocations cannot lose an increment and a failed rename leaves
  the previous metric file intact. An unwritable or missing textfile directory
  is a loud stderr failure with exit 1, never a silent skip. Seven tests in
  `tests/test_prom_export.py` pin the counter, the gauge, corrupt-file recovery,
  concurrent writers, and both failure modes.

- **SUP-DEPS-LORE-20261121** — scheduled dependency-drift reporting.
  `scripts/dep-drift.sh` compares `uv.lock` against PyPI and reports drifted
  pins; `deploy/systemd/lore-dep-drift.service` and `.timer` ship **not
  enabled**, so no schedule or service is installed by this release — an
  operator arms it deliberately. `deploy/systemd/README.md`, `README.md` and
  `docs/INSTALL.md` document the unit and the arming step.

### Changed

- Dependency lock refresh, from two tracked supervisor rows: platformdirs
  4.13.5 → 4.14.7 (SUP-DEPS-LORE-20261118) and nine package-scoped pins to PyPI
  latest — cachecontrol 0.15.0, certifi 2026.10.23, filelock 4.2.12,
  markdown-it-py 4.3.0, msgpack 1.2.4, pip 26.3, py-serializable 2.2.0,
  pytest 9.2.0, ruff 0.17.6 (SUP-DEPS-LORE-20261120). No major-version jump;
  suite, linter and formatter were re-run under the refreshed pins.
- `README.md` Status and `docs/RELEASE.md` now describe the v0.2.0 cut rather
  than v0.1.0 (DOC-10).

### Fixed

- The release clean-tree gate no longer trips on GitReins judge residue:
  the judge verdict snapshot directory is ignored, so a cut is not refused by
  harness state the release does not ship (LORE-HYGIENE-20261121).
- The GitReins hook budget is declared above the effective test timeout, so the
  commit guard can no longer abandon its own test stage and report a budget
  failure as the finding (INFRA-LORE-044).

### Documentation

- `docs/traceability-doctrine.md` defines the `ch:trace` marker grammar used on
  board rows (DOC-12).
- `README.md`, `docs/INSTALL.md` and `docs/RUNBOOK-STORE.md` describe the
  operator-armed weekly validate timer instead of implying an installed
  schedule (DOC-11).

### QA

- `.qa/chaos-probes/corruption.sh` — torn-state chaos probe for the store
  (QA-LORE-5).
- Canonical test count 579 (dev-pin refresh plus the new gate-metrics suite).

## [0.2.0] — 2026-11-16

### Added

- **LORE-071** — proposal-only absorb trigger (`lore/trigger.py`,
  `docs/ABSORB-TRIGGER.md`). `BoardEventWatcher` reads a board's
  `events.jsonl` by byte offset and accepts `task_completed` records plus any
  record carrying an explicit `class_id` or lesson; the cursor is written only
  after the complete suffix parses, atomically, so a restart resumes at the
  saved offset and never replays seen records — and the board is never opened
  for writing. `AugerDecisionTableAdapter` parses Auger's deterministic
  Markdown export into `duckbrain-row` evidence blocks with explicit
  provenance (`source=auger:<table>:<row_id>`). Both feed the existing
  `absorb_sweep`, which returns in-memory proposals: no path publishes or
  modifies a runbook. The cursor path is owner-managed local state, so no
  production timer or service is installed by this release.

- **QA-LORE-RELENG-1** — `scripts/upgrade-path-check.sh`, an offline
  (~3s) four-rung upgrade check on the channel this project actually has. It
  exists because the `lore` → `get-h3-lore` distribution rename makes a plain
  install-over NOT an upgrade: rung 1 installs tag `v0.1.0` as distribution
  `lore` 0.1.0, rung 2 confirms the naive install-over leaves BOTH dists
  installed (`lore-0.1.0` + `get_h3_lore-0.2.0`), rung 3 performs the
  documented migration (uninstall `lore`, install the current tree, exactly
  one dist), and rung 4 verifies the CLI smoke and the installed
  `__version__` really swapped. `uv tool upgrade lore` answers "`lore` is not
  installed" — README and `docs/INSTALL.md` now carry the working form
  (`uv tool upgrade get-h3-lore`) instead of the stale instruction.

### Fixed

- **LORE-069** — `lore absorb` can now emit a real runbook UPDATE. Its only
  production call site (`absorb_proposal`, lore/absorb.py) previously called
  `propose(class_id)` with no `existing` argument, so EVERY payload said
  `"action": "new"` with `added` byte-identical to the runbook the class
  already has — the tested diff engine (compiler.py) was unreachable from any
  user-facing path, and PRD US-2's "drafts the runbook update ... evidence
  blocks, dead ends marked dead" was unmet. `absorb_proposal` now compiles the
  class's existing runbook, folds the trail evidence into the fresh side (swept
  blocks passed through faithfully from `absorb_sweep`, or the lesson text
  parsed with the exact `parse_text_line` tolerance the `--window` sweep uses;
  folded via `attach_evidence`), and calls
  `propose(class_id, existing=..., fresh=...)` — `propose` gained an additive
  keyword-only `fresh` parameter (default unchanged). Curated classes with a
  trail that adds evidence get `"action": "update"` with a NON-EMPTY
  `added.evidence_trail` naming the trail-derived content; a trail that adds
  nothing is an explicitly empty update (never a fake `"new"`); every folded
  block also lands in the payload's `blocks` list as
  `{kind, detail, source, observed_at, outcome}` with `outcome` the closed
  vocabulary `"dead-end"`/`"observed"` (US-2's dead-end marking, structured).
  Propose-not-write holds — nothing is written. 13 regression tests at the
  `absorb_proposal` seam pin both the update and the no-change case; the
  run-14c usage-skill caveat section is updated to describe the fixed surface.

- **LORE-060** — gateway-drain-window's logsey checks (orders 1 and 7) now
  speak logsey's REAL CLI contract: ONE quoted SQL string over the indexed
  DuckDB engine (`logs` table, `message`/`ts` columns, `now() - INTERVAL <n>
  MINUTE` windows), not the unshipped `--pattern/--since` flags that exit 2
  ("unexpected second argument") on the actual binary (dogfood run 10,
  verified live on HEAD 9b97fa2). `validate --execute` now reports both
  checks `ok` (exit 0) instead of env-absent-looking exits — with a FRESH
  logsey index; on a stale-or-missing index logsey serves the JSONL
  corpus fallback, which rejects the indexed SQL with exit 4
  (`unsupported predicate`) and the checks record `error` (LORE-060-R2:
  index drift, not runbook drift — `logsey index rebuild`, then re-run
  the lint, restores `ok`); the read-only
  gate, the 127-classification fixtures, the README/INSTALL rendered check,
  and the test-count literal were all synced. New
  `tests/test_lore060_logsey_sql_contract.py` pins the single-arg SQL shape
  so the fiction cannot re-enter the compiled runbook unnoticed.

- **LORE-050** — two honesty gaps from dogfood run 7's scratch-dir
  `validate --execute` (1/7 checks executed, 6/7 template-skipped, the
  history record grading the class `drifted_orders: []`). GAP A: every
  surface that renders a check command (runbook markdown, `validate`
  plan/`--execute`, `consult --failure`) now prints a `fill-in:` hint per
  unfilled `<placeholder>` slot from a per-slot-name table
  (`lore/placeholders.py`) describing WHERE the value comes from —
  deployment-neutral, never a host path or a secret's value. GAP B: the
  history record carries derived `executed_count`/`total_checks` and
  consult's lint line appends `; executed X/Y checks`, so "not drifted" can
  never again silently mean "almost nothing was exercised". Counts derived
  from the seeded outcomes everywhere, including tests.

- **LORE-043** — the tick-start consult (LORE-007) no longer goes silent on
  short board-row TITLES. Keyword acceptance is now length-scoped: a text of
  at most 8 words (the board census' title 25th percentile; the 10-word
  paraphrase pinned as refused stays on the long path) accepts keyword
  evidence at a 0.3 gate (was 0.6 for every length), so the 4-word title
  `worker worktree checkout collision` (3/8 keywords = 0.375) labels
  `shared-checkout-collision` at capped keyword confidence instead of
  returning `matched:false`. The confidence cap (0.5), the keyword-only
  evidence kind, the honesty refusal below the gate with its near-miss
  echo, and the long-text 0.6 gate are all unchanged; the registry is
  untouched (13 curated classes).

## [0.1.2] — 2026-09-26

Version refresh only — no code changes. Bumped from `0.1.1` after a stale-version
audit (`uv pip list --outdated` flagged the editable install; the published
"0.8.6 latest" on the index belongs to a different `lore` package, not this
repo). Also syncs the module-level `lore.__version__`, which had drifted to
`0.1.0` while `pyproject.toml` carried `0.1.1`. Not released: no tag, no
publish — the bump keeps the upgrade path live for installed `v0.1.x`
tool installs (same rationale as the 0.1.1 bump).

## [0.1.1] — 2026-09-25

Post-release development version. Bumped from `0.1.0` so that
`pip install --upgrade` from an installed `v0.1.0` actually reinstalls —
during the QA-LORE-1 upgrade-path cell, upgrading from the tag to `main`
was a silent no-op while both carried version `0.1.0`.

## [0.1.0] — 2026-09-24

> Tagged `v0.1.0` (annotated tag on commit `c655666`) and the repository is
> **public** as of 2026-09-25, executing LORE-001's recorded decision: flip to
> public at the first release. The entries below describe work landed to date
> (see `git log`).

### Added (2026-09-23)

- Project kickoff: repository, PRD, and the rebuilt task list
  (`docs/PRD.md`, commit `43db84f`).
- Failure-class taxonomy + classifier: 10 curated failure classes plus an
  explicit `unclassified` bucket, and the `lore match "<symptoms>"` CLI
  (commits `f883cae`, merge `6a93e7d`).
- GitHub Actions CI: build + pytest + ruff on push/PR (commits `d176e63`,
  merge `53ceea3`).
- GitReins co-harness + `AGENTS.md` conventions (commits `0859d51`, `e4b071c`,
  `ea8fbd6`, `aa7690a`).
- Documentation to the fleet's public-deliverable standard: this changelog,
  `SECURITY.md`, and a README rewrite with a runnable walkthrough
  (`LORE-015`).
- Runbook compiler: `lore/compiler.py` + `lore/runbook.py` emit a Runbook per
  curated failure class (signature, ordered checks with healthy-vs-incident
  expectations and the decision each drives, recovery ladder, `never X`
  guardrails, evidence trail, provenance + `last_validated`). Compilation is
  **propose-not-write** — no published runbook is written to disk. Adds the
  `lore compile [--class X] [--format json|md]` subcommand (commits `7cbdb70`,
  merge `d969b81`).
- QA cycle finding `QA-LORE-1` (upgrade-path finding) appended to the board
  (commit `209fb2c`).

### Added (2026-09-24)

- `lore consult` (LORE-007), `lore gate` (LORE-008), the `lore absorb
  --window` evidence-trail sweep, `lore show` and `lore audit` (LORE-010):
  the shipped CLI surface is **eight subcommands** (`lore --help`).
- Failure class `gateway-guard-violation` added to the closed registry
  (LORE-017, commit `198f2b0`) — 10 curated classes + `unclassified`.
- QA audit coverage for the v0.1.0 CLI + API surface (LORE-016,
  commit `2d8f3dd`).

### Documentation (2026-09-23, task `LORE-012`)

- `docs/INSTALL.md`: prerequisites, install, and first run for someone who has
  never seen the fleet — every command shown was run, every output pasted
  verbatim (`match`/`compile`/`validate`/`--help`; the expected test count is
  stated on the current tree in that document), plus an explicit "what this
  tool is NOT" section.
- `docs/RUNBOOK-STORE.md`: the runbook-store design **decision** — central
  registry in the fleet's DuckBrain namespace + materialized per-repo
  git-tracked `runbooks/` dirs; read/write paths, propose-not-write, conflict
  and freshness rules, rejected alternatives. Design only; not implemented.
- README to the public-deliverable standard: hook headline, real numbers,
  PRD US-1..US-4 use-cases, and a Status section that separates shipped from
  planned/in-flight per task id (`LORE-005` evidence blocks and `LORE-006`
  re-validation are in flight, not shipped).