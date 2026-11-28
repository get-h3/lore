# Verdict: DOC-5-R2-R2

**Task:** P4: refresh INSTALL parent help paste
**Evaluated:** 2026-11-28T18:30:28.661629
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: uv run python -m lore --help diffed against the pasted block in docs/INSTALL.md shows zero differences; the gate entry includes exports node_exporter metrics and exit 0 = allowed, 1 = denied or export failed; bash scripts/check-test-count.sh exits 0; pytest -x -q exits 0. FAILIF: the live help and pasted block differ, either required gate phrase is absent, or a verification command exits nonzero.**
  - All four legs verified with real command output. (1) Pasted block is docs/INSTALL.md:118-146 (fences at 117/147); `sed -n '118,146p' docs/INSTALL.md > /tmp/pasted.txt; uv run python -m lore --help > /tmp/live.txt; diff -u /tmp/pasted.txt /tmp/live.txt` printed no hunks and `DIFF_EXIT=0`; `wc -l` shows 29 vs 29 lines. (2) Both required phrases are present in the block, wrapped across lines 133-135 exactly as the live help wraps them: flattened-block check printed `True` for 'exports node_exporter metrics' and `True` for 'exit 0 = allowed, 1 = denied or export failed' (docs/INSTALL.md:133-135). (3) `bash scripts/check-test-count.sh` => exit 0, output `PASS: test-count guard: canonical=588 matches live=588; class-count=13; no stale count literals in living docs`. (4) `uv run pytest -x -q` => `PYTEST_EXIT=0`, tail `588 passed in 7.11s`. No FAILIF condition met.
- ✓ **The pasted gate text is the verbatim argparse help string from the source, not hand-written prose (seam: source string -> live help -> doc paste).**
  - lore/__main__.py:918-923 defines the gate subparser help as "closure absorb-gate (LORE-008): machine-check a lesson decision (absorb or no-new-lesson ack); exports node_exporter metrics; exit 0 = allowed, 1 = denied or export failed". docs/INSTALL.md:132-135 reproduces that string with identical line wrapping, and the zero-diff against live `--help` output confirms the seam end to end.
- ✓ **The documented exit-code claim (0 = allowed, 1 = denied or export failed) is true of the gate implementation, not merely of its help text.**
  - lore/__main__.py:422-425: `except OSError as exc: print(f"error: cannot export gate metrics: {exc}", file=sys.stderr); return 1` followed by `return 0 if verdict.allowed else 1`. Export failure returns 1, denial returns 1, allowance returns 0 — matching the pasted claim exactly.
- ✓ **The edit is scoped to the stale gate entry and does not disturb the other verified pastes (test count, ruff output) in the same document.**
  - `git show --stat 821e5b1` => `docs/INSTALL.md | 5 +++--`, `1 file changed, 3 insertions(+), 2 deletions(-)`; the diff replaces only the two stale lines ('exit 0 = / allowed, 1 = denied') with the three current lines. No other block or count literal touched, corroborated by check-test-count.sh exit 0 (canonical=588 matches live=588) and 588 passed.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: uv run python -m lore --help diffed against the pasted block in docs/INSTALL.md shows zero differences; the gate entry includes exports node_exporter metrics and exit 0 = allowed, 1 = denied or export failed; bash scripts/check-test-count.sh exits 0; pytest -x -q exits 0. FAILIF: the live help and pasted block differ, either required gate phrase is absent, or a verification command exits nonzero.: All four legs verified with real command output. (1) Pasted block is docs/INSTALL.md:118-146 (fences at 117/147); `sed -n '118,146p' docs/INSTALL.md > /tmp/pasted.txt; uv run python -m lore --help > /tmp/live.txt; diff -u /tmp/pasted.txt /tmp/live.txt` printed no hunks and `DIFF_EXIT=0`; `wc -l` shows 29 vs 29 lines. (2) Both required phrases are present in the block, wrapped across lines 133-135 exactly as the live help wraps them: flattened-block check printed `True` for 'exports node_exporter metrics' and `True` for 'exit 0 = allowed, 1 = denied or export failed' (docs/INSTALL.md:133-135). (3) `bash scripts/check-test-count.sh` => exit 0, output `PASS: test-count guard: canonical=588 matches live=588; class-count=13; no stale count literals in living docs`. (4) `uv run pytest -x -q` => `PYTEST_EXIT=0`, tail `588 passed in 7.11s`. No FAILIF condition met.
  ✓ The pasted gate text is the verbatim argparse help string from the source, not hand-written prose (seam: source string -> live help -> doc paste).: lore/__main__.py:918-923 defines the gate subparser help as "closure absorb-gate (LORE-008): machine-check a lesson decision (absorb or no-new-lesson ack); exports node_exporter metrics; exit 0 = allowed, 1 = denied or export failed". docs/INSTALL.md:132-135 reproduces that string with identical line wrapping, and the zero-diff against live `--help` output confirms the seam end to end.
  ✓ The documented exit-code claim (0 = allowed, 1 = denied or export failed) is true of the gate implementation, not merely of its help text.: lore/__main__.py:422-425: `except OSError as exc: print(f"error: cannot export gate metrics: {exc}", file=sys.stderr); return 1` followed by `return 0 if verdict.allowed else 1`. Export failure returns 1, denial returns 1, allowance returns 0 — matching the pasted claim exactly.
  ✓ The edit is scoped to the stale gate entry and does not disturb the other verified pastes (test count, ruff output) in the same document.: `git show --stat 821e5b1` => `docs/INSTALL.md | 5 +++--`, `1 file changed, 3 insertions(+), 2 deletions(-)`; the diff replaces only the two stale lines ('exit 0 = / allowed, 1 = denied') with the three current lines. No other block or count literal touched, corroborated by check-test-count.sh exit 0 (canonical=588 matches live=588) and 588 passed.
The INSTALL.md parent help paste now matches live `uv run python -m lore --help` byte-for-byte (diff exit 0), both required gate phrases are present and match the argparse source at lore/__main__.py:920-922, and both verification commands pass (check-test-count.sh exit 0; pytest -x -q exit 0, 588 passed).
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: uv run python -m lore --help diffed against the pasted block in docs/INSTALL.md shows zero differences; the gate entry includes exports node_exporter metrics and exit 0 = allowed, 1 = denied or export failed; bash scripts/check-test-count.sh exits 0; pytest -x -q exits 0. FAILIF: the live help and pasted block differ, either required gate phrase is absent, or a verification command exits nonzero.: All four legs verified with real command output. (1) Pasted block is docs/INSTALL.md:118-146 (fences at 117/147); `sed -n '118,146p' docs/INSTALL.md > /tmp/pasted.txt; uv run python -m lore --help > /tmp/live.txt; diff -u /tmp/pasted.txt /tmp/live.txt` printed no hunks and `DIFF_EXIT=0`; `wc -l` shows 29 vs 29 lines. (2) Both required phrases are present in the block, wrapped across lines 133-135 exactly as the live help wraps them: flattened-block check printed `True` for 'exports node_exporter metrics' and `True` for 'exit 0 = allowed, 1 = denied or export failed' (docs/INSTALL.md:133-135). (3) `bash scripts/check-test-count.sh` => exit 0, output `PASS: test-count guard: canonical=588 matches live=588; class-count=13; no stale count literals in living docs`. (4) `uv run pytest -x -q` => `PYTEST_EXIT=0`, tail `588 passed in 7.11s`. No FAILIF condition met.
  ✓ The pasted gate text is the verbatim argparse help string from the source, not hand-written prose (seam: source string -> live help -> doc paste).: lore/__main__.py:918-923 defines the gate subparser help as "closure absorb-gate (LORE-008): machine-check a lesson decision (absorb or no-new-lesson ack); exports node_exporter metrics; exit 0 = allowed, 1 = denied or export failed". docs/INSTALL.md:132-135 reproduces that string with identical line wrapping, and the zero-diff against live `--help` output confirms the seam end to end.
  ✓ The documented exit-code claim (0 = allowed, 1 = denied or export failed) is true of the gate implementation, not merely of its help text.: lore/__main__.py:422-425: `except OSError as exc: print(f"error: cannot export gate metrics: {exc}", file=sys.stderr); return 1` followed by `return 0 if verdict.allowed else 1`. Export failure returns 1, denial returns 1, allowance returns 0 — matching the pasted claim exactly.
  ✓ The edit is scoped to the stale gate entry and does not disturb the other verified pastes (test count, ruff output) in the same document.: `git show --stat 821e5b1` => `docs/INSTALL.md | 5 +++--`, `1 file changed, 3 insertions(+), 2 deletions(-)`; the diff replaces only the two stale lines ('exit 0 = / allowed, 1 = denied') with the three current lines. No other block or count literal touched, corroborated by check-test-count.sh exit 0 (canonical=588 matches live=588) and 588 passed.
The INSTALL.md parent help paste now matches live `uv run python -m lore --help` byte-for-byte (diff exit 0), both required gate phrases are present and match the argparse source at lore/__main__.py:920-922, and both verification commands pass (check-test-count.sh exit 0; pytest -x -q exit 0, 588 passed).

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Overall: PASS ✓
