# Run 21 evidence — lore at dcb42cc (2026-12-05)

Tick `lore-dogfood-2026-12-05-16-38-04`. Measured tree
`dcb42cc1854384fe952f2124ad6344dd9bb3ea96` (= `origin/main`), extracted with
`git archive` into a scratch root and installed with `uv sync --extra dev`; a
`git clone --shared` of the same sha carried the suite (the archive has no `.git`).

| file | what it holds |
|---|---|
| `probe-run21.sh` | the exact probe rig (re-runnable; takes the scratch paths at the top) |
| `probe-results.txt` | documented README examples, exit ladder, consult/compile/show/validate/audit/gate results |
| `absorb-shapes.txt` | md vs json absorb tallies on the same fresh producer window, plus the negative shapes |
| `perf.txt` | hyperfine means for match/absorb/audit and the cold one-shots |
| `bunker-cells.txt` | every bunker-qa cell, status and detail at this tree |
| `bunker-evidence.jsonl` | the 28-row battery ledger, copied byte-for-byte from the durable QA root |
| `bunker-manifest.json` | the battery's own digest manifest |
| `chaos-disconnect.txt` | `NETWORK_CUT_APPLIED` + 595 passed (the cut is real, not vacuous) |
| `chaos-errorpath.txt` | argparse missing-subcommand log (the harness-owned QA-LORE-9 cell) |

Battery digest from `bunker-qa.sh collect`:
`EVIDENCE-SHA256=a7560d29e4d2ac1022a5bd764253d9586e650a1f91e0f9305a0d44ebf300dfb5 EVIDENCE-ROWS=28`,
produced at `/home/kara/.hermes/qa/evidence/lore/qa-20261205T165453Z`, agent
`400913c3` on bunker-mvp (destroyed; `info` answers `not_found`, list count 0).

Scratch (not committed, pruned after 24h): `/home/kara/.hermes/cache/scratch/
lore-dogfood-20261205/` — the extracted tree, the clone, the two raw producer
exports (`export-drain.md` 35,166 B and `export-drain.json` 43,598 B, window
`2026-10-03 22:20-22:30`) and the per-probe stdout/stderr files the summaries
above were generated from.

Exclusions: the raw logsey corpus and the scratch venv trees are not copied into
the repo; every number quoted in the report is re-derivable from the files in
this directory plus the two producer exports described above.
