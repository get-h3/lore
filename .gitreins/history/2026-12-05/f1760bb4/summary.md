# Verdict: LORE-020-R2-R2

**Task:** Drop markdown table header structurally via the alignment row (fix phantom evidence row)
**Evaluated:** 2026-12-05T18:12:05.034764
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: a logsey md export with a non-vocabulary header (class | count + alignment row + data rows) fed to lore absorb yields an evidence total equal to its DATA row count (header NOT counted) and no evidence detail equals the header text 'class | count'; the default-column path is unchanged (the 201-row fixture yields 201 blocks, the drain-window fixture groups into gateway-drain-window); a regression test covers the non-vocabulary header and the count-guard is synced if the test count changed. FAILIF: the header text appears as an evidence detail; or the evidence total exceeds the data-row count; or the default-column path regressed; or no regression test was added.**
  - lore/evidence.py:_markdown_table_rows (lines ~440-500) now detects the header STRUCTURALLY: an alignment row (cells of only dashes/colons) immediately after the first pipe-row sets alignment_after_first_row=True, dropping collected[0] regardless of vocabulary; the vocabulary check remains only as fallback. Manual absorb run of a 'class | count' export returned total evidence=3 (== 3 data rows) with details ['gateway-drain-window | 12','guard-degradation | 3','unclassified | 128'] and no 'class | count' detail. Regression tests tests/test_lore020_r2_r2_header.py (4 tests) pass; full suite 599 passed in 7.13s; count-guard bash scripts/check-test-count.sh -> 'PASS: canonical=599 matches live=599; class-count=13' (scripts/test-count.txt bumped 595->599). Default-column path unchanged: test_lore020r2_logsey_md_export.py (fixture logsey-export-021-md.md) and test_lore020_absorb_window.py (drain-window -> gateway-drain-window grouping) both pass.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: a logsey md export with a non-vocabulary header (class | count + alignment row + data rows) fed to lore absorb yields an evidence total equal to its DATA row count (header NOT counted) and no evidence detail equals the header text 'class | count'; the default-column path is unchanged (the 201-row fixture yields 201 blocks, the drain-window fixture groups into gateway-drain-window); a regression test covers the non-vocabulary header and the count-guard is synced if the test count changed. FAILIF: the header text appears as an evidence detail; or the evidence total exceeds the data-row count; or the default-column path regressed; or no regression test was added.: lore/evidence.py:_markdown_table_rows (lines ~440-500) now detects the header STRUCTURALLY: an alignment row (cells of only dashes/colons) immediately after the first pipe-row sets alignment_after_first_row=True, dropping collected[0] regardless of vocabulary; the vocabulary check remains only as fallback. Manual absorb run of a 'class | count' export returned total evidence=3 (== 3 data rows) with details ['gateway-drain-window | 12','guard-degradation | 3','unclassified | 128'] and no 'class | count' detail. Regression tests tests/test_lore020_r2_r2_header.py (4 tests) pass; full suite 599 passed in 7.13s; count-guard bash scripts/check-test-count.sh -> 'PASS: canonical=599 matches live=599; class-count=13' (scripts/test-count.txt bumped 595->599). Default-column path unchanged: test_lore020r2_logsey_md_export.py (fixture logsey-export-021-md.md) and test_lore020_absorb_window.py (drain-window -> gateway-drain-window grouping) both pass.
The structural alignment-row header drop correctly fixes the phantom 'class | count' evidence row, preserves the default-column and drain-window paths, adds a regression test, and syncs the count-guard — all verified by passing tests and a manual absorb run.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: a logsey md export with a non-vocabulary header (class | count + alignment row + data rows) fed to lore absorb yields an evidence total equal to its DATA row count (header NOT counted) and no evidence detail equals the header text 'class | count'; the default-column path is unchanged (the 201-row fixture yields 201 blocks, the drain-window fixture groups into gateway-drain-window); a regression test covers the non-vocabulary header and the count-guard is synced if the test count changed. FAILIF: the header text appears as an evidence detail; or the evidence total exceeds the data-row count; or the default-column path regressed; or no regression test was added.: lore/evidence.py:_markdown_table_rows (lines ~440-500) now detects the header STRUCTURALLY: an alignment row (cells of only dashes/colons) immediately after the first pipe-row sets alignment_after_first_row=True, dropping collected[0] regardless of vocabulary; the vocabulary check remains only as fallback. Manual absorb run of a 'class | count' export returned total evidence=3 (== 3 data rows) with details ['gateway-drain-window | 12','guard-degradation | 3','unclassified | 128'] and no 'class | count' detail. Regression tests tests/test_lore020_r2_r2_header.py (4 tests) pass; full suite 599 passed in 7.13s; count-guard bash scripts/check-test-count.sh -> 'PASS: canonical=599 matches live=599; class-count=13' (scripts/test-count.txt bumped 595->599). Default-column path unchanged: test_lore020r2_logsey_md_export.py (fixture logsey-export-021-md.md) and test_lore020_absorb_window.py (drain-window -> gateway-drain-window grouping) both pass.
The structural alignment-row header drop correctly fixes the phantom 'class | count' evidence row, preserves the default-column and drain-window paths, adds a regression test, and syncs the count-guard — all verified by passing tests and a manual absorb run.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
