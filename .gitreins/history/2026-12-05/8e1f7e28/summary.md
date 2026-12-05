# Verdict: LORE-020-R2-R2

**Task:** Drop markdown table header structurally via the alignment row (fix phantom evidence row)
**Evaluated:** 2026-12-05T18:04:18.990890
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: a logsey md export with a non-vocabulary header (class | count + alignment row + data rows) fed to lore absorb yields an evidence total equal to its DATA row count (header NOT counted) and no evidence detail equals the header text 'class | count'; the default-column path is unchanged (the 201-row fixture yields 201 blocks, the drain-window fixture groups into gateway-drain-window); a regression test covers the non-vocabulary header and the count-guard is synced if the test count changed. FAILIF: the header text appears as an evidence detail; or the evidence total exceeds the data-row count; or the default-column path regressed; or no regression test was added.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: a logsey md export with a non-vocabulary header (class | count + alignment row + data rows) fed to lore absorb yields an evidence total equal to its DATA row count (header NOT counted) and no evidence detail equals the header text 'class | count'; the default-column path is unchanged (the 201-row fixture yields 201 blocks, the drain-window fixture groups into gateway-drain-window); a regression test covers the non-vocabulary header and the count-guard is synced if the test count changed. FAILIF: the header text appears as an evidence detail; or the evidence total exceeds the data-row count; or the default-column path regressed; or no regression test was added.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
