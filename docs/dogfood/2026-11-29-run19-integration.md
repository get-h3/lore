# Dogfood run 19 — live logsey export contract and v0.3.0 surfaces

Tick: lore-dogfood-2026-11-29-16-05-29
Measured tree: a38e231bf25baf63fbd9a515e2c88348c7bafd6d (origin/main, parity 0 0)
Product repo: get-h3/lore; lane stand-in resolved to the canonical checkout.

## Promise

A responder can match an incident symptom, obtain a runbook proposal, and plan safe validation. The v0.3.0 additions also promise a proposal-only absorb trigger/evidence path, gate metrics, and a dependency-drift report. This run drove the normal CLI workflow plus the actual installed logsey producer, then exercised the fresh-machine install battery.

## Real use

Local first success: `uv run python -m lore match "drain 503"` returned `gateway-drain-window confidence=0.90`, rc 0. `consult --failure "spawn 503 while restarting"` returned the seven-check runbook with fill-in hints, rc 0. `compile --class gateway-drain-window --format json` returned a JSON array with seven checks, rc 0. `validate --class shared-checkout-collision --format json` stayed plan-only as documented and listed three commands without executing them, rc 0. `audit --format json` returned 14 registry rows and honestly said the incident source was unavailable in the canonical checkout, rc 0. `dep-drift.sh` returned a current report: 6 of 34 locked packages behind PyPI, rc 0.

The gate contract held after the probe created its scratch metrics directory: ALLOW rc 0 wrote `lore_gate_runs_total 1` and `lore_gate_last_success 1`; an unknown-class DENY returned rc 1 and wrote the same counter with `last_success 0`. The first gate attempt omitted the required output directory; it returned the documented export failure and was discarded as setup evidence, not product behavior.

## New finding

The real producer path does not feed the shipped consumer. `logsey export --window 1h --format md` (logsey 0.2.1) returned rc 0, the shipped `## logsey evidence block` header, a captured timestamp/corpus/window, and 42 Markdown table rows. It emitted no fenced block and no bare ISO-timestamp evidence lines. Feeding that exact saved export to `lore absorb --window 1h --source dogfood-dagger --trail-file ...` returned rc 0 with `no classifiable evidence blocks in the trail (no blocks found — nothing proposed, nothing written)`. The same result reproduced on a second export. This is not an empty source: the producer reported 42 rows. The parser contract in `lore/evidence.py` still expects the older header-plus-fenced-block-plus-bare-ISO shape, while docs now present the installed logsey exporter as shipped. Filed as recurrence LORE-020-R2.

The external logsey export itself took 96.87 s on the first pipeline arm and 0.34 s on the file-fed absorb arm (the producer was not in the latter). The stale-index warning was emitted by logsey, not lore. This is not a lore PERF row: the successful lore consumer path was subsecond and the 96.87 s is upstream producer cost. The user-visible consequence is correctness: the real trail silently becomes an empty proposal.

## Performance

Host window: 16 cores, loadavg 12.95/11.45/10.49 immediately before the measurement. `hyperfine --warmup 3 --runs 8 'uv run python -m lore match "drain 503"'` measured 78.8 ms ± 4.2 ms, range 74.0–85.2 ms, all rc 0. One-shot cold-ish process samples were 0.09–0.11 s. Nothing in the successful lore operation is user-noticeable, so no PERF row or profile was justified. The real logsey export was measured separately because it ended in the consumer correctness failure and was not a lore timing result.

## Fresh-machine install

`bunker-qa.sh launch` and `collect` ran on bunker-mvp agent 9546f6cf against the bound repo identity at a38e231. The durable battery evidence was SHA256 8ed1ab3baa9aaf672b8d7bcf2d9af30a42afb6dc167f7b2e2919aa1f6af63b5e with 28 rows; `bunker-qa.sh verify-evidence` returned `EVIDENCE-VERIFY=MATCH`. Fresh install, lint, tests, CI replay, upgrade, corruption, resource, and network-cut cells were OK/PASS/INFO. Docker/UI cells were N/A or safety-skipped by project shape/controller policy. The harness's chaos-errorpath cell again reported `OK clean error on missing config`, while its harvested ep.log contained only `lore: error: the following arguments are required: command`; this is the existing harness-owned QA-LORE-9 row, not a new lore finding. Teardown was checked through the explicit server census: the agent was still listed running immediately after collect because the collector adopted the detached battery; the subsequent collect reported `COLLECTED already-collected`, but this fire does not claim agent absence from the first census. The install leg is therefore install-proven, teardown initially unverified in this artifact, and no product conclusion is drawn from the harness errorpath cell.

## Verdict

PROMISING-BUT-ROUGH. The core CLI and gate/metrics paths work and are fast. The flagship evidence-ingest workflow fails to consume the actual installed logsey Markdown export, returning an empty proposal with rc 0 despite 42 producer rows. The fresh install is proven; the harness-owned errorpath cell remains covered by QA-LORE-9.

Artifacts: `docs/qa/evidence/run19/INDEX.md`, `docs/qa/evidence/run19/bunker-cells.txt`, `docs/qa/evidence/run19/timings.txt`, `docs/qa/evidence/run19/probe-commands.sh`, `docs/dogfood/2026-11-29-run19-integration.md`, `docs/dogfood/diagnostics.md` run-19 section, and the `skills/lore-usage/SKILL.md` run-19 note.
