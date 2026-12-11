# SKILL.md — lore usage (for agents landing in this repo)

## What lore is

Runbook compiler for a fleet of agents. You paste a symptom; it names the
failure class the fleet has seen before (with the evidence that identified it);
it compiles a runbook proposal per class (ordered read-only checks, expected
healthy-vs-incident outputs, recovery guardrails, evidence citations). It never
writes a published runbook: everything is a proposal until an operator
approves. Zero runtime dependencies, Python 3.11+.

## Install / run

```sh
uv tool install git+https://github.com/get-h3/lore   # standalone `lore` binary
# or, from a checkout:
uv sync --extra dev && uv run lore match "<symptoms>"
```

The repo is PUBLIC (flipped 2026-09-25 per LORE-018's decision; anonymous
clone works). **A `uv tool install` tracks the HEAD you installed, not the
repo** — a pre-LORE-007 install exposes only 3 of 8 subcommands and errors
with "invalid choice" on the rest. If a documented subcommand "doesn't
exist", run `uv tool upgrade lore` before filing a bug.

## The eight subcommands (all implemented, verified 2026-09-25)

- `match "<symptom|log lines>" [--explain]` — classify. `--explain` adds a
  `near-misses:` section: top-3 below-threshold classes with raw keyword
  scores (nothing auto-labeled; registry stays closed).
- `consult --failure "<guard/failure output>"` — guard-failure suggestion:
  prints matching runbook id + ordered checks; fail-open (`no matching
  runbook`, exit 0) so pipelines can append unconditionally.
- `compile [--class X] [--format json|md]` — runbook proposal(s) to stdout.
  Unknown class → exit 2 (closed registry).
- `validate [--class X] [--execute]` — read-only command lint. DEFAULT IS
  PLAN-ONLY: lists what WOULD run, executes nothing. `--execute` runs only
  gate-approved read-only commands; a missing tool reports `error (exit 127)`
  and flips the runbook `stale` — the anti-rot signal working, not a crash.
  Two live-run truths (2026-09-25, LORE-022/024): `--execute` NEVER sets
  `last_validated` (operator attestation only, propose-not-write) — the
  `stale` flag, not the freshness field, is today's freshness signal; and a
  check carrying a `<placeholder>` path shell-errors as input redirection,
  staling its class — `--class shared-checkout-collision` is the one class
  that lints green as authored. Run it where the fleet actually runs: on a
  bare box everything stales (exit 128 "not a git repository" is the
  machine, not the runbook).
- `gate --decision absorb|no-new-lesson ...` — closure absorb-gate machine
  check. `absorb` needs `--class` + `--lesson` (class must exist); ack needs
  `--reason`. ALLOW → exit 0, DENY → exit 1 with all violations listed.
  `--source qa-dagger|dogfood-dagger` records provenance on the verdict line.
- `absorb --class X --lesson "..." [--source ...]` — the runbook-update
  PROPOSAL payload (stdout only, propose-not-write). An UNKNOWN class prints
  `{"error": "unknown class 'X'"}` and exits **2** — the same ladder as
  `match --class`, `show` and `compile --class` (verified live 2026-12-06;
  the old exit-0 caveat from run 15b / LORE-20261011 is fixed). The rc is now
  trustworthy on its own; pre-validating the id with `lore show X` still works.
- `absorb --window 2h [--trail-file P|--ns N|--source ...]` — sweep a PRIOR
  evidence trail into per-class absorb proposals (stdout only). The trail
  must be a logsey-export payload: a line matching `logsey export` followed by
  either the shipped Markdown table export (a `## logsey evidence block`
  header + pipe-table rows — the default the installed producer emits) or the
  legacy fenced block for hand-built fixtures (per-row lines starting with a
  BARE ISO timestamp, `2026-09-25T06:12:00Z unit=gateway <detail>` — bracketed
  `[date]` prefixes do NOT parse). Unparseable-but-claimed exports raise;
  non-claimed input is an explicit empty result (exit 0).
- `show <class> [--evidence] [--format json|md]` — one compiled runbook,
  human-markdown default, with per-check evidence when asked.
- `audit [--format table|json|md]` — coverage + freshness matrix over all
  registry classes; honest `no data` freshness (never fabricated — but note
  it does not reflect lint runs either: `last_validated` is never stamped in
  v0.1.x, see LORE-022; read the `stale` status column as the live signal).

## The right-way patterns

- For an unfiltered `lore match`, the `unclassified` row depends on the
  result and display mode (LORE-046; tests/test_lore046_match_output.py):
  a confident plain match omits it entirely; a genuine plain miss displays
  `unclassified confidence=0.00 evidence: none` (rc=0); and `--explain`
  retains the row even for a confident match, before the `near-misses:`
  section. For example, `lore match "drain 503"` prints only the confident
  `gateway-drain-window` row, whereas adding `--explain` also prints the
  `unclassified` row. A miss is an answer, not an error: rerun with
  `--explain` and, if there are near-misses, rephrase the symptom using the
  relevant class's own vocabulary.
- Multi-line pastes are fine; leading-dash symptoms (`-Q log stuck`) work —
  argparse does not eat them.
- Close a QA/dogfood run through the same gate as an incident: `lore absorb
  --class <id> --lesson "<text>" --source dogfood-dagger` for the proposal,
  then `lore gate --decision absorb ... --source dogfood-dagger` (or
  `--decision no-new-lesson --reason "..."`) for the verdict line.
- Library use (all verified from an external script):
  `from lore.classifier import classify, classify_all, near_misses`;
  `from lore.consult import consult_failure`;
  `from lore.compiler import compile_class, compile_all`.
  Pitfalls: `NearMiss` exposes `raw_score` (the CLI prints it as `score=`),
  plus `n_hits/n_keywords/hit_keywords`; `Classification.evidence` is a list
  of DICTS (`e["kind"]`, `e["detail"]`), not objects; and `Classification`
  has NO `near_misses` attribute — near-misses are a SEPARATE call,
  `near_misses(text)` (a first-time consumer that guesses `c.near_misses`
  gets an AttributeError; run-4 verified).
- Paste tails, not paraphrases. Signature-bearing input classifies instantly
  (0.90 in ~50-65 ms); phrasing the symptom in your own words risks the
  registry's vocabulary blind spots. Fixed in LORE-041: git's canonical
  collision error ("would be overwritten by checkout") now labels
  `shared-checkout-collision` at 0.90; earlier it missed AND the near-miss
  echo ranked `secret-env-clobber` first on "overwritten". Fixed in
  LORE-043: the title-only consult path no longer goes silent on short
  titles — a text of ≤8 words (board-title 25th percentile; measured)
  accepts keyword evidence at a ≥0.3 gate instead of the long-text 0.6, so
  the 4-word title "worker worktree checkout collision" (keyword strength,
  confidence=0.28; evidence: keyword:worktree; keyword:collision;
  keyword:checkout) now labels
  `shared-checkout-collision` at keyword strength.
  Long-text behavior is unchanged: a 10-word paraphrase that scored 0.5
  still refuses and only echoes as a near-miss.
- Guard-failure consults: paste the guard's text verbatim — the DECISION
  vocabulary AND the finding list both classify now (LORE-049 + rework).
  "guard FAILED: secrets detected sk-… in diff; gitleaks gate rejected
  commit" consults to `gateway-guard-violation`; so do the bare finding
  tails ("secrets detected in diff: a sk-prefixed token leaked",
  "gitleaks gate rejected commit", "lint failed") and the run-4-era
  gate-equivalence phrasing ("guard … not gate-equivalent … main tree" →
  `guard-degradation`). Gate-equivalence and plain guard-tripping are
  different classes: same failure family, different recovery ladder.
- Fresh-box install (run 4, all three paths pass): anonymous clone works;
  `uv sync --extra dev` ≈9 s incl. a 4 s uv bootstrap from the astral-sh/uv
  GitHub release tarball; pip fallback (`venv` + `pip install -e ".[dev]"`)
  ≈15 s; `uv tool install` ≈2 s. INSTALL.md now says how to GET uv —
  LORE-044 (complete, 6dfe3b0) added "### Installing uv" (docs/INSTALL.md),
  covering the installer and the curl+tar tarball route; bare Debian still
  lacks `unzip`, which `uv self update` wants.

## Dev loop

```sh
uv run pytest -q    # expect: 614 passed (count synced to scripts/test-count.txt, LORE-029)
uv run ruff check . # expect: All checks passed!
```

Board: `.coding-hermes/board/tasks.jsonl` (JSONL, last row per id wins,
`LORE-*` ids). Commits: `type: description. Addresses <task-id>.`; GitReins
Tier-1 guard runs pre-commit; never commit `.gitreins/` runtime artifacts.

## The closure loop (run 6, 2026-10-04 — the surface this skill under-documents)

- `gate` denials exit 1; ALLOWs exit 0 and write a JSONL row ONLY if
  `--record PATH` was passed (opt-in; DENY never writes even with `--record`).
- `absorb --window` needs a LOGSEY-EXPORT-shaped trail: a `logsey export`
  line then either the shipped Markdown table export (the default) or the
  legacy fenced block of per-row lines starting with a BARE ISO timestamp.
  A plain log is an explicit empty result (exit 0), not an error; an input
  that CLAIMS an export but does not parse exits 2.
- `validate --execute` never sets `last_validated` (operator attestation),
  but it appends `./.lore/validate-history.jsonl` **per CWD**, and `consult`
  reads that local history: after a green lint, consult shows
  "last lint-validated <ts> on this box (local history, not operator
  attestation); executed X/Y checks" while show/audit keep `no data`.
  The executed ratio (LORE-050) is the honesty scope of the drift verdict:
  `drifted_orders: []` over `executed 0/7` means the lint EXERCISED NOTHING,
  not that the runbook is healthy. Verify a "stale" claim by
  checking WHICH command you asked — the two honesty fields diverge by design.
- Fixture pitfall: validate's checks run in the CURRENT directory — run
  `--execute` from a real checkout or git-based checks exit 128 and the
  class records drifted_orders (in a non-repo CWD that is correct behavior,
  the anti-rot signal working).

## The machine contract (run 8, 2026-10-13)

- `show <c> --format json` == `compile --class <c> --format json` element 0
  (modulo provenance/evidence_trail provenance blocks) — verified byte-equal
  via `jq -S del(...)`. Scripts may use either.
- Exit ladder, verified with direct `$?`: unknown class → 2 (compile and
  gate absorb both); gate ack → 0; gate DENY → 1 (violations listed on
  stderr-style output); consult unmatched → 0 fail-open 'no matching
  runbook'. Script on the exit code, not the prose.
- `audit --format json` lists 14 entries: 13 curated classes PLUS the
  `unclassified` bucket. Shipped LORE-051 marker: ONLY the bucket entry
  carries `"bucket": true` (plus a `compile_note` explaining the empty
  check list is by design); curated keys stay untouched, so scripts can
  separate the bucket from registry classes. Filter
  `.class_id != "unclassified"` before counting classes.
- `absorb --window` trail contract: a `logsey export` marker line then either
  the shipped Markdown table export (`## logsey evidence block` header +
  pipe-table rows) or the legacy FENCED ``` block of per-row lines starting
  with a BARE ISO timestamp. Anything claiming to be an export with neither
  parseable shape → rc=2 (the error text now quotes the accepted shapes via
  the hint constant — LORE-053). No marker at all → rc=0 empty result.
- `validate --execute` runs commands under bash (LORE-052 switched from
  /bin/sh): process substitution (`diff <(...)`) now works. Missing files
  (fleet.toml, ~/.hermes paths) exit 1 → class flips 'stale' via the
  env_absent outcome (not drifted). On a box without the fleet layout,
  expect 1 drifted class (gateway-drain-window, runbook text wrong per
  LORE-060) + 1 env-absent class (cooldown-pin-drift, missing fleet.toml)
  + 12 green classes; shared-checkout-collision is the reliably-green
  class (LORE-052).

## The argument-form map (run 9, 2026-10-17)

Three argument shapes live in the six verbs; every run-9 operator miss was a form
miss. Before scripting, check the shape per verb (or just `--help` that verb):

- `match "text" [--class <id>] [--explain]` — text POSITIONAL, --class FLAG.
- `consult <title>…` or `consult --failure "<text>"` — --failure takes the
  failure TEXT INLINE, not a file path (a path string classifies as its own
  text and fails open to a silent no-match, exit 0).
- `show <class_id> [options]` — class POSITIONAL (no --class flag; exits 2
  with a usage error otherwise). `compile [--class X]` takes the FLAG.
- `validate [--class X] [--execute]`, `gate --class <id>`,
  `absorb --class <id> --lesson "…"` — flag forms.

## Fresh-box truth (bunker battery, run 9)

- A hand pytest run on a fresh agent without the venv bin on PATH can surface
  ONE failure: tests/test_count_guard.py exits the CHILD guard with rc=2
  'could not determine live test count (... guard misconfigured, not drift)'
  because the guard's `python3 -m pytest` resolves to system python. The guard
  is honest; the test's env is under-specified — board row LORE-057. On such a
  box run: `export PATH=~/tools/venv/bin:$PATH` first (battery legs already
  have this; only hand-run pytest shells don't).
- `chaos-disconnect` in the fleet battery grades UNVERIFIED (vacuity) since
  fresh-install moved to the wheel: the wheel carries no test suite, so the
  disconnect cell has nothing to cut (LORE-058). It is NOT a lore defect.
- The audit table marks the bucket, it does not list it as a regular class
  row (shipped LORE-051): the class_id renders as `[bucket] unclassified`
  and the dedicated `bucket` column shows `yes` (`-` for curated classes).
  Filter `.class_id != "unclassified"` before counting classes.

## The runbook-text-vs-sibling-tool contract (run 10, 2026-10-17)

A lore runbook is shell strings aimed at OTHER tools; its validity drifts with the
sibling tool's real CLI, not with lore's own code. Two live truths at HEAD 9b97fa2:

- **gateway-drain-window's logsey checks (orders 1 and 7) now run on the real logsey
  CLI** — LORE-060 (complete, c439947) rewrote them at `lore/compiler.py` (orders 1
  and 7) to the ONE quoted SQL string logsey wants (`logsey query "<sql>"`); the old
  `logsey query --pattern X --since <wd>` shape exits 2 ("unexpected second argument")
  and was the runbook-TEXT defect, not a missing logsey. On this repo's audit the
  class now grades `proposal`, not `stale`.
- **env-absent vs drifted is now rendered distinctly** — LORE-061 (complete,
  ee3ff77/f704c6e) made the plain-text runbook, audit table AND audit JSON render
  `env_absent_orders` (an `env_absent` column) beside `drifted_orders`, so a class
  that lints green minus a missing tool no longer reads "stale" for a healthy reason
  (verified live 2026-12-06: gateway-drain-window audits as `proposal`). The
  JSON-first habit still stands: before treating a stale class as a regression, run
  `validate --execute` and read `env_absent_orders` vs `drifted_orders` in the JSON,
  not the table.

Fresh-machine install envelope (hand leg, bunker-mvp agent 26678b35, destroyed):
clone -> uv tarball bootstrap -> `uv venv`+`uv pip install -e ".[dev]"` -> first match:
all rc=0; in-box seconds after uv lands (uv tarball download ~2m dominates first touch).
Bare fresh box + first `validate --execute` creates `.lore/validate-history.jsonl`
14/14 rows honestly (env-absent on a tool-less box, honesty_label preserved) —
the per-CWD history is correct on a machine that never ran lore before (LORE-045 hold).

## The validate-history ledger is a COST, not just a cache (run 14, 2026-10-20, HEAD a6984b4)

`.lore/validate-history.jsonl` is written by every `validate --execute` (one
record per registry entry, 14 per run) and read by `consult`, `compile` and
`audit`. Three things to know before touching or trusting it:

- **`audit` reads it once PER CLASS.** `_audit_rows` (`lore/__main__.py:560`)
  loops the registry and calls `last_local_validation` (`lore/validate.py:1194`)
  per class; that function `readlines()`s the WHOLE file and `json.loads` every
  line. So audit's cost is `classes x rows`: measured on this repo's own ledger
  (3,161 rows / 878 KB / ~176 rows/day) audit is **144 ms**, **1.06 s** at
  31,610 rows and **9.56 s** at 316,100 — linear, unbounded, no rotation knob
  exists. `consult`/`compile` call it once and stay ~55 ms. Board row: PERF-2.
  - Before optimizing it: the semantics are **newest record wins by FILE
    ORDER** (last matching line), NOT `max(timestamp)`. Probing that is 4
    commands — clean-then-drifted ⇒ `stale`, drifted-then-clean ⇒ `proposal`.
- **A ledger record is not attestation.** It never sets `last_validated`
  (`show`/`audit` still print `no data`); only `consult` surfaces it, labelled
  "local history, not operator attestation". The ledger is per CWD, so a fresh
  clone starts empty and every class honestly reads `proposal`.
- **The `unclassified` bucket gets a record too.** It has zero checks
  (`audit` marks it `"bucket": true`), so its row is `total_checks: 0` /
  `outcomes: []` while the label still says "commands parse and answer on the
  live system" — 225 of this repo's 3,161 rows are that record. Board row:
  LORE-066.

## The count-sync guard has a self-reference blind spot (run 14)

`scripts/count_sweep.py:102-103` exempts an entire LINE from the test-count
family as soon as it contains `scripts/test-count.txt`. The dev-loop line above
both quotes that file AND asserts a number — so it is the one line the guard
cannot check, and it has now gone stale twice (463 → 510 → 523). Verify by
hand whenever you touch that line: `pytest -q` vs `cat scripts/test-count.txt`
vs the literal. Board row: LORE-063-R2 (recurrence of LORE-063).

## `lore audit` answers a REGISTRY question plus an INCIDENT-COVERAGE question, and its incident columns are CWD-relative (LORE-067 + LORE-067-R3, 2026-10-24)

Read this before you quote `lore audit` to anyone as "coverage".

`lore audit` prints **one row per compiled registry class** — that is what its docstring says
(`lore/__main__.py:_audit_rows`) and what the README's Shipped bullet says ("per **registry class**"). The rows are
built by `compile_all()`, the class list is the literal `SEED_CLASSES` tuple (`lore/classes.py:38`) plus the
`unclassified` bucket, and the runbook bodies are the literal `_CHECKS` table (`lore/compiler.py:76`).

Incident evidence (LORE-067, corrected by LORE-067-R3) lives beside those rows, not inside them:

- The source is `.coding-hermes/board/events.jsonl` (and `tasks.jsonl`) resolved against the **current working
  directory** and its parent (`lore/incidents.py`). Run audit from a different directory and the incident facts
  change; when no board is found it degrades to "no incidents" with `rc=0` and `coverage_note` says the source was
  unavailable.
- `runbook_compiled` means **a runbook exists** (`check_count > 0`) for the curated classes. The
  `unclassified` bucket is the LORE-072 exception: it reports `runbook_compiled: true`
  **compiled-by-design** (its runbook object is compiled; the zero executable-checks list is the
  design, LORE-051/LORE-066) and carries a `compile_note`; executability health for it lives in
  `check_count`/`command_count`. It is not an incident flag (that was
  LORE-067-R2, fixed).
- A class named by a structured `class_id` in an **in-window** event is reported even when the registry has never
  heard of it: it appears in `summary.uncovered_classes`, and `summary.incident_count` carries the in-window event
  count. That is the "incidents but no runbook" question from PRD US-3 — a novel class no longer disappears.
- The board-task signal is time-bounded and evidence-only: a task counts only if it carries a structured
  incident/closure marker (`source`/`kind`/`type`/`event_type`/`action` = `incident`/`closure`…) AND its own
  `created_at`/`updated_at`/`completed_at`/`ts` falls inside the window. Old task prose that merely names a class id
  is **not** an incident (that was LORE-067-R3's second half, fixed).
- `summary.total_classes` is still the **size of the registry tuple (14)**, not a count of classes the fleet actually
  hit. Read `incident_count` / `uncovered_classes` for the fleet reading.

The fields that ARE honest and must stay that way: `last_validated` reports `"no data"` until a human attests (no
code path writes it — a lint run is not attestation) and `summary.note` says so; `status`/`stale_reason` come from the
local lint ledger (`LORE-064` wiring).

Cost: 68.0 ms ± 14.6 warm `lore audit --format json` on the repo's 5,127-row ledger (60.6 ms ± 5.8 with no ledger at
all — the rest is interpreter startup), 146 ms at 10× rows, 1.17 s at 100× (512k rows). The ledger is read **once**
per invocation (one `openat`, verified with strace — `PERF-2`).


## `lore absorb` proposals are real UPDATES (LORE-069 fixed 2026-10-22) — the run-14c caveat no longer applies

Run-14c (2026-10-20, HEAD `29bdbef`) found that every absorb proposal carried
`"action": "new"` with `added` byte-identical to the existing runbook — the diff
engine existed but no production caller passed `existing`. **LORE-069 closed
this**: `absorb_proposal` (lore/absorb.py) now compiles the class's existing
runbook, folds the trail evidence (swept blocks, or the lesson text parsed with
the same tolerance the sweep uses) into the fresh side, and calls
`propose(class_id, existing=..., fresh=...)`.

What this changes on the surface:

- Every absorb payload is `"action": "update"` — a curated class with a trail
  that adds evidence gets a NON-EMPTY `added.evidence_trail` naming the
  trail-derived blocks; `removed` stays `{}` (the fold is append-only).
- The payload carries a per-block list: `{kind, detail, source, observed_at,
  outcome}` where `outcome` is the closed vocabulary `"dead-end"`/`"observed"`
  (PRD US-2's "dead ends marked dead" — structured, not prose).
- A trail that adds nothing is an explicitly EMPTY update (`added`/`changed`/
  `removed` all `{}`, action still `update`, never a fake `"new"`).
- Propose-not-write still holds: nothing is written, ever.

Do read `action` as truth now — but the delta still only covers the
evidence_trail section (checks/ladder/guardrails come from the curated registry
and do not move from a trail). `lore show <class> --format json` remains the
full-runbook artifact; the absorb proposal is the DELTA artifact.

Cost if you are gating on it: `absorb` runs at the interpreter floor (49.7 ms ± 1.9 warm with a six-block trail,
0.08 s cold) — safe to call per incident.

## The responder entry point: `match` and `consult` do not have the same recall (run 14d, 2026-10-20, HEAD `b29cbf5`)

When you are mid-incident and pasting a symptom, the verb form you choose changes the answer.

- `lore match "<symptom>"` — label + confidence; `--explain` adds the top near-misses with their raw scores. A
  below-threshold answer is `unclassified confidence=0.00` with `evidence: none`, rc=0. That is honest
  absence-as-an-answer, **not** an error: check the near-miss block before concluding "the fleet has never seen
  this" — the top near-miss is often the class you want.
- `lore consult "<symptom>"` — tick-start form; prints `no matching runbook` (rc=0) when the text does not clear
  the gate. Same recall as `match`.
- **`lore consult --failure "<the line you just saw>"` has strictly better recall than the positional form** and is
  the form to use for a raw failure line. Verified on the same text: `consult "spawn 503"` → `no matching runbook`,
  while `consult --failure "spawn 503 while restarting"` → `gateway-drain-window`, all 7 checks with fill-in hints,
  logged as local lint history. If the positional form says nothing, retry the same text through `--failure`
  before you give up.
- The two gates behind these answers are `KEYWORD_THRESHOLD = 0.6` (long text) and `SHORT_KEYWORD_THRESHOLD = 0.3`
  (short text) in `lore/classifier.py:34-59`; a symptom that names a class's *consequence* but not its signature
  tokens can tie two classes below both gates — e.g. `spawn 503` puts `gateway-drain-window` and `spawn-hot-loop` at
  0.17 each. Naming the class's own words ("drain 503", ".env clobber", "non-fast-forward") is what clears the gate.

**Do not use this section as a recall complaint.** Paraphrase recall is a filed-and-closed family (LORE-016,
LORE-023, REVIEW-LORE-002, LORE-043, LORE-070, all complete). `docs/PRD.md:24`'s example was fixed by
**LORE-070** (complete, fad9faf): the PRD now phrases US-1 with a signature-matching phrase
(`match "gateway drain 503"`, 0.90) and notes the raw `spawn 503` alone stays unclassified — a doc fix, not a
classifier change.

Ordering contract, re-verified here: every registry class's `checks[].order` is contiguous from 1, ascending in
list position, and identical between `compile --format json` and `show --format json` — a responder can follow the
runbook top-to-bottom.

## Dogfood run 17 (2026-10-29)

At HEAD `a92b577`, the complete CLI path was re-proven: `match`, `match --explain`, `consult --failure`, `compile`, `show`, `validate` plan/execute, `audit`, `absorb` single/window, and `gate`. `compile --format json` returns a one-element JSON list; `show --format json` returns one object. The audit JSON contains `.classes` and `.summary`; a known-plus-novel event control yielded `incident_seen` for the known class and `summary.uncovered_classes` for the novel class. A fresh bunker agent installed `get-h3-lore-0.2.0` and passed the applicable install, CI, upgrade, disconnect, resource, and error-path cells; compose, UI, and persistent-state cells were inapplicable.

The PRD responder example was fixed by LORE-070 (complete, fad9faf): the PRD now matches on a signature phrase. The behavior itself is unchanged and still true: `match "spawn 503"` is an unclassified near miss, while `consult --failure "spawn 503 while restarting"` returns the gateway-drain-window runbook. Warm timings were 52.5ms for match and 74.7ms for audit over 12 hyperfine runs; cold match was 40–50ms. These are not user-noticeable, so no PERF row was filed.

## Dogfood run 18 (2026-11-23, HEAD 23f800b, v0.3.0 surfaces)

New surfaces, verified in real use:

- **Gate metrics export (LORE-EXPORT-1).** Every `lore gate` verdict writes
  `h3_lore.prom` into the textfile dir (default `/var/lib/node_exporter/textfile`;
  override with `H3_LORE_TEXTFILE_DIR`). `lore_gate_runs_total` is DURABLE across
  invocations (a QA battery's 5 verdicts were already in the counter before the
  first dogfood gate), and DENY exits 1 while still exporting. On this host the
  default dir is group-writable; on a host where it is not, the gate fails loudly
  (stderr + rc 1) — that is the documented contract, not a bug.
- **Absorb trigger (LORE-071).** `BoardEventWatcher(board, JsonCursorStore(cursor))`
  consumes a board's `events.jsonl` read-only; the cursor is owner-managed state
  OUTSIDE `.coding-hermes/`. A restart re-consume returns nothing (no replay).
  `AugerDecisionTableAdapter(path).read()` — note the method is **read()**, the
  doc page never names it (LORE-20261013) — yields `duckbrain-row` blocks with
  `source=auger:<table>:<row_id>` provenance. Both feed `absorb_sweep(blocks,
  source=...)` → in-memory proposals with the proposal-only note; nothing is
  written anywhere.
- **Dependency drift.** `scripts/dep-drift.sh` is a 1.5 s read-only compare of
  `uv.lock` against PyPI ("N of M locked packages behind PyPI latest"; the local
  `get-h3-lore X.Y.Z` line is the version stamp). The systemd user units
  (`lore-dep-drift.timer/.service`, `lore-validate.timer/.service`) ship NOT
  enabled and are armed deliberately. **Caveat learned live (LORE-20261012):** a
  missed schedule is silent — the timer records `LastTrigger`/`Result=success`
  even when the service never ran, and user-service journal entries may not
  exist at all. The only honest check is the report log's mtime
  (`~/.local/share/lore/dep-drift.log`, `weekly-validate.log`); check it after
  every scheduled Monday before trusting the surface.

Numbers at HEAD 23f800b (loadavg 16.4 / 16 cores): warm match 102.3±12.3 ms
documented (`uv run`) / 98.6±14.0 raw venv, gate verdict+export 54.7±5.6 ms,
cold match 0.05–0.07 s; fresh-box battery 24 rows, applicable cells all OK/PASS
(docker-deploy/chaos-shutdown SKIPPED = live-host safety gate, not product).

## 2026-11-26 observed CLI forms

`lore compile --class gateway-drain-window --format json` returns an array; `lore consult --failure "spawn 503 while restarting"` uses its own human-readable output and does not accept `--format`. Default `lore validate` is plan-only; use `--execute` only after reviewing the checks and environment. See `docs/dogfood/2026-11-26-integration.md` for the bounded run and its installation follow-up.


## Dogfood run 19 — shipped logsey export shape is not absorb-compatible

The installed logsey 0.2.1 command `logsey export --window 1h --format md` emits a `## logsey evidence block` followed by Markdown table rows. At the measured lore tree, the exact saved export had 42 rows, no fenced block and no bare ISO evidence lines. Feeding it to `lore absorb --window 1h --source dogfood-dagger --trail-file ...` returned exit 0 with `no classifiable evidence blocks in the trail`, and produced no proposals; a second export reproduced it. The earlier trail contract below remains useful for hand-built fixtures, but it is not the live producer contract. This recurrence is filed as LORE-020-R2.

## Dogfood run 20 — the live md export DOES parse now; the json document does not

At measured tree `3c36efa` (fix `6d81c3f`), fresh producer output is consumed.
`logsey export --window 24h --format md` (23,084 bytes, 201 pipe-table rows,
`## logsey evidence block` header, no fence) fed to
`lore absorb --window 24h --source dogfood-dagger --trail-file <export>` gives
rc 0 and ONE `unclassified` proposal carrying 201 evidence entries. An
absolute-range export of a real gateway drain window splits correctly into
`unclassified` (199) + `gateway-drain-window` (2), and the documented stdin
path (`cat export.md | lore absorb --window 10m`) produces the identical
grouping. When you have a real export, do NOT hand-build a fenced fixture: the
table form is accepted.

The fenced-block paragraphs above describe the legacy PRD-level shape. They are
still accepted, but they are not the shape logsey 0.2.1 emits. The user-facing
`LOGSEY_EXPORT_SHAPE_HINT` error text names the markdown-table shape and the
legacy fenced shape (LORE-20261015, landed `fedb447`); it does NOT name the JSON
document shape even though the parser accepts it (see next paragraph).

`logsey export --format json` — ONE raw document with top-level `columns` and
`rows` arrays, no header and no fence — IS accepted since LORE-20261016
(`9772f56`). Verified at `dcb42cc` (2026-12-05): a 200-row document returns rc 0
with 3 proposals / 200 evidence entries (unclassified 195,
gateway-drain-window 4, guard-degradation 1), and stdin gives the same result.
Two limits a caller must know: every row needs a non-empty `message` cell, so a
custom `--sql` aggregate such as `SELECT class, count(*)` fed as json exits 2
with `error: logsey JSON document row has no message` (the md form accepts the
same projection, minus its own header caveat below); and a TRUNCATED document is
treated as unclaimed text — rc 0 `no blocks found` — because it has no header
and no fence. If you hand-build an aggregate for lore, include a message-like
column or use the md form.

Cost observed on a 16-core host: absorb of the 201-block export 89.8 ± 8.4 ms
(hyperfine n=10), match 71.2 ± 7.4 ms. The producer itself took 109–162 s with
its stale-index warning — that wait is logsey's, not lore's. Fresh-machine
battery at this tree: identity binding must be the remote-resolved `lore`, and
`BUNKER_QA_PROJECT_IDENTITY=get-h3/lore` is refused TARGET-INVALID.

One parser caveat when you use the producer's `--sql` option: a projection
whose column names are outside the parser's fixed header vocabulary (for
example `SELECT class, count(*) FROM logs GROUP BY class`, header
`class | count`) makes the table HEADER parse as one evidence block, so the
proposal carries 143 real rows plus one fabricated `class | count` entry
(LORE-020-R2-R2, P3). The default export columns (`rowid/source/ts/level/
message`) are unaffected.

A second non-data row has the same effect: when an md export is truncated, the
producer appends a sentinel row (`| ... | 1131 more rows — refine WHERE or run
'logsey index rebuild' for full SQL |`) and `lore absorb` counts it as one
evidence entry, so a 200-row export reports 201 entries. If the count matters,
cross-check the producer's own `N rows` trailer or use `--format json`.

## Run 21 (2026-12-05, tree dcb42cc) — verified numbers

- `match "drain 503"` 62.7 ± 5.8 ms warm (hyperfine n=20); `absorb` md 201
  entries 102.5 ± 33.0 ms; `absorb` json 200 entries 76.6 ± 5.3 ms; `audit
  --format json` 56.9 ± 3.5 ms (n=10 each, loadavg 7.2–7.9); cold first
  process 0.05–0.07 s. Nothing a user notices — do not optimise this surface.
- The five documented README example strings still reproduce byte-exactly; the
  unknown-class ladder is rc 2 for `match --class`, `show`, `compile`.
- `audit` prints `summary: 14 rows` and its JSON reports `total_classes=14`
  (the README-14 wording fix).
- Gate: `--decision absorb` rc 0 ALLOW, `--decision no-new-lesson` without a
  reason rc 1 DENY, and both verdicts export to the Prometheus textfile.
- The fresh-machine battery at this tree (bunker-mvp, agent destroyed) passed
  fresh-install/lint/tests/ci-pass/upgrade, chaos-resource, chaos-corruption and
  a genuinely network-cut chaos-disconnect; deploy/shutdown cells are
  safety-skipped and compose/UI are N/A.
- The 125–140 s you may see around `logsey export` is the producer's stale-index
  scan, not lore; `logsey index rebuild` is the fix for that wait.


## Run 23 (2026-12-10, HEAD b76193b, v0.3.2) — three ways this tool can tell you something untrue

The lookup itself is solid at this tree: a pasted symptom resolves at 0.90 to the right class with
the right runbook, and all 13 curated class names round-trip to their own id. The traps are in the
evidence *around* the answer.

**1. `Last lint-validated … on this box` can come from the test suite, not from a lint.**
`tests/test_lore016_qa_audit.py` runs `validate --execute` in the checkout, and that helper does not
redirect the history file, so running the suite writes records for classes nobody linted. `.lore/`
is gitignored, so `git status` stays clean and nothing warns you. Before you believe a freshness
line, check the record's runner:

```bash
tail -1 .lore/validate-history.jsonl    # who ran it, and with what argv?
```

A record whose `runner`/`argv` names pytest or a stub is not box evidence. Real lints come from
`lore validate --execute` that you started. Re-lint the class yourself before trusting "still
works?": one `validate --execute` costs well under a second.

**2. Incident availability and class attribution are separate.**
In this historical run, `coverage_note` incorrectly reported the source unavailable even though
`summary.incident_count` was non-zero. Current audit output distinguishes a missing source from
a source read with zero in-window class attributions. To inspect structured class IDs directly:

```bash
grep -c '"class_id"' .coding-hermes/board/events.jsonl
```

A zero grep count does not establish the in-window attribution count: inspect the records and
use `incident_count` for the number of in-window events.

**3. `gate` exits non-zero on a healthy decision when the metrics directory is not writable.**
`lore gate --decision absorb …` prints `GATE: ALLOW`, writes the `--record` row, and then returns 1
with `error: cannot export gate metrics: … Permission denied`. That is documented (`docs/INSTALL.md`,
"Export failure … exits non-zero … do not treat that failure as a denial"), and on a shared box the
textfile directory is often owned by whoever last deployed node_exporter. If you script on the exit
code, point the export somewhere you own:

```bash
export H3_LORE_TEXTFILE_DIR="$HOME/.lore-metrics"   # create it; gate then exits on the verdict only
```

If you script on the printed decision instead, ignore rc=1 when the last stderr line is the metrics
export — but never ignore rc=1 from a `DENY`.

**Cost, measured this run** (13k-row ledger, one box, 16 cores): `consult` ~90 ms warm, `audit`
~103 ms, `compile` ~64 ms; at 105k rows (≈8× growth) consult ~0.30 s, audit ~0.34 s. Every verb is a
fresh process that re-reads the ledger, so on a long-lived box expect the ledger to dominate the
number, not the query; nothing here needs a cache.

2026-12-11 bounded re-walk at `145fb09`: `match 'drain 503'`, `consult 'drain 503'`, and `compile --class gateway-drain-window --format md` return a proposal with seven checks. `validate --class gateway-drain-window --format md` is a plan only; it does not execute or prove recovery. On a fresh agent the pip-editable installed CLI ran match and consult; the documented uv quickstart was not verified in that run.
