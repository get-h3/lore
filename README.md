# lore

### Six greps across three archives to find what fixed it last time. One lookup that proves the fix still runs.

Runbook compiler — **"how did we fix this last time, and does it still work?"**

---

## The question lore answers

> **"How did we fix this last time — and does it still work?"**

Every incident generates world-class runbook material, and it evaporates into
chat archives. The gateway restart doctrine took **four incidents + a
compaction-boundary loss** to formalize; the scheduler cooldown authority model
was learned across **SCHED-GAP-025 → SCHED-GAP-121** — the same class of drift
bit twice; the `.env`/`.env.example` clobber's one-line cure survived only in
one session transcript. Six-grep investigations, again and again.

`lore` compiles a fleet's actual incident history into living, re-validated
runbooks per failure class — each carrying the real queries and commands that
diagnosed it last time — and turns the six greps into **one runbook lookup**.

## Quickstart

From a clean checkout, in under two minutes. Every command below was run and
its output pasted verbatim; the full walkthrough lives in
[docs/INSTALL.md](docs/INSTALL.md).

```sh
git clone https://github.com/get-h3/lore
cd lore
uv sync --extra dev
```

Note: bare `uv sync` (without `--extra dev`) is not enough for running tests —
tests need `--extra dev`. If pytest cannot import `lore`, you skipped it; the
suite fails fast with that reminder.

Ask lore to match a symptom against its failure-class registry:

```sh
uv run python -m lore match "drain 503"
```

Real output:

```
gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain
```

Another real symptom, a different class:

```sh
uv run python -m lore match "secret .env clobber"
```

```
secret-env-clobber	confidence=0.90	evidence: signature:.env clobber; keyword:.env; keyword:clobber
```

And a symptom that matches nothing curated:

```sh
uv run python -m lore match "the coffee machine is making a weird noise"
```

```
unclassified	confidence=0.00	evidence: none
```

That is not a failure. **Absence is a first-class answer in this tool's own
doctrine**: an unknown symptom says `unclassified` loudly rather than
pretending to recognize it. Inventing classes without approval is not allowed;
absorbing into `unclassified` always is.

### Near-misses (evidence echo)

Add `--explain` to a match and the classifier echoes the top-3 below-threshold
candidates with their raw keyword scores — evidence only, never a label:

```sh
uv run python -m lore match "gateway drain 503" --explain
```

```
gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain; keyword:gateway
unclassified	confidence=0.00	evidence: none
near-misses:
  guard-degradation  score=0.17  (1/6 keywords: gate)
```

If a symptom gets `unclassified`, the near-misses section shows which curated
class was *nearly* named and what its keywords are, so you can phrase the
symptom the registry's way. Nothing is auto-labeled — the registry stays closed.

Now compile the runbook for the class you just matched:

```sh
uv run python -m lore compile --class gateway-drain-window --format md
```

Abridged real output (the `--format json` variant prints the same structure as
JSON):

````text
# Runbook: Gateway drain window (`gateway-drain-window`)

- **Status:** proposal
- **Last validated:** no data (never validated)
- **Provenance:** Compiled by lore.compiler from the curated class registry (lore.classes) and the fleet's incident history. Operator approval required to publish (propose-not-write).
- **Signature:** `drain\s+503`

## Checks (in order)

### Check 1 (read-only)

```sh
logsey query "SELECT message, ts FROM logs WHERE message LIKE '%drain 503%' AND ts >= now() - INTERVAL 30 MINUTE"
```
- Healthy: no rows
- Incident: 503s on in-flight requests while the gateway restarts/reloads
- Decision: confirm the class signature before touching anything
````

Note the two honesty fields: **Status: proposal** and **Last validated: no data
(never validated)**. The compiler emits a proposal and never writes a published
runbook to disk — publishing requires operator approval. A runbook that has
never been re-validated says so rather than carrying a confident-looking date.

An unknown class is refused rather than invented (the registry is closed):

```sh
uv run python -m lore compile --class does-not-exist ; echo "exit=$?"
# exit=2
```

Run the tests and lint that gate every change (see
[CONTRIBUTING.md](CONTRIBUTING.md) for the full contributor workflow):

```sh
uv run pytest -q        # 614 passed
uv run ruff check .     # All checks passed!
```

### Or install it as a tool

Zero runtime dependencies, so installation is instant:

```sh
uv tool install git+https://github.com/get-h3/lore
lore match "key rotation expired"
```

If a `lore` executable already exists on your PATH, check the tool name before
upgrading. The distribution was renamed to `get-h3-lore`, so a tool installed
after the rename is recorded under the new name and `uv tool upgrade lore`
answers "`lore` is not installed". Move an older tool across the rename by
uninstalling the old name and installing again with the command above:

```sh
uv tool uninstall lore          # only for a tool installed before the rename
uv tool install git+https://github.com/get-h3/lore
uv tool upgrade get-h3-lore     # upgrades after the rename
```

The same rename applies to the installed distribution: installing the current
tree over an older release leaves the old `lore` distribution in place, so
uninstall it first. `scripts/upgrade-path-check.sh` proves that migration end
to end (old tag -> current tree -> one distribution, working `lore` command).

If you intentionally need to overwrite an existing tool that owns the `lore`
executable name, use:

```sh
uv tool install --force git+https://github.com/get-h3/lore
```

`--force` is appropriate only for that deliberate overwrite; otherwise, keep
the existing installed version rather than clobbering its executable.

> **Never `pip install lore`.** That distribution name on PyPI belongs to an
> unrelated third-party package (instacart/lore) — this project is **not**
> published there, and never will be under the bare name. The PyPI
> *distribution* name reserved for us is `get-h3-lore`, but publishing is not
> enabled: install from source (`uv sync`) or via `uv tool install` from the
> git URL above. The import package (`import lore`) and the console command
> (`lore ...`) stay exactly as they are.

```
key-rotation-expiry	confidence=0.90	evidence: signature:rotation expired; keyword:expired; keyword:rotation
```

## What the classifier knows today

The curated registry holds **13 failure classes** plus an explicit
`unclassified` bucket:

`gateway-drain-window` · `shared-checkout-collision` · `secret-env-clobber` ·
`disk-pressure-corruption` · `cooldown-pin-drift` · `key-rotation-expiry` ·
`guard-degradation` · `spawn-hot-loop` · `ingest-backfill-gap` ·
`gateway-guard-violation` · `docs-count-drift` · `worktree-reap-data-loss` ·
`fast-forward-push-reject`

Each class carries signature patterns and keyword evidence; matches print the
class id, a confidence, and the evidence that drove the match — never a naked
assertion.

## Who this is for

- **The 3 a.m. incident responder** (human on-call operator, PRD US-1): paste
  the symptom line you just saw and get the failure class the fleet has seen
  before — with the evidence that identifies it — instead of searching chat
  archives by memory.
- **The post-incident scribe** (PRD US-2): today's classifier is the taxonomy
  spine that the planned absorb/audit workflow will file updates into, so
  yesterday's fix becomes next time's runbook.
- **The runbook auditor / coverage reviewer** (PRD US-3): the same registry
  gives coverage reviewers a fixed vocabulary of failure classes — incidents
  that resolve to `unclassified` are gaps you can *see*, not a confident zero.
- **The cold-start agent on a new box** (PRD US-4): a first responder that
  starts with the fleet's scar tissue instead of zero. Classes ship inside the
  lore package, so a fresh clone or wheel install delivers all 14 by code
  distribution; `lore match` finds the class; `lore compile` prints the
  compiled runbook as a proposal. A dedicated `lore sync` verb for pulling
  updated runbooks from a central store is deferred (see RUNBOOK-STORE.md).

## Why this exists

**Runbooks rot because they're written prose, and prose has no execution feedback.** The fleet's lived proof, three cases deep:

1. **The gateway restart doctrine** took four incidents and a compaction-boundary loss to formalize: batch config changes, pause-first under load, expect up-to-30-min drain 503s. The knowledge existed only in scattered session summaries and one memory note ("drain 503s kill ticks") — invisible to a fresh agent hitting the same wall.
2. **The scheduler cooldown authority model** (DB vs `fleet.toml` dual-store pins, `--verify` tripwire) was learned across SCHED-GAP-025 → SCHED-GAP-121 — the *same* class of drift bit twice, a year-class apart in fleet maturity, because the first lesson lived in an AGENTS.md paragraph nobody re-reads at incident time.
3. **The `.env`/`.env.example` clobber** had a one-line cure (container-env repair) that survived only inside one session's transcript. The next operator hits the same wall with no runbook — recovery took reading Docker env by hand and diffing four secret generations.

The pattern: **every incident generates world-class runbook material, and it evaporates into chat archives.** Bane's audit doctrine says findings must be *re-findable*; today they're re-findable only by whoever remembers the keywords.

## What a runbook carries

Per **failure class** (classified from the incident trail: drain-window, shared-checkout collision, secret clobber, disk-pressure corruption, cooldown drift, key-rotation, …):

- **Signature:** the log/logsey pattern that identifies the class (from B1's message-classes)
- **Checks in order,** each with: the exact command/query, expected healthy vs incident output, and *what decision it drives*
- **Recovery ladder** with guardrails (what NOT to run — the fleet's "never `--apply` on cooldown policy", "USR1-only restarts" class of law)
- **Evidence trail:** links to the DuckBrain rows, board events, and commits where each step was learned
- **Provenance + freshness:** which incidents fed it, last-validated timestamp

Where compiled runbooks will be stored — a central registry in the fleet's
DuckBrain namespace plus materialized per-repo `runbooks/` directories,
git-tracked so updates travel with code and pass human PR review — is decided
in [docs/RUNBOOK-STORE.md](docs/RUNBOOK-STORE.md) (design, not yet implemented).

## QA/dogfood findings close through the absorb-gate (LORE-009)

QA cycles (`qa-dagger`) and dogfood runs (`dogfood-dagger`) find lessons the
same way incidents do — so they close through the **same** absorb-gate, with
a provenance marker instead of a separate flow:

1. The QA/dogfood run surfaces a lesson for an existing class →
   `lore absorb --class <id> --lesson "<text>" --source qa-dagger` prints the
   runbook-update PROPOSAL (stdout only, `--source` recorded in the payload).
2. On close, the decision goes through the gate like any incident closure:
   `lore gate --decision absorb --class <id> --lesson "<text>" --source dogfood-dagger`
   (or `--decision no-new-lesson --reason "..."` when nothing was learned).
   Two provenance flags are available: `--ref <board-row-or-incident-id>`
   carries the row/incident id the decision closes, and `--decided-at
   <ISO-8601>` records when it was decided — never invented when omitted.
   Example: `lore gate --decision no-new-lesson --reason "covered by v0.1 docs"
   --ref QA-LORE-2`.
   With `--source`, the verdict line carries it: `GATE: ALLOW (absorb -> <id>)`
   `source: qa-dagger`. Omitted, the output is byte-identical to the original
   gate — default behavior is unchanged.
   With the opt-in `--record PATH` (REVIEW-LORE-001), an ALLOWED verdict also
   APPENDS one JSONL audit record to PATH so the approval can be audited
   later (`decided_at`, `decision`, `class_id`, `lesson`, `reason`,
   `ack_ref`, `source`, `allowed`, `errors`, `tool_version` — grep-stable,
   one JSON object per line, appended per invocation). Denials do not write
   audit records, but both verdicts export metrics (see Observability).
3. The registry stays closed either way: an unknown class is still denied;
   the gate does not publish or modify runbooks.

## Observability

Every gate verdict updates `h3_lore.prom` atomically in the node_exporter
textfile directory, `/var/lib/node_exporter/textfile` by default. Set
`H3_LORE_TEXTFILE_DIR` to an existing writable directory to override it.
`lore_gate_runs_total` counts exported verdicts; `lore_gate_last_success` is
1 for ALLOW and 0 for DENY. Export failure is reported on stderr and exits
non-zero. An optional ALLOW audit record may already have been appended when
an export fails; do not treat that failure as a denial.

## Tick-start consult (title mode)

Besides the guard-failure mode above, `lore consult` takes a task title (and
optionally a `--detail`) and returns the matching runbook refs for tick-start
context — the same pattern the fleet's dispatch flow uses. Fail-open: no match
is an empty result and **exit 0**, never an error. LORE-055: the title is
required — no title and no `--failure` exits 2 with a concise usage error
instead of silently printing "no matching runbook".

```sh
uv run python -m lore consult "gateway drain 503" --json
```

Real output:

```json
{
  "matched": true,
  "matched_classes": ["gateway-drain-window"],
  "runbook_refs": [
    {
      "class_id": "gateway-drain-window",
      "name": "Gateway drain window",
      "status": "proposal",
      "last_validated": null,
      "check_count": 7
    }
  ],
  "elapsed_ms": 4.2
}
```

- The title (and `--detail`, classified together with it) is matched against
  the failure-class registry; `runbook_refs` carries lightweight refs only —
  never the runbook payload.
- Titles are short, so short texts get a proportionate keyword gate (LORE-043):
  a text of **at most 8 words** (the board census' title 25th percentile)
  accepts keyword evidence at a **0.3** gate instead of the long-text 0.6 —
  the 4-word title `worker worktree checkout collision` (3/8 keywords =
  0.375) labels `shared-checkout-collision` at capped keyword confidence.
  The honesty rule is unchanged: below-gate texts still return
  `unclassified` (with a near-miss echo), long texts keep the strict 0.6
  gate, and keyword evidence never reads as signature strength.
- `--json` prints the ConsultResult as JSON (shown above); default is text.
- No match → `"matched": false`, no refs, exit 0. A pipeline can call this
  unconditionally.

## Guard-failure suggestions (LORE-009)

When a gitreins guard fails, its output can be queried for a matching
runbook — and the runbook's ordered checks are appended to the failure
output ("this class has a runbook: here are the N checks"):

```sh
lore consult --failure "<guard log tail / failure output>"
```

On a class match it prints the class id and the ordered checks; on no match
it prints `no matching runbook` and exits 0 — **fail-open, never an error**,
so a guard pipeline can append this unconditionally. The library entry point
is `lore.consult.consult_failure(text)` (same contract as `consult()`).

## Design laws this repo inherits

- **Evidence or it did not happen.** Every number links to the row, log line or
  commit that produced it. No summary without a drill-down.
- **Honesty labels are renderer-enforced.** Missing data renders as "no data",
  never as zero.
- **Absence is a first-class answer.** If the tool cannot see something, it says
  so loudly rather than reporting a confident zero.
- **Budget is the spec.** A tool that costs more than it answers gets uninstalled.

## The agent-ops line

Four tools that turn a fleet's operational exhaust into queryable, provable
truth. Same spine: evidence-first, honesty-labeled, pocket-scale.

| Tool | The question it answers |
|---|---|
| logsey *(private)* | What happened on this box? |
| pulse *(private)* | What was the machine doing when it failed? |
| [lore](https://github.com/get-h3/lore) | How did we fix this last time — and does it still work? |
| digest *(private)* | What needs me today? |

Standalone tools; pairs compound — pulse joins logsey, digest cites everything.
(logsey, pulse, and digest are private / not yet public — no repository links
until they are.)

## Status

Development version stamp **0.3.0**, released **2026-11-21** as tag **v0.3.0**
(commit `c769be4`) — see the
[CHANGELOG 0.3.0 section](CHANGELOG.md#030--2026-11-21) for what shipped.
Tags with GitHub Release objects: **v0.1.0** (2026-09-24, commit `c655666`),
**v0.2.0** (2026-11-16, commit `165cc8f`), and **v0.3.0** (2026-11-21,
commit `c769be4`). Run `git rev-list --count v0.3.0..HEAD` for the current
checkout's commits since v0.3.0. Kicked off 2026-09-23. **Nothing is published to PyPI under any name**
— install channels are git only (`uv sync`, `uv tool install git+...`); see the
`pip install lore` warning above. Split honestly into what runs today and what
does not:

### Shipped — runs today, verified on `main`

- The failure-class taxonomy + classifier (13 curated classes + `unclassified`),
  with **614 tests passing** and a clean `ruff check`.
- The `lore match "<symptoms>"` command — the responder's entry point.
  Flags: `match [--class CLASS_ID]` filters results to only the named registry
  class (ships today; not planned-only).
- The runbook compiler (`lore compile [--class X] [--format json|md]`): emits a
  Runbook per curated class, as a **proposal** — it never writes a published
  runbook to disk. See "What a runbook carries" above for the shape.
- Evidence blocks (`lore/evidence.py`): the curated evidence-kind vocabulary
  and the logsey-export contract parser. Logsey's `export` subcommand shipped
  on 2026-10-22 (logsey 0.2.1, commit 43e2e55, LOGSEY-104), but its wire
  format is not frozen — the observed header is `## logsey evidence block`.
  The parser accepts both that Markdown-table shape (the default the installed
  producer emits) and the documented PRD-level contract shapes, tolerantly,
  until upstream freezes the format. The machine shape parses too: a JSON
  document with top-level `columns` (an array of column-name strings) and
  `rows` (an array of arrays, one row each, as long as `columns`); each row
  maps by its column name (case-insensitive) — `message` (required,
  non-empty), `source` or `class` (attribution), `ts` or `time` (timestamp);
  any other columns pass through verbatim. A minimal document that parses:

  ```json
  {"columns": ["source", "ts", "message"],
   "rows": [["gateway", "2026-10-18T14:30:00Z", "gateway drain 503"]]}
  ```

  A row with no non-empty `message` is rejected — the
  `LogseyExportParseError` names these accepted shapes. The degradation path
  (`degrade_to_command_output`) remains for capturing raw command output
  against pre-0.2.1 logsey installs. Attaching evidence never sets
  `last_validated`.
- Zero runtime dependencies; MIT licensed; CI (build + pytest + ruff) green on
  `main`.
- The read-only command lint (`lore validate`): re-runs each runbook's checks and
  flips a drifted runbook to `stale`, carrying the reason. **Default is plan
  mode** — it lists what *would* run and executes nothing; `--execute` opts in.
  `validate [--format {json,md}]` renders the report as JSON or markdown
  instead of the default JSON.
  The report carries a machine-checkable honesty label: the lint proves commands
  *parse and answer*, **not** that recovery *succeeds*. Executed checks grade the
  runbook against the live box's logsey index state: with a stale-or-missing
  logsey index, logsey's JSONL corpus-fallback engine rejects indexed SQL with
  exit 4 (`unsupported predicate`) and those orders record `error` (the class
  flips `stale` with reason `lint drift: check N (error)`); that signal is index
  drift, not runbook drift — `logsey index rebuild` (then re-run the lint)
  restores `ok`. The weekly schedule is operator-armed, not shipped (see the
  next bullet). A real `--execute` run is also
  PERSISTED locally: one JSONL record per class is appended to
  `.lore/validate-history.jsonl` in the current working directory (git-ignored,
  per-box), and `lore consult` (both modes) plus `lore compile --format md`
  surface it for a never-attested runbook as `last lint-validated <ts> on this
  box (local history, not operator attestation); executed X/Y checks` — the
  lint result no longer evaporates, and the honesty law holds: the runbook's
  own `last_validated` stays untouched (LORE-045). The record's drift verdict
  is honestly scoped: `executed_count`/`total_checks` (derived from the
  outcomes) say how much of the runbook the lint actually exercised, so a
  `drifted_orders: []` over a mostly-template runbook can never read as "lint
  ran clean" (LORE-050). Every rendered check command — runbooks, `validate`
  plan/`--execute` output, `consult --failure` — also prints a fill-in hint
  per `<placeholder>` slot telling the operator where the value comes from
  (a log path, a health URL, an env key), never a deployment's actual value
  (LORE-050).
- **Weekly re-validation: the schedule is operator-armed, not shipped.** The
  release installs no timer and no service, so a fresh source install has none
  until an operator arms one. The lint is meant to run on a *user* systemd
  timer, and this fleet runs exactly that:
  `~/.config/systemd/user/lore-validate.timer` with
  `OnCalendar=Mon *-*-* 07:30:00` and `Persistent=true`, plus
  `~/.config/systemd/user/lore-validate.service`, whose `ExecStart` is
  `lore validate --execute --format md` run from the checkout with stdout
  appended to `~/.local/share/lore/weekly-validate.log`. Arm it per box with
  `systemctl --user enable --now lore-validate.timer`.
- **Weekly dependency drift:** `scripts/dep-drift.sh` reports locked packages
  behind PyPI latest, not vulnerabilities (`scripts/audit-deps.sh` scans those).
  It is report-only and never changes the lock or environment; failed lookups
  are marked incomplete. Install the examples in `deploy/systemd/` as
  `~/.config/systemd/user/lore-dep-drift.service` and
  `~/.config/systemd/user/lore-dep-drift.timer`, then run
  `systemctl --user daemon-reload` and
  `systemctl --user enable --now lore-dep-drift.timer`. The Monday 07:45
  start is staggered, not an exclusion lock, against validation.
- `lore show <class> [--evidence] [--format json|md]` — prints the compiled
  runbook for one class (human-markdown default); `--evidence` adds the class's
  provenance line plus its evidence trail. Unknown class exits 2 (the registry
  is closed).
- `lore audit [--format table|json|md]` — the PRD US-3 coverage + freshness
  matrix: per registry class, runbook-compiled, check count, real-command count
  (vs the honest `no data` sentinel), and freshness. Freshness is honest:
  `last_validated` is never auto-populated (unchanged since v0.1) — no code path
  writes it
  (a lint run is not operator attestation; operator attestation is planned,
  not implemented) — so every runbook says `no data` until a human attests.
  Never a fabricated date. Today's freshness signal is the lint itself:
  `lore validate --execute` flips a drifted runbook to `stale` and carries
  the drift reason. The registry has 13 curated classes PLUS the
  `unclassified` catch-all bucket (14 rows, never 14 classes): the bucket
  row is marked so scripted consumers can tell them apart — JSON carries
  `bucket: true` on the unclassified entry only (curated entries have no
  `bucket` key), and the table/md render it as `[bucket] unclassified` with
  `yes` in the dedicated bucket column (curated rows show `-`).
  Incident coverage (LORE-067, LORE-067-R3) is read from the board under the
  **current working directory** — `.coding-hermes/board/events.jsonl` (plus
  `tasks.jsonl`) — over a 90-day window. A class seen there gets
  `incident_seen: true`; a class named by an in-window event but absent from
  the registry is reported in `summary.uncovered_classes` (a gap you can see
  before its runbook exists), and `summary.incident_count` carries the number
  of in-window events. No board → the incident facts degrade to empty with
  exit 0, and `coverage_note` says the source was unavailable.
- The `lore absorb --window <dur> [--ns N] [--board B] [--source S]` sweep —
  parses a prior evidence trail from stdin (or `--trail-file`), classifies each
  block, groups by class, and prints per-class absorb **proposals** on stdout.
  Every proposal is a real runbook **update** (LORE-069): it diffs the folded
  trail (swept blocks, or the lesson parsed with the sweep's tolerance) against
  the class's existing runbook, so `action` is `"update"` with the
  trail-derived content named in `added.evidence_trail`, and each folded block
  carries `outcome: dead-end|observed` (PRD US-2's dead-end marking). A trail
  that adds nothing is an explicitly empty update. Propose-not-write holds:
  nothing is ever written; an empty trail is an
  explicit empty result (exit 0). `--ns`/`--board` are recorded in the proposal
  provenance (no live lookups — the flags exist for a future integration).
  `--source` (LORE-020) threads the provenance marker into every per-class
  proposal payload, same None-rule as the single-proposal path: omitted, the
  payloads keep their original shape with no `source` key.
- Absorb trigger design: [docs/ABSORB-TRIGGER.md](docs/ABSORB-TRIGGER.md)
  (board-event cursor + Auger export adapter; proposal-only, owner-installed).
- Install guide: [docs/INSTALL.md](docs/INSTALL.md) (dependency vulnerability
  scanning: "Dependency vulnerability scanning"). Runbook-store design
  decision: [docs/RUNBOOK-STORE.md](docs/RUNBOOK-STORE.md).
- Marker grammar: [docs/traceability-doctrine.md](docs/traceability-doctrine.md)
  (the `ch:trace` fields, witness forms and commit-footer rule).

### Planned / in flight — named, not promised as runnable

- **Runbook store** (central registry + materialized per-repo dirs) — design
  decided in [RUNBOOK-STORE.md](docs/RUNBOOK-STORE.md), not implemented.
- The PRD's planned interface is:

```text
lore match "<symptoms|log line>" [--class ...]
lore show <class> [--evidence]
lore absorb --window ... [--ns ...] [--board ...]   # propose updates from an incident trail
lore audit [--format table|json|md]                 # coverage + freshness matrix
lore validate [--class ...]                         # run the read-only command lint now
```

All eight shipped subcommands run today — `lore match`, `lore consult`,
`lore compile`, `lore validate`, `lore gate`, `lore absorb`, `lore show` and
`lore audit` (see `lore --help`). Still planned: runbook-store materialization.
The weekly re-validation lint ships, but its schedule does not — the package
installs no unit files, so a fresh install runs the lint only when an operator
invokes it, and the weekly timer is armed per box (see the Status section
above). See [`docs/PRD.md`](docs/PRD.md) for the full
product requirements, the design authority this repo is judged against. The
task list lives on the project board at `.coding-hermes/board/tasks.jsonl`.

## Security

Runbooks carry **operational commands**. Commands embedded in a runbook must be
reviewed before execution, must be read-only/verify-mode by design intent, and
must never embed a secret. See [SECURITY.md](SECURITY.md) for reporting
vulnerabilities and the full threat notes.

## License

MIT — see [LICENSE](LICENSE).
