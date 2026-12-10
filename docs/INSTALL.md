# Install & first run

Everything here was run and its output pasted verbatim. If a command below does
not work for you as written, that is a bug in this document — please open an
issue.

## Prerequisites

- **Python 3.11+** (`python3 --version`). That is the only hard requirement —
  `lore` has **zero runtime dependencies**.
- [uv](https://docs.astral.sh/uv/) is recommended (it provisions the virtualenv
  and dev tools). Plain `pip` works too, but bare `pytest` exits 127 before a
  venv exists — see the AGENTS.md note.

### Installing uv

Obtaining uv on a normal surface is the official curl-to-shell installer:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

That command pipes a downloaded script straight into `sh` and downloads a
release archive to unpack — it is unreachable on gated/blocked-network
surfaces, and a bare box without an archive tool cannot unpack it either (the
installer requires `tar`; Linux/macOS artifacts are `.tar.gz` — Windows-only
`.zip` artifacts are the ones that need `unzip`). On such a surface, obtain
the uv binary manually: download the standalone release for your platform from
the [releases page](https://github.com/astral-sh/uv/releases/latest), put it
on `PATH`, and continue below.

Related bare-box notes: `uv self update` re-runs the same installer under the
hood (so it needs that archive tool too), and it is available only to
standalone-installer installs — a `pip`- or package-manager-installed uv
upgrades with its manager instead (e.g. `pip install --upgrade uv`).

## Install from source

```sh
git clone https://github.com/get-h3/lore
cd lore
uv sync --extra dev
```

> Bare `uv sync` (without `--extra dev`) is not enough for running tests — tests need `--extra dev`.

`uv sync --extra dev` provisions `.venv` plus pytest and ruff. Real output
> Versions will drift — the shape of the dependency output stays the same:

```
 + packaging==26.3
 + pluggy==1.6.0
 + pygments==2.21.0
 + pytest==9.1.1
 + ruff==0.16.8
```

On 2026-10-22 the pasted ruff is `0.16.8` (at time of writing) while `uv.lock` resolved `0.17.1`.

pip-only alternative: `python3 -m venv .venv && .venv/bin/pip install -e .[dev]`.

> **Never `pip install lore`.** The bare `lore` name on PyPI is an unrelated
> foreign package (instacart/lore) — this project is not published there under
> that name, and must never be installed from PyPI as `lore`. Our PyPI
> *distribution* name is `get-h3-lore`, but we do not publish to PyPI: this is a
> source-only install. Installing from source (as above) is the only supported
> path; `import lore` and the `lore` command are unaffected by the naming.

## Verify the install

Run the test suite and the linter — the same gates every change to this repo passes:

```sh
uv run pytest -q
uv run ruff check .
```

Real output on the current tree:

```
........................................................................ [ 27%]
........................................................................ [ 55%]
........................................................................ [ 83%]
........................................................................ [100%]
610 passed
```

```
All checks passed!
```

The count to expect is **610 tests** (56 test files: taxonomy, classifier,
compiler, evidence, validate, and the CLI/QA-coverage suites added since). If
your run says something else, you are on a different revision — check
`git log` before trusting this document.

### Dependency vulnerability scanning

```sh
pip-audit --path .venv/lib/python3*/site-packages
```

Bare `pip-audit` (and `uv run pip-audit`) resolves to the host `pip-audit`
binary and audits the HOST python environment — it reports findings unrelated
to this project (observed: hundreds of host-system findings). Scope it to this
repo's venv with the `--path` invocation above; a clean venv returns
"No known vulnerabilities found".

## First run

### `--help` — the whole shipped surface

```sh
uv run python -m lore --help
```

```
usage: lore [-h] {match,consult,compile,validate,gate,absorb,show,audit} ...

Match symptoms and compile runbooks from fleet incident history.

positional arguments:
  {match,consult,compile,validate,gate,absorb,show,audit}
    match               classify a symptom text
    consult             tick-start consult (LORE-007): attach matching runbook
                        refs to work context; fail-open (no match = exit 0)
    compile             compile runbook proposal(s) per failure class (stdout
                        only)
    validate            read-only command lint (LORE-006). DEFAULT = plan/dry-
                        run: lists what WOULD run, executes NOTHING; pass
                        --execute to run the gate-approved read-only commands
    gate                closure absorb-gate (LORE-008): machine-check a lesson
                        decision (absorb or no-new-lesson ack); exports
                        node_exporter metrics; exit 0 = allowed, 1 = denied or
                        export failed
    absorb              build the runbook-update PROPOSAL for an absorb
                        decision (stdout only — propose-not-write, nothing is
                        written)
    show                print the compiled runbook for ONE class (LORE-010);
                        human-markdown default, --format json optional
    audit               coverage + freshness matrix over every registry class
                        (LORE-010, PRD US-3); honest 'no data' freshness —
                        never fabricated dates

options:
  -h, --help            show this help message and exit
```

That is the entire shipped CLI today: eight subcommands — `match`, `consult`,
`compile`, `validate`, `gate`, `absorb`, `show` and `audit`. Anything else you
may have heard of (runbook-store materialization) is **planned** — see the
README's Status section. `lore validate` runs the lint, and the weekly
*schedule* that runs it is operator-armed rather than shipped: the package
installs no timer or service, so a fresh source install has none until you arm
one (see "What this tool is NOT" below).

`lore audit` reads its incident evidence from `.coding-hermes/board/events.jsonl`
(plus tasks.jsonl), resolved against the current working directory (one
parent-directory fallback), over a 90-day window. A missing board degrades to
empty incident facts with exit 0 and the `coverage_note` says the source was
unavailable.

### What `validate --execute` assumes

`--execute` runs the gate-approved read-only commands **on whatever box you
invoke it from**. Run it where the fleet actually runs — a host with the real
commands on `PATH`, inside a real checkout of the repo. On a bare box every
check comes back stale (`logsey: command not found`, `git status` outside a
repository, placeholder tokens never filled) — that is the lint honestly
reporting the machine, not runbook rot.

Reading the outcome classes when diagnosing:

- exit 127 — the command is not on this box (environment)
- exit 128 — not a git repository, or another git-level environment error
- shell syntax errors naming a `<token>` — template placeholders not yet filled
- everything else — genuine output drift worth investigating

Every rendered check line also prints a `fill-in:` hint per unfilled
`<token>` slot — where the value comes from (a log path, a health URL, an
env key), never a deployment's actual value. Fill the slots before `--execute`
or those checks report `template` and are never run; the `executed: X/Y
checks` line under each report says exactly how much of the runbook was
exercised (LORE-050).

### `match` — classify a symptom

```sh
uv run python -m lore match "drain 503"
```

```
gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain
```

More real symptoms:

```sh
uv run python -m lore match "secret .env clobber"
```

```
secret-env-clobber	confidence=0.90	evidence: signature:.env clobber; keyword:.env; keyword:clobber
```

```sh
uv run python -m lore match "key rotation expired"
```

```
key-rotation-expiry	confidence=0.90	evidence: signature:rotation expired; keyword:expired; keyword:rotation
```

A symptom that matches nothing curated:

```sh
uv run python -m lore match "coffee machine"
```

```
unclassified	confidence=0.00	evidence: none
```

That is not a failure — absence is a first-class answer here. An unknown
symptom says `unclassified` loudly; inventing classes without approval is not
allowed.

#### `--explain` — echo the near-misses

Add `--explain` and the classifier prints a `near-misses:` section after the
candidates — the top-3 below-threshold classes with their raw keyword scores.
Evidence only, never a label:

```sh
uv run python -m lore match "gateway drain 503" --explain
```

```
gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain; keyword:gateway
unclassified	confidence=0.00	evidence: none
near-misses:
  guard-degradation  score=0.17  (1/6 keywords: gate)
```

Use it when a symptom returns `unclassified`: the near-misses show which
curated class was nearly named and which of its keywords fired, so you can
phrase the symptom the registry's way.

### `consult` — tick-start runbook refs (fail-open)

`lore consult` classifies a task title (positional; `--detail` is classified
together with the title) and prints the matching runbook **refs** — class id,
status, check count — never the payload. Exit 0 even on no match (fail-open),
so a tick-start pipeline can call it unconditionally. LORE-055: the title is
REQUIRED — calling `consult` with neither a title nor `--failure` exits 2
with a usage error (a missing/typo'd flag must not silently read as
"no runbook matched"); a valid no-match keeps exit 0.

```sh
uv run python -m lore consult "gateway drain 503" --json
```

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

No match prints `"matched": false` (or the text equivalent) and exits 0.
Short titles get a proportionate keyword gate (LORE-043): a text of at most
8 words accepts keyword evidence at a 0.3 gate instead of the long-text 0.6
(a realistic 4-word title like `worker worktree checkout collision` carries
3/8 keywords = 0.375, which used to refuse silently). The honesty rule is
unchanged — below-gate evidence still returns `unclassified`.
The other mode, `lore consult --failure "<guard output>"`, is documented in
the README ("Guard-failure suggestions").

### `compile` — emit the runbook proposal

```sh
uv run python -m lore compile --class secret-env-clobber --format json | head -20
```

```
[
  {
    "class_id": "secret-env-clobber",
    "name": "Secret / .env clobber",
    "signature": "(?:\\.env(?:\\.example)?|(?<!\\.)env)\\s+(?:twins?|clobber|overwrite)",
    "checks": [
      {
        "order": 1,
        "command": "docker inspect <container> --format '{{range .Config.Env}}{{println .}}{{end}}' | head -20",
        "expected_healthy": "live secret-bearing values present",
        "expected_incident": "example/placeholder values (key 401s downstream)",
        "decision": "confirm the clobber before any rewrite",
        "read_only": true,
```

The human-readable form of a full runbook (`gateway-drain-window`, abridged —
the recovery ladder and guardrails sections continue below what is shown):

```sh
uv run python -m lore compile --class gateway-drain-window --format md
```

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
- Evidence: incident: PRD §The problem, measured case 1

## Recovery ladder

1. Stop config changes: batch them instead of trickling under load.
2. Pause-first under load: hold the rollout until in-flight requests finish.
...

## Guardrails (never X)

- Never restart the gateway with in-flight requests still draining from the previous restart.
...
````

Note the honesty fields: **Status: proposal** and **Last validated: no data
(never validated)**. The compiler is propose-not-write — it prints to stdout
and never writes a published runbook to disk.

An unknown class is refused (the registry is closed):

```sh
uv run python -m lore compile --class does-not-exist ; echo "exit=$?"
```

```
error: unknown class_id 'does-not-exist'; registry is closed. Known: gateway-drain-window, shared-checkout-collision, secret-env-clobber, disk-pressure-corruption, cooldown-pin-drift, key-rotation-expiry, guard-degradation, spawn-hot-loop, ingest-backfill-gap, gateway-guard-violation, docs-count-drift, worktree-reap-data-loss, fast-forward-push-reject, unclassified
exit=2
```

### Install as a standalone tool (optional)

```sh
uv tool install git+https://github.com/get-h3/lore
lore match "key rotation expired"
```

#### Upgrading across the distribution rename

v0.1.0 shipped as distribution `lore`; the current tree is `get-h3-lore` (the
import package and the `lore` command are unchanged). An installed
distribution cannot be upgraded across a rename: a plain install of the new
tree leaves the old `lore` distribution behind, so the environment ends up
with two distributions and an ambiguous `lore` command. The supported
migration drops the old distribution first:

```sh
uv pip uninstall lore
uv pip install <path-or-git-url-of-the-current-tree>
```

The same applies to a tool install: `uv tool upgrade lore` answers "`lore` is
not installed" because the tool is recorded under the distribution name — use
`uv tool uninstall lore` then install again, and `uv tool upgrade get-h3-lore`
for later upgrades.

`scripts/upgrade-path-check.sh` exercises this path end to end, offline: it
installs the `v0.1.0` tag (distribution `lore`), classifies what a naive
install-over leaves behind, then performs the migration and verifies that the
installed code — not just the reported version string — is the current tree.

> **Never `pip install lore`.** The bare `lore` name on PyPI belongs to an
> unrelated foreign package (instacart/lore). This project is not on PyPI under
> that name; its distribution name is `get-h3-lore`, and we do not publish to
> PyPI — source installs and `uv tool install` from the git URL are the only
> supported paths.

```
key-rotation-expiry	confidence=0.90	evidence: signature:rotation expired; keyword:expired; keyword:rotation
```

### The `absorb` trail contract

`lore absorb --window <dur>` reads a **prior evidence trail** from stdin (or
`--trail-file PATH`) in logsey export format (see `lore/evidence.py
parse_logsey_export` — accepted: the shipped Markdown table export (the
default: a `## logsey evidence block` header line plus pipe-table rows), the
legacy fenced block of log lines, or a `logsey --format json` document whose
shape is spelled out below), then:

1. classifies every parseable block into per-class absorb **proposals**,
   printed on stdout;
2. with `--source <marker>`, every per-class proposal carries that provenance
   marker (omitted, the payloads keep their shape with no `source` key);
3. an empty trail is an explicit empty result — exit 0, not an error; and
4. **propose-not-write**: absorb writes nothing; stdout is its only side
   effect. Separately, `lore gate --record PATH` (opt-in) appends a JSONL
   audit record for an ALLOWED verdict; gate metrics are always exported.

The accepted logsey JSON document shape: top-level `columns` (an array of
column-name strings) and `rows` (an array of arrays, one row each, as long as
`columns`); each row maps by its column name (case-insensitive) — `message`
(required, non-empty), `source` or `class` (attribution), `ts` or `time`
(timestamp); any other columns pass through verbatim. A minimal document
that parses:

```json
{"columns": ["source", "ts", "message"],
 "rows": [["gateway", "2026-10-18T14:30:00Z", "gateway drain 503"]]}
```

A row with no non-empty `message` is rejected: `lore absorb` exits non-zero
with a `LogseyExportParseError` that names these accepted shapes.

### Observability

Each gate verdict atomically updates `h3_lore.prom` in
`/var/lib/node_exporter/textfile`, or the existing writable directory set by
`H3_LORE_TEXTFILE_DIR`. `lore_gate_runs_total` counts exported runs and
`lore_gate_last_success` records 1 for ALLOW or 0 for DENY. An export error is
reported on stderr and exits non-zero. An ALLOW audit record requested with
`--record` may already have been appended before an export error.

````sh
printf 'logsey export --window 2h\n```\n2026-09-24T10:00:00 unit=loreforge gateway drain 503 while restart\n```\n' \
  | uv run python -m lore absorb --window 2h --source dogfood-dagger
````

```
[
  {
    "class_id": "gateway-drain-window",
    ...
    "source": "dogfood-dagger",
    ...
```

## What this tool is NOT

- **No published runbook store yet.** Compile output goes to stdout only;
  nothing lands in a registry or on disk. The runbook-store design (central
  registry + materialized per-repo dirs) is decided in
  [RUNBOOK-STORE.md](RUNBOOK-STORE.md) but not implemented.
- **The weekly lint runs on a timer you arm, not one we ship.** The read-only
  command lint ships today as `lore validate`; the weekly *schedule* around it
  is a **user** systemd timer, operator-armed. The package installs no timer or
  service, so a fresh source install has none until you enable one. This fleet
  runs exactly that arrangement:
  `~/.config/systemd/user/lore-validate.timer` with
  `OnCalendar=Mon *-*-* 07:30:00` and `Persistent=true`, plus
  `~/.config/systemd/user/lore-validate.service` executing
  `lore validate --execute --format md` from the checkout with stdout appended
  to `~/.local/share/lore/weekly-validate.log`. Arm it per box with
  `systemctl --user enable --now lore-validate.timer`; each Monday run appends
  its records to `.lore/validate-history.jsonl` in the checkout.
- **Weekly dependency drift:** `scripts/dep-drift.sh` reports lock pins behind
  PyPI latest; it does not check vulnerabilities (`scripts/audit-deps.sh` does).
  The report never mutates the lock or environment, and lookup failures are
  marked incomplete. Install `deploy/systemd/`'s unit examples per box as
  `~/.config/systemd/user/lore-dep-drift.service` and
  `~/.config/systemd/user/lore-dep-drift.timer`; adjust their paths and ensure
  the main checkout's venv and log directory exist. Run
  `systemctl --user daemon-reload`, then
  `systemctl --user enable --now lore-dep-drift.timer`. The Monday 07:45 start
  is staggered after validation, but does not prevent overlapping long runs.
- **Propose-not-write.** The compiler never writes to disk. Publishing anything
  requires an operator's explicit approval, by design.
- **Not a monitor.** lore classifies and compiles; it does not watch logs,
  alert, or run your recovery ladder.

## Next

- [README](../README.md) — the tool, its use-cases, and its design laws.
- [RUNBOOK-STORE.md](RUNBOOK-STORE.md) — where compiled runbooks will live,
  and why.
- [PRD](PRD.md) — full product requirements and the design authority.
