# Verdict: LORE-20261016

**Task:** logsey --format json document must not be silently reported as an empty trail
**Evaluated:** 2026-12-02T20:20:23.290869
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: (1) feeding a minimal logsey json document (columns rowid,source,ts,level,message with at least two rows) to lore absorb --window yields proposals whose evidence entries derive from those rows (count equals fixture row count) OR exits non-zero naming the accepted shapes and the unsupported json document; (2) negative controls hold: plain non-export prose exits 0 with the honest empty message, and an export marker with no table rows still raises the explicit parse error quoting LOGSEY_EXPORT_SHAPE_HINT; (3) a regression test covers the chosen behaviour and the test-count guard is synced if the count changes. FAILIF: absorb still answers a bare empty result for the json document with no diagnostic, any negative control regresses, or the count guard fails.**
  - (1) CLI run: printf JSON doc (columns rowid,source,ts,level,message, 2 rows) | `uv run python -m lore absorb --window 2h` -> exit 0, 2 proposals with sweep.blocks_total=2 and evidence entries matching row details (gateway drain 503 / worker recovered). tests/test_evidence_json_doc.py::test_json_document_to_proposals_and_markdown_grouping asserts len(blocks)==len(ROWS) and detail/source/observed_at match rows. (2) plain prose -> exit 0 'no classifiable evidence blocks in the trail'; '## logsey evidence block\n' -> exit 2 'error: found export marker but no fenced block; accepted shape: ...' quoting LOGSEY_EXPORT_SHAPE_HINT. (3) tests/test_evidence_json_doc.py (2 tests) covers it; scripts/test-count.txt=595, live collect-only=595, `uv run scripts/check-test-count.sh` -> 'PASS: test-count guard: canonical=595 matches live=595'. Full suite: 595 passed in 5.95s.
- ✓ **The JSON-document parsing path is reachable from the `lore absorb --window` CLI entrypoint**
  - lore/__main__.py:467 calls parse_logsey_export(trail_text) on trail read from --trail-file/stdin; the columns/rows branch at lore/evidence.py:236-266 handles the JSON document. Verified by CLI run producing 2 proposals.
- ✓ **A JSON document with columns/rows but a malformed shape raises LogseyExportParseError rather than silently returning empty**
  - Row length mismatch -> exit 2 'error: invalid logsey JSON document columns/rows'; empty message -> exit 2 'error: logsey JSON document row has no message'. Both raise LogseyExportParseError (lore/evidence.py:250-260), never a bare empty result.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: (1) feeding a minimal logsey json document (columns rowid,source,ts,level,message with at least two rows) to lore absorb --window yields proposals whose evidence entries derive from those rows (count equals fixture row count) OR exits non-zero naming the accepted shapes and the unsupported json document; (2) negative controls hold: plain non-export prose exits 0 with the honest empty message, and an export marker with no table rows still raises the explicit parse error quoting LOGSEY_EXPORT_SHAPE_HINT; (3) a regression test covers the chosen behaviour and the test-count guard is synced if the count changes. FAILIF: absorb still answers a bare empty result for the json document with no diagnostic, any negative control regresses, or the count guard fails.: (1) CLI run: printf JSON doc (columns rowid,source,ts,level,message, 2 rows) | `uv run python -m lore absorb --window 2h` -> exit 0, 2 proposals with sweep.blocks_total=2 and evidence entries matching row details (gateway drain 503 / worker recovered). tests/test_evidence_json_doc.py::test_json_document_to_proposals_and_markdown_grouping asserts len(blocks)==len(ROWS) and detail/source/observed_at match rows. (2) plain prose -> exit 0 'no classifiable evidence blocks in the trail'; '## logsey evidence block\n' -> exit 2 'error: found export marker but no fenced block; accepted shape: ...' quoting LOGSEY_EXPORT_SHAPE_HINT. (3) tests/test_evidence_json_doc.py (2 tests) covers it; scripts/test-count.txt=595, live collect-only=595, `uv run scripts/check-test-count.sh` -> 'PASS: test-count guard: canonical=595 matches live=595'. Full suite: 595 passed in 5.95s.
  ✓ The JSON-document parsing path is reachable from the `lore absorb --window` CLI entrypoint: lore/__main__.py:467 calls parse_logsey_export(trail_text) on trail read from --trail-file/stdin; the columns/rows branch at lore/evidence.py:236-266 handles the JSON document. Verified by CLI run producing 2 proposals.
  ✓ A JSON document with columns/rows but a malformed shape raises LogseyExportParseError rather than silently returning empty: Row length mismatch -> exit 2 'error: invalid logsey JSON document columns/rows'; empty message -> exit 2 'error: logsey JSON document row has no message'. Both raise LogseyExportParseError (lore/evidence.py:250-260), never a bare empty result.
The logsey JSON document is now parsed into evidence blocks that flow through absorb --window into proposals (count equals row count), negative controls hold, and the regression test plus synced count guard (595) are all green.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: (1) feeding a minimal logsey json document (columns rowid,source,ts,level,message with at least two rows) to lore absorb --window yields proposals whose evidence entries derive from those rows (count equals fixture row count) OR exits non-zero naming the accepted shapes and the unsupported json document; (2) negative controls hold: plain non-export prose exits 0 with the honest empty message, and an export marker with no table rows still raises the explicit parse error quoting LOGSEY_EXPORT_SHAPE_HINT; (3) a regression test covers the chosen behaviour and the test-count guard is synced if the count changes. FAILIF: absorb still answers a bare empty result for the json document with no diagnostic, any negative control regresses, or the count guard fails.: (1) CLI run: printf JSON doc (columns rowid,source,ts,level,message, 2 rows) | `uv run python -m lore absorb --window 2h` -> exit 0, 2 proposals with sweep.blocks_total=2 and evidence entries matching row details (gateway drain 503 / worker recovered). tests/test_evidence_json_doc.py::test_json_document_to_proposals_and_markdown_grouping asserts len(blocks)==len(ROWS) and detail/source/observed_at match rows. (2) plain prose -> exit 0 'no classifiable evidence blocks in the trail'; '## logsey evidence block\n' -> exit 2 'error: found export marker but no fenced block; accepted shape: ...' quoting LOGSEY_EXPORT_SHAPE_HINT. (3) tests/test_evidence_json_doc.py (2 tests) covers it; scripts/test-count.txt=595, live collect-only=595, `uv run scripts/check-test-count.sh` -> 'PASS: test-count guard: canonical=595 matches live=595'. Full suite: 595 passed in 5.95s.
  ✓ The JSON-document parsing path is reachable from the `lore absorb --window` CLI entrypoint: lore/__main__.py:467 calls parse_logsey_export(trail_text) on trail read from --trail-file/stdin; the columns/rows branch at lore/evidence.py:236-266 handles the JSON document. Verified by CLI run producing 2 proposals.
  ✓ A JSON document with columns/rows but a malformed shape raises LogseyExportParseError rather than silently returning empty: Row length mismatch -> exit 2 'error: invalid logsey JSON document columns/rows'; empty message -> exit 2 'error: logsey JSON document row has no message'. Both raise LogseyExportParseError (lore/evidence.py:250-260), never a bare empty result.
The logsey JSON document is now parsed into evidence blocks that flow through absorb --window into proposals (count equals row count), negative controls hold, and the regression test plus synced count guard (595) are all green.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task+derived)

Overall: PASS ✓
