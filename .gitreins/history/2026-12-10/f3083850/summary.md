# Verdict: DOC-16

**Task:** usage skill incorrectly says every match prints unclassified
**Evaluated:** 2026-12-10T05:36:36.286181
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: skills/lore-usage/SKILL.md right-way patterns say confident plain matches omit the unclassified row, true misses display it, and --explain retains it; python3 -m lore match 'drain 503' from repo root prints no unclassified row while a miss does; tests/test_lore046_match_output.py still passes; uv run pytest -q exits 0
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
  ✗ Coverage FAILED — ungraded: skills/lore-usage/SKILL.md right-way patterns say confident plain matches omit the unclassified row, true misses display it, and --explain retains it; python3 -m lore match 'drain 503' from repo root prints no unclassified row while a miss does; tests/test_lore046_match_output.py still passes; uv run pytest -q exits 0
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
