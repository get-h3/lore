# Verdict: RELEASE-LORE-012

**Task:** Replace the deprecated license table in pyproject.toml with the PEP 639 SPDX license expression
**Evaluated:** 2026-12-06T13:09:37.697032
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: pyproject.toml carries license = "MIT" plus license-files = ["LICENSE"] and no deprecated license table; uv build emits no license-table deprecation warning and the wheel METADATA carries License-Expression: MIT; all gates green on the merged tree. FAILIF: the deprecated license table remains; or uv build warns; or any gate is red.**
  - pyproject.toml:11-12 has `license = "MIT"` and `license-files = ["LICENSE"]` with no license table (only 2 'license' matches in all *.toml; grep exit 0). Commit a9d4edd 'pyproject: replace deprecated license table with PEP 639 SPDX expression' shows the exact hunk `-license = { text = "MIT" }` → `+license = "MIT"` / `+license-files = ["LICENSE"]`. Fresh `rm -rf dist && uv build` exited 0 with 'Successfully built dist/get_h3_lore-0.3.0.tar.gz' and NO deprecation warning anywhere in the full output (only 'adding license file LICENSE'). Wheel METADATA inspection via `unzip -p dist/get_h3_lore-0.3.0-py3-none-any.whl .../METADATA` shows `License-Expression: MIT`, `License-File: LICENSE`, Metadata-Version 2.4, and `unzip -l` shows `get_h3_lore-0.3.0.dist-info/licenses/LICENSE` (1072 bytes) bundled. Gates green on this tree: fresh `uv run pytest -x --tb=short` → PYTEST_EXIT=0, '608 passed in 8.24s'; fresh `uv run ruff check .` → exit 0 'All checks passed!'; secrets gate from tier1 stage on the same tree exit 0 ('gitleaks: clean', 'builtin cross-check: Scanned 417 files — clean').
- ✓ **The committed merged tree (not just the working tree) carries the fix, and no legacy packaging file shadows it**
  - `git show HEAD:pyproject.toml` returns lines `license = "MIT"` / `license-files = ["LICENSE"]` proving the fix is committed (commit a9d4edd, per git log -- pyproject.toml); `ls setup.py setup.cfg` → both 'No such file or directory', so nothing can override the pyproject license metadata; build artifacts (/build/, /dist/, *egg-info) are gitignored (.gitignore:3,42-43) so the fresh uv build I ran left the tree clean (git status shows only board bookkeeping: .coding-hermes/board/tasks.jsonl modified, .gitreins/history/ untracked).

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: pyproject.toml carries license = "MIT" plus license-files = ["LICENSE"] and no deprecated license table; uv build emits no license-table deprecation warning and the wheel METADATA carries License-Expression: MIT; all gates green on the merged tree. FAILIF: the deprecated license table remains; or uv build warns; or any gate is red.: pyproject.toml:11-12 has `license = "MIT"` and `license-files = ["LICENSE"]` with no license table (only 2 'license' matches in all *.toml; grep exit 0). Commit a9d4edd 'pyproject: replace deprecated license table with PEP 639 SPDX expression' shows the exact hunk `-license = { text = "MIT" }` → `+license = "MIT"` / `+license-files = ["LICENSE"]`. Fresh `rm -rf dist && uv build` exited 0 with 'Successfully built dist/get_h3_lore-0.3.0.tar.gz' and NO deprecation warning anywhere in the full output (only 'adding license file LICENSE'). Wheel METADATA inspection via `unzip -p dist/get_h3_lore-0.3.0-py3-none-any.whl .../METADATA` shows `License-Expression: MIT`, `License-File: LICENSE`, Metadata-Version 2.4, and `unzip -l` shows `get_h3_lore-0.3.0.dist-info/licenses/LICENSE` (1072 bytes) bundled. Gates green on this tree: fresh `uv run pytest -x --tb=short` → PYTEST_EXIT=0, '608 passed in 8.24s'; fresh `uv run ruff check .` → exit 0 'All checks passed!'; secrets gate from tier1 stage on the same tree exit 0 ('gitleaks: clean', 'builtin cross-check: Scanned 417 files — clean').
  ✓ The committed merged tree (not just the working tree) carries the fix, and no legacy packaging file shadows it: `git show HEAD:pyproject.toml` returns lines `license = "MIT"` / `license-files = ["LICENSE"]` proving the fix is committed (commit a9d4edd, per git log -- pyproject.toml); `ls setup.py setup.cfg` → both 'No such file or directory', so nothing can override the pyproject license metadata; build artifacts (/build/, /dist/, *egg-info) are gitignored (.gitignore:3,42-43) so the fresh uv build I ran left the tree clean (git status shows only board bookkeeping: .coding-hermes/board/tasks.jsonl modified, .gitreins/history/ untracked).
pyproject.toml uses the PEP 639 SPDX expression with no deprecated table, a fresh uv build emits no deprecation warning and the wheel METADATA carries License-Expression: MIT with LICENSE bundled, and tests (608 passed), lint, and secrets gates are all green on the committed tree.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: pyproject.toml carries license = "MIT" plus license-files = ["LICENSE"] and no deprecated license table; uv build emits no license-table deprecation warning and the wheel METADATA carries License-Expression: MIT; all gates green on the merged tree. FAILIF: the deprecated license table remains; or uv build warns; or any gate is red.: pyproject.toml:11-12 has `license = "MIT"` and `license-files = ["LICENSE"]` with no license table (only 2 'license' matches in all *.toml; grep exit 0). Commit a9d4edd 'pyproject: replace deprecated license table with PEP 639 SPDX expression' shows the exact hunk `-license = { text = "MIT" }` → `+license = "MIT"` / `+license-files = ["LICENSE"]`. Fresh `rm -rf dist && uv build` exited 0 with 'Successfully built dist/get_h3_lore-0.3.0.tar.gz' and NO deprecation warning anywhere in the full output (only 'adding license file LICENSE'). Wheel METADATA inspection via `unzip -p dist/get_h3_lore-0.3.0-py3-none-any.whl .../METADATA` shows `License-Expression: MIT`, `License-File: LICENSE`, Metadata-Version 2.4, and `unzip -l` shows `get_h3_lore-0.3.0.dist-info/licenses/LICENSE` (1072 bytes) bundled. Gates green on this tree: fresh `uv run pytest -x --tb=short` → PYTEST_EXIT=0, '608 passed in 8.24s'; fresh `uv run ruff check .` → exit 0 'All checks passed!'; secrets gate from tier1 stage on the same tree exit 0 ('gitleaks: clean', 'builtin cross-check: Scanned 417 files — clean').
  ✓ The committed merged tree (not just the working tree) carries the fix, and no legacy packaging file shadows it: `git show HEAD:pyproject.toml` returns lines `license = "MIT"` / `license-files = ["LICENSE"]` proving the fix is committed (commit a9d4edd, per git log -- pyproject.toml); `ls setup.py setup.cfg` → both 'No such file or directory', so nothing can override the pyproject license metadata; build artifacts (/build/, /dist/, *egg-info) are gitignored (.gitignore:3,42-43) so the fresh uv build I ran left the tree clean (git status shows only board bookkeeping: .coding-hermes/board/tasks.jsonl modified, .gitreins/history/ untracked).
pyproject.toml uses the PEP 639 SPDX expression with no deprecated table, a fresh uv build emits no deprecation warning and the wheel METADATA carries License-Expression: MIT with LICENSE bundled, and tests (608 passed), lint, and secrets gates are all green on the committed tree.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task+derived)

Overall: PASS ✓
