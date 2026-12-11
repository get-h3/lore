# Verdict: LORE-20261208

**Task:** Disk-pressure signature must be negation-aware within the 60-char gap
**Evaluated:** 2026-12-10T23:43:22.110854
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: On the graded tree, lore match 'disk pressure but no corruption' does not emit disk-pressure-corruption at >=0.30 while 'disk pressure corrupted the sqlite file' and 'disk-pressure corruption' still return it at 0.90, both directions pinned by tests, and the 13-class name round-trip (each class name maps to its own id at 0.90) passes. FAILIF: the negated phrase scores disk-pressure-corruption >=0.30, or any positive fixture loses its 0.90 label.**
  - Verified by direct command output: `uv run lore match "disk pressure but no corruption"` -> 'unclassified confidence=0.00' (well below 0.30); `uv run lore match "disk pressure corrupted the sqlite file"` -> 'disk-pressure-corruption confidence=0.90'; `uv run lore match "disk-pressure corruption"` -> 'disk-pressure-corruption confidence=0.90'. 13-class round-trip: all 13 SEED_CLASSES names map to their own id at 0.9 (verified via classify(cls.name) loop). Full suite `uv run pytest -q` -> 614 passed in 11.82s; targeted `uv run pytest tests/test_lore20261208_disk_pressure_negation.py -q` -> 4 passed. Test-count guard `uv run scripts/check-test-count.sh` -> PASS (canonical=614 matches live=614). No LSP diagnostics.
- ✓ **Negation scope is correctly bounded to the 60-char gap (negator outside the gap does not suppress a legitimate positive match)**
  - Verified via classify() edge cases: 'no alerts; disk pressure corruption' -> disk-pressure-corruption 0.9, 'not sure; disk pressure corrupt' -> 0.9, 'disk pressure corruption without any doubt' -> 0.9 (negator before/after gap does NOT suppress). Negator within gap suppresses: 'disk pressure no corruption' -> unclassified 0.0. Gap boundary: 'disk pressure ' + 'x'*55 + ' no corruption' -> unclassified; 'disk pressure ' + 'x'*60 + ' no corruption' -> 0.267 (keyword fallback, negator beyond 60-char gap).
- ✓ **Negation logic is reachable from both classify() and classify_all() entrypoints**
  - _keyword_denied() is called in both keyword paths (lore/classifier.py:243 in classify, :301 in classify_all), and the signature pattern in lore/classes.py uses negative lookahead (?:(?!negator).){0,60} so the signature path is itself negation-aware. CLI 'match' reaches classify().

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: On the graded tree, lore match 'disk pressure but no corruption' does not emit disk-pressure-corruption at >=0.30 while 'disk pressure corrupted the sqlite file' and 'disk-pressure corruption' still return it at 0.90, both directions pinned by tests, and the 13-class name round-trip (each class name maps to its own id at 0.90) passes. FAILIF: the negated phrase scores disk-pressure-corruption >=0.30, or any positive fixture loses its 0.90 label. [band: pass]: Verified by direct command output: `uv run lore match "disk pressure but no corruption"` -> 'unclassified confidence=0.00' (well below 0.30); `uv run lore match "disk pressure corrupted the sqlite file"` -> 'disk-pressure-corruption confidence=0.90'; `uv run lore match "disk-pressure corruption"` -> 'disk-pressure-corruption confidence=0.90'. 13-class round-trip: all 13 SEED_CLASSES names map to their own id at 0.9 (verified via classify(cls.name) loop). Full suite `uv run pytest -q` -> 614 passed in 11.82s; targeted `uv run pytest tests/test_lore20261208_disk_pressure_negation.py -q` -> 4 passed. Test-count guard `uv run scripts/check-test-count.sh` -> PASS (canonical=614 matches live=614). No LSP diagnostics.
  ✓ Negation scope is correctly bounded to the 60-char gap (negator outside the gap does not suppress a legitimate positive match) [band: pass]: Verified via classify() edge cases: 'no alerts; disk pressure corruption' -> disk-pressure-corruption 0.9, 'not sure; disk pressure corrupt' -> 0.9, 'disk pressure corruption without any doubt' -> 0.9 (negator before/after gap does NOT suppress). Negator within gap suppresses: 'disk pressure no corruption' -> unclassified 0.0. Gap boundary: 'disk pressure ' + 'x'*55 + ' no corruption' -> unclassified; 'disk pressure ' + 'x'*60 + ' no corruption' -> 0.267 (keyword fallback, negator beyond 60-char gap).
  ✓ Negation logic is reachable from both classify() and classify_all() entrypoints [band: pass]: _keyword_denied() is called in both keyword paths (lore/classifier.py:243 in classify, :301 in classify_all), and the signature pattern in lore/classes.py uses negative lookahead (?:(?!negator).){0,60} so the signature path is itself negation-aware. CLI 'match' reaches classify().
The disk-pressure negation fix is correct: negated phrases within the 60-char gap are suppressed to unclassified while positive fixtures retain 0.90 and all 13 class names round-trip, pinned by 4 new tests and a green 614-test suite.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: On the graded tree, lore match 'disk pressure but no corruption' does not emit disk-pressure-corruption at >=0.30 while 'disk pressure corrupted the sqlite file' and 'disk-pressure corruption' still return it at 0.90, both directions pinned by tests, and the 13-class name round-trip (each class name maps to its own id at 0.90) passes. FAILIF: the negated phrase scores disk-pressure-corruption >=0.30, or any positive fixture loses its 0.90 label. [band: pass]: Verified by direct command output: `uv run lore match "disk pressure but no corruption"` -> 'unclassified confidence=0.00' (well below 0.30); `uv run lore match "disk pressure corrupted the sqlite file"` -> 'disk-pressure-corruption confidence=0.90'; `uv run lore match "disk-pressure corruption"` -> 'disk-pressure-corruption confidence=0.90'. 13-class round-trip: all 13 SEED_CLASSES names map to their own id at 0.9 (verified via classify(cls.name) loop). Full suite `uv run pytest -q` -> 614 passed in 11.82s; targeted `uv run pytest tests/test_lore20261208_disk_pressure_negation.py -q` -> 4 passed. Test-count guard `uv run scripts/check-test-count.sh` -> PASS (canonical=614 matches live=614). No LSP diagnostics.
  ✓ Negation scope is correctly bounded to the 60-char gap (negator outside the gap does not suppress a legitimate positive match) [band: pass]: Verified via classify() edge cases: 'no alerts; disk pressure corruption' -> disk-pressure-corruption 0.9, 'not sure; disk pressure corrupt' -> 0.9, 'disk pressure corruption without any doubt' -> 0.9 (negator before/after gap does NOT suppress). Negator within gap suppresses: 'disk pressure no corruption' -> unclassified 0.0. Gap boundary: 'disk pressure ' + 'x'*55 + ' no corruption' -> unclassified; 'disk pressure ' + 'x'*60 + ' no corruption' -> 0.267 (keyword fallback, negator beyond 60-char gap).
  ✓ Negation logic is reachable from both classify() and classify_all() entrypoints [band: pass]: _keyword_denied() is called in both keyword paths (lore/classifier.py:243 in classify, :301 in classify_all), and the signature pattern in lore/classes.py uses negative lookahead (?:(?!negator).){0,60} so the signature path is itself negation-aware. CLI 'match' reaches classify().
The disk-pressure negation fix is correct: negated phrases within the 60-char gap are suppressed to unclassified while positive fixtures retain 0.90 and all 13 class names round-trip, pinned by 4 new tests and a green 614-test suite.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task+derived)

Overall: PASS ✓
