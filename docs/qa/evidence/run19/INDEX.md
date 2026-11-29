# Run 19 evidence index

Tick: lore-dogfood-2026-11-29-16-05-29
Measured tree: a38e231bf25baf63fbd9a515e2c88348c7bafd6d

Sources retained outside the repo during the run:
- `/home/kara/.hermes/cache/scratch/lore-dogfood-20261129-160529/export2.md` — exact logsey export fed to lore; producer rc 0, 42 table rows, no fenced block.
- `/home/kara/.hermes/cache/scratch/lore-dogfood-20261129-160529/absorb2.out` and `.err` — exact lore consumer output and timing; rc 0, no proposals.
- `/home/kara/.hermes/cache/scratch/lore-dogfood-20261129-160529/match-hyperfine.json` — hyperfine JSON for 8 successful warm runs.
- `/home/kara/.hermes/qa/evidence/lore/qa-20261129T163004Z/` — durable bunker evidence and logs; manifest digest 8ed1ab3baa9aaf672b8d7bcf2d9af30a42afb6dc167f7b2e2919aa1f6af63b5e; verify-evidence MATCH; 28 rows.

Key observations:
- `logsey export --window 1h --format md` emitted `## logsey evidence block`, 42 Markdown rows, and no fences.
- Exact export -> `uv run python -m lore absorb --window 1h --source dogfood-dagger --trail-file export2.md` returned rc 0 and `no classifiable evidence blocks`.
- `hyperfine` match: 78.8 ms ± 4.2 ms, 8 runs, 74.0–85.2 ms, all rc 0.
- Bunker cells: fresh-install/lint/tests/ci-pass/upgrade/chaos-corruption OK; chaos-resource PASS; chaos-disconnect INFO; docker/UI N/A or safety-skipped; chaos-errorpath is covered by existing QA-LORE-9.

The bunker evidence path is outside the repo by design and must not be cited as a committed artifact without copying. The run record names the durable external path and digest; no raw host logs or credentials are copied into the repo.
