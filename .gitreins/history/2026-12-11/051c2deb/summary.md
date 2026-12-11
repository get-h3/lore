# Verdict: RELEASE-LORE-016

**Task:** Host uv-tool re-pin of get-h3-lore to v0.3.2
**Evaluated:** 2026-12-11T07:18:59.934298
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: uv-receipt.toml for get-h3-lore names v0.3.2 and the installed dist-info METADATA reads Version: 0.3.2; a live lore command run from /tmp with the installed tool exits 0 and its output is recorded. FAILIF: the receipt or dist-info still names v0.3.1, or the live command errors, or any tag/release/version-stamp in the repository changed.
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
  ✗ Coverage FAILED — ungraded: PROOF: uv-receipt.toml for get-h3-lore names v0.3.2 and the installed dist-info METADATA reads Version: 0.3.2; a live lore command run from /tmp with the installed tool exits 0 and its output is recorded. FAILIF: the receipt or dist-info still names v0.3.1, or the live command errors, or any tag/release/version-stamp in the repository changed.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
