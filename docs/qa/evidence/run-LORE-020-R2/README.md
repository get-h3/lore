# LORE-020-R2 — shipped logsey Markdown export consumed by lore absorb

Fix tree: foreman-direct finish of a crashed session's implementation
(`lore/evidence.py` Markdown-export branch, mtime 2026-11-30 05:34, no live
writer at tick lore-foreman-2026-11-30-17-08-30; recovered per dirty-state
clause 15).

## Red arm (the regression, committed evidence)

docs/dogfood/2026-11-29-run19-integration.md + docs/qa/evidence/run19/INDEX.md
(measured tree a38e231): producer `logsey export --window 1h --format md`
returned rc 0, `## logsey evidence block`, 42+ Markdown table rows, no fenced
block; consumer `lore absorb --trail-file <export>` returned rc 0 with "no
classifiable evidence blocks — nothing proposed, nothing written".

## Green arm

1. Live seam: the exact run-19 command against the exact saved export
   (scratch `lore-dogfood-20261129-160529/export2.md`) now returns rc 0 with
   ONE proposal, source=dogfood-dagger, blocks_total=44, blocks_classified=44,
   evidence_trail=44. Summary: absorb-verification.txt (this directory).
2. Fixture-backed tests: tests/test_lore020r2_logsey_md_export.py against
   tests/fixtures/logsey-export-021-md.md (synthetic wire-shape twin of the
   real 0.2.1 export; no host log data committed to the public repo):
   - shipped Markdown shape parses to DERIVED-count logsey-export blocks;
   - absorb --trail-file fixture: rc 0, proposal source=dogfood-dagger,
     blocks_total == blocks_classified == derived rows > 0, non-empty trail;
   - header without table rows raises LogseyExportParseError (never silent []);
   - legacy fenced shape still parses; pipe table without the logsey header
     stays unclaimed empty input.

## Gates

- uv run pytest -q: 593 passed (was 588; +5 tests here).
- bash scripts/check-test-count.sh: PASS canonical=593 live=593, class-count=13,
  no stale count literals (README, CONTRIBUTING, docs/INSTALL, skills/lore-usage
  synced in the same commit).
- uv run ruff check .: All checks passed.

## Disclosure

The real export's row texts are fleet-internal; the committed fixture is a
synthetic shape twin, and the live verification against the real export is
summarized (counts only, no row contents) in absorb-verification.txt.
