# Verdict: README-4-R2

**Task:** docs/INSTALL.md stale test-file count (51 vs 52)
**Evaluated:** 2026-12-02T19:42:58.319463
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: docs/INSTALL.md states 52 test files and the string "51 test files" is absent; git ls-tree -r --name-only HEAD tests/ | grep -c "^tests/test_.*\.py$" prints 52; a fresh full pytest run prints "593 passed"; bash scripts/check-test-count.sh exits 0 printing canonical=593 live=593. FAILIF: "51 test files" still present, the stated file count disagrees with the tree, the suite count differs from 593, or the guard script fails.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=neuralwatt/kimi-k3.1-pro url=http://100.99.183.108:20128/v1/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 503 Server Error: Service Unavailable for url: http://100.99.183.108:20128/v1/chat/completions
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: docs/INSTALL.md states 52 test files and the string "51 test files" is absent; git ls-tree -r --name-only HEAD tests/ | grep -c "^tests/test_.*\.py$" prints 52; a fresh full pytest run prints "593 passed"; bash scripts/check-test-count.sh exits 0 printing canonical=593 live=593. FAILIF: "51 test files" still present, the stated file count disagrees with the tree, the suite count differs from 593, or the guard script fails.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=neuralwatt/kimi-k3.1-pro url=http://100.99.183.108:20128/v1/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 503 Server Error: Service Unavailable for url: http://100.99.183.108:20128/v1/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
