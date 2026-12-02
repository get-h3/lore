# Run 20 evidence index

Tick: lore-dogfood-2026-12-02-16-16-25 (delivery 1)
Measured tree: 3c36efa31725bb650ad1ae5f2bb832371d026647

Committed in this directory:

- `probe-commands.sh` — the exact producer/consumer/timing/battery commands.
- `absorb-results.txt` — proposal tallies, rc and byte counts for four arms
  (md 24h, md drain window via file, same via stdin, json document).
- `export-shapes.md` — the two producer wire shapes, values placeholder-only.
- `timings.txt` — hyperfine and one-shot numbers plus the producer's own cost.
- `bunker-cells.txt` — the fresh-machine battery cells as collected
  (`cell<TAB>status<TAB>detail`), 28 rows.

Retained outside the repo (scratch is pruned after 24h; contents are
fleet-internal log text and are deliberately not committed):

- `/home/kara/.hermes/cache/scratch/lore-dogfood-20261202/export-fresh.md` —
  fresh `logsey export --window 24h --format md`, 23084 bytes, 201 data rows.
- `.../export-drain.md` — `logsey export --window "2026-10-03 22:20-22:30"
  --format md`, 35166 bytes.
- `.../export-drain.json` — same range, `--format json`, 43598 bytes, 200 rows.
- `.../absorb-fresh.json`, `absorb-drain.json`, `absorb-stdin.out`,
  `absorb-json.out` — exact consumer outputs.
- `.../hf-match.json`, `hf-absorb.json` — hyperfine JSON.
- `/home/kara/.hermes/qa/evidence/lore/qa-20261202T165501Z/` — durable bunker
  evidence and logs; digest
  `067b5bb7944d819d83102a6a7ca2984e6fdf78e67a932020e72b21b30c693f92`;
  `bunker-qa.sh verify-evidence` = MATCH, 28 rows.

Key observations:

- The LORE-020-R2 fix holds on fresh producer output: a 201-row md export now
  yields one `unclassified` proposal with 201 evidence entries (run 19 at
  a38e231 got an explicit empty at rc 0).
- Real per-class grouping works on real rows: the 2026-10-03 drain window
  grouped into `unclassified` (199) + `gateway-drain-window` (2), identical on
  the documented stdin path.
- The producer's `--format json` document (200 rows, 43598 bytes) is answered
  with an empty result at rc 0 — no diagnosis, no shape hint.
- Fresh-machine battery: agent `efb28188` on bunker-mvp, tested HEAD 3c36efa;
  fresh-install/lint/tests/ci-pass/upgrade/chaos-corruption OK,
  chaos-resource PASS, chaos-disconnect INFO, docker/compose/UI N/A or
  safety-skipped by project shape and live-host policy; chaos-errorpath is the
  existing harness-owned QA-LORE-9 surface, not refiled. Agent destroyed; info
  `not_found`; list count 0.

Setup evidence (not product behaviour): the first launch attempt declared
`BUNKER_QA_PROJECT_IDENTITY=get-h3/lore` and was refused `TARGET-INVALID`
because the remote-resolved repository identity is `lore`; the corrected
binding produced the run above.
