# Verdict: RELEASE-LORE-015-v032-cut

**Task:** lore v0.3.2 patch cut: release documentation and version-surface consistency
**Evaluated:** 2026-12-11T06:38:30.352024
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: The v0.3.2 release is documented consistently: CHANGELOG.md carries a promoted section headed 0.3.2 dated 2026-12-11 with Fixed, Added, Changed and Known issues subsections, docs/RELEASE.md lists v0.3.2 in its tag inventory with its tagger date and peeled commit, and README Status names v0.3.2 as the latest release tag while calling the 0.3.3 development stamp unreleased. PROOF: run python scripts/check_release_docs.py and read the CHANGELOG.md headings with grep. FAILIF: the release-docs check exits non-zero, or the 0.3.2 changelog section, the v0.3.2 inventory entry, or the README latest-tag line is missing or stale.; The version surfaces separate the released tag from the development stamp: the tree at tag v0.3.2 carries 0.3.2 in pyproject.toml and lore/__init__.py, while the current tree carries 0.3.3 in pyproject.toml, lore/__init__.py and the get-h3-lore entry of uv.lock, and the lock file reports no drift. PROOF: compare git show v0.3.2:pyproject.toml and git show v0.3.2:lore/__init__.py against the working files, grep the get-h3-lore entry in uv.lock, and run uv lock --check. FAILIF: any version surface disagrees, the tag v0.3.2 is absent, or uv lock --check reports drift.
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
  ✗ Coverage FAILED — ungraded: The v0.3.2 release is documented consistently: CHANGELOG.md carries a promoted section headed 0.3.2 dated 2026-12-11 with Fixed, Added, Changed and Known issues subsections, docs/RELEASE.md lists v0.3.2 in its tag inventory with its tagger date and peeled commit, and README Status names v0.3.2 as the latest release tag while calling the 0.3.3 development stamp unreleased. PROOF: run python scripts/check_release_docs.py and read the CHANGELOG.md headings with grep. FAILIF: the release-docs check exits non-zero, or the 0.3.2 changelog section, the v0.3.2 inventory entry, or the README latest-tag line is missing or stale.; The version surfaces separate the released tag from the development stamp: the tree at tag v0.3.2 carries 0.3.2 in pyproject.toml and lore/__init__.py, while the current tree carries 0.3.3 in pyproject.toml, lore/__init__.py and the get-h3-lore entry of uv.lock, and the lock file reports no drift. PROOF: compare git show v0.3.2:pyproject.toml and git show v0.3.2:lore/__init__.py against the working files, grep the get-h3-lore entry in uv.lock, and run uv lock --check. FAILIF: any version surface disagrees, the tag v0.3.2 is absent, or uv lock --check reports drift.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
