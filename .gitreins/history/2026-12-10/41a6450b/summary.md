# Verdict: DOC-16

**Task:** usage skill incorrectly says every match prints unclassified
**Evaluated:** 2026-12-10T22:59:40.918984
**Result:** ✓ PASS

## Criteria

- ✓ **skills/lore-usage/SKILL.md right-way patterns say confident plain matches omit the unclassified row, true misses display it, and --explain retains it; python3 -m lore match 'drain 503' from repo root prints no unclassified row while a miss does; tests/test_lore046_match_output.py still passes; uv run pytest -q exits 0**
  - skills/lore-usage/SKILL.md 'right-way patterns' section (commit 8e22b21) states: 'a confident plain match omits it entirely; a genuine plain miss displays `unclassified confidence=0.00 evidence: none` (rc=0); and `--explain` retains the row even for a confident match, before the `near-misses:` section.' Live verification: `python3 -m lore match 'drain 503'` → only 'gateway-drain-window confidence=0.90 ...' (no unclassified row); `python3 -m lore match 'xyzzy nothing here'` → 'unclassified confidence=0.00 evidence: none'; `python3 -m lore match 'drain 503' --explain` → retains unclassified row. `uv run pytest tests/test_lore046_match_output.py -q` → '11 passed in 0.24s'. `uv run pytest -q` → '610 passed in 8.17s' (exit 0).
- ✓ **No stale incorrect claim remains anywhere in the repo**
  - search_pattern for 'always prints an unclassified|ALWAYS prints an unclassified|every match prints' returned 0 matches; the only description of the unclassified-row behavior is the corrected wording in skills/lore-usage/SKILL.md.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ skills/lore-usage/SKILL.md right-way patterns say confident plain matches omit the unclassified row, true misses display it, and --explain retains it; python3 -m lore match 'drain 503' from repo root prints no unclassified row while a miss does; tests/test_lore046_match_output.py still passes; uv run pytest -q exits 0 [band: pass]: skills/lore-usage/SKILL.md 'right-way patterns' section (commit 8e22b21) states: 'a confident plain match omits it entirely; a genuine plain miss displays `unclassified confidence=0.00 evidence: none` (rc=0); and `--explain` retains the row even for a confident match, before the `near-misses:` section.' Live verification: `python3 -m lore match 'drain 503'` → only 'gateway-drain-window confidence=0.90 ...' (no unclassified row); `python3 -m lore match 'xyzzy nothing here'` → 'unclassified confidence=0.00 evidence: none'; `python3 -m lore match 'drain 503' --explain` → retains unclassified row. `uv run pytest tests/test_lore046_match_output.py -q` → '11 passed in 0.24s'. `uv run pytest -q` → '610 passed in 8.17s' (exit 0).
  ✓ No stale incorrect claim remains anywhere in the repo [band: pass]: search_pattern for 'always prints an unclassified|ALWAYS prints an unclassified|every match prints' returned 0 matches; the only description of the unclassified-row behavior is the corrected wording in skills/lore-usage/SKILL.md.
The usage skill's unclassified-row claim is corrected to match all three observed behaviors, verified live against the CLI and by the passing test suite (610 passed).
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ skills/lore-usage/SKILL.md right-way patterns say confident plain matches omit the unclassified row, true misses display it, and --explain retains it; python3 -m lore match 'drain 503' from repo root prints no unclassified row while a miss does; tests/test_lore046_match_output.py still passes; uv run pytest -q exits 0 [band: pass]: skills/lore-usage/SKILL.md 'right-way patterns' section (commit 8e22b21) states: 'a confident plain match omits it entirely; a genuine plain miss displays `unclassified confidence=0.00 evidence: none` (rc=0); and `--explain` retains the row even for a confident match, before the `near-misses:` section.' Live verification: `python3 -m lore match 'drain 503'` → only 'gateway-drain-window confidence=0.90 ...' (no unclassified row); `python3 -m lore match 'xyzzy nothing here'` → 'unclassified confidence=0.00 evidence: none'; `python3 -m lore match 'drain 503' --explain` → retains unclassified row. `uv run pytest tests/test_lore046_match_output.py -q` → '11 passed in 0.24s'. `uv run pytest -q` → '610 passed in 8.17s' (exit 0).
  ✓ No stale incorrect claim remains anywhere in the repo [band: pass]: search_pattern for 'always prints an unclassified|ALWAYS prints an unclassified|every match prints' returned 0 matches; the only description of the unclassified-row behavior is the corrected wording in skills/lore-usage/SKILL.md.
The usage skill's unclassified-row claim is corrected to match all three observed behaviors, verified live against the CLI and by the passing test suite (610 passed).

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task+derived)

Overall: PASS ✓
