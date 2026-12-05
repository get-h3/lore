# run22 evidence — tick lore-dogfood-2026-12-05-16-58-37, delivery 4

Tested tree: `eb13aa9` (HEAD == origin/main at delivery; fresh `git archive HEAD` into
`~/.hermes/cache/scratch/lore-df-165837-d4`, `uv sync --extra dev` 1.62s).
Pre-fix comparison tree: `826dc33` (f79ef75^), same procedure.

| file | what it is |
|---|---|
| `classifier-names.txt` | per-curated-class round-trip probe: `classify(<class name>)` on eb13aa9. RESULT 7/13 — 6 miss, one (worktree-reap-data-loss) resolves to a DIFFERENT class at 0.90. Feeds LORE-20261019. |
| `export-md-default-1h.txt` | real `logsey export --window 1h` md block (48 data rows, live 5.7G corpus). |
| `absorb-shapes.txt` | absorb on default md / json document / custom-SQL md; the LORE-020-R2-R2 red/green (12 -> 11 evidence entries, fabricated `class \| count` header gone). |
| `absorb-md-custom-sql-fixed-eb13aa9.json` | the fixed behaviour, full proposal payload. |
| `absorb-md-custom-sql-prefix-826dc33.json` | the pre-fix behaviour, full proposal payload (red proof). |
| `audit-eb13aa9.json` | `lore audit --format json` (14 classes, incident_count=356 from the in-tree board). |
| `audit-bucket.txt` | the bucket row's JSON keys + md row — the source-side proof that LORE-051 shipped. Feeds LORE-20261020. |
| `validate-exec-eb13aa9.json` | full `lore validate --execute` report. |
| `validate-summary.txt` | outcome tally + failing orders, every one of them the documented env/index-drift class (README:422-428, INSTALL:172-179). |
| `perf.txt` | hyperfine warm numbers + first-process times + producer (logsey) cost separated from lore's. |
| `bunker-cells.txt` | the fresh-machine battery ledger (`bunker-qa.sh launch/collect`, agent 67cb51a2 @ bunker-mvp, evidence sha256 `7f365789e1d0a4ebca3c0e9a99363752dc87c20ee54cfcc1b8962ffee414978c`, 28 rows). |

Scratch-only (pruned in 24h, deliberately NOT committed): the extracted trees, the raw
logsey exports (`~/…/lore-df-165837-d4-ev/`), the full agent consoles.

No `.log` file is committed here: `tests/test_qalore7_gitignore_evidence.py` pins the global count of
`docs/qa/evidence/*.log` (open defect LORE-20261018), so this run's captures use `.txt`/`.json`.
