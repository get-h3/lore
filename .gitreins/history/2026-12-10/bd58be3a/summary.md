# Verdict: LORE-057-R2

**Task:** Count-guard e2e test must supply venv env to both guard subprocess calls
**Evaluated:** 2026-12-10T23:04:24.605031
**Result:** ✗ FAIL

## Criteria

- — **PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.**
  - tests/test_count_guard.py:401 and :424 both pass env=_hermetic_child_env() to the guard subprocess.run calls (starting at :398 and :420). The helper (line 46) prepends Path(sys.executable).parent (the venv bin) to PATH so the guard's bare `python3` resolves to the venv python. Ran `.venv/bin/python -m pytest -q tests/test_count_guard.py` with PATH stripped to a temp dir containing only system tools (sh/git/tr/grep/tail/printf/dirname/head/sed/cat/mkdir/chmod/rm/cp/mv/ls/echo/touch, NO python3) -> '13 passed in 2.92s', EXIT_CODE=0. Also ran the specific e2e test test_shell_guard_flags_and_clears_stale_class_count under the same stripped PATH -> '1 passed', EXIT_CODE=0. Drift semantics assertions intact: :407 assert stale.returncode == 1, :427 assert restored.returncode == 0. (Note: criterion prose names the helper '_venv_env' but the actual symbol is '_hermetic_child_env'; substance delivered.)

## Could NOT verify — needs human review

- **PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.** — tests/test_count_guard.py:401 and :424 both pass env=_hermetic_child_env() to the guard subprocess.run calls (starting at :398 and :420). The helper (line 46) prepends Path(sys.executable).parent (the venv bin) to PATH so the guard's bare `python3` resolves to the venv python. Ran `.venv/bin/python -m pytest -q tests/test_count_guard.py` with PATH stripped to a temp dir containing only system tools (sh/git/tr/grep/tail/printf/dirname/head/sed/cat/mkdir/chmod/rm/cp/mv/ls/echo/touch, NO python3) -> '13 passed in 2.92s', EXIT_CODE=0. Also ran the specific e2e test test_shell_guard_flags_and_clears_stale_class_count under the same stripped PATH -> '1 passed', EXIT_CODE=0. Drift semantics assertions intact: :407 assert stale.returncode == 1, :427 assert restored.returncode == 0. (Note: criterion prose names the helper '_venv_env' but the actual symbol is '_hermetic_child_env'; substance delivered.)
  - What would settle it: not named

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✗ **tier2**
  - COMPLETE
  — PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'. [band: pass]: tests/test_count_guard.py:401 and :424 both pass env=_hermetic_child_env() to the guard subprocess.run calls (starting at :398 and :420). The helper (line 46) prepends Path(sys.executable).parent (the venv bin) to PATH so the guard's bare `python3` resolves to the venv python. Ran `.venv/bin/python -m pytest -q tests/test_count_guard.py` with PATH stripped to a temp dir containing only system tools (sh/git/tr/grep/tail/printf/dirname/head/sed/cat/mkdir/chmod/rm/cp/mv/ls/echo/touch, NO python3) -> '13 passed in 2.92s', EXIT_CODE=0. Also ran the specific e2e test test_shell_guard_flags_and_clears_stale_class_count under the same stripped PATH -> '1 passed', EXIT_CODE=0. Drift semantics assertions intact: :407 assert stale.returncode == 1, :427 assert restored.returncode == 0. (Note: criterion prose names the helper '_venv_env' but the actual symbol is '_hermetic_child_env'; substance delivered.)
  ✗ Coverage FAILED — not verifiable — needs human review: PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.
The count-guard e2e test now passes env=_hermetic_child_env() to both guard subprocess calls, and the module exits 0 under a PATH stripped of any pytest-bearing interpreter with drift semantics (rc=1 stale, rc=0 restored) intact.
- ✓ **fix_verification**
  - fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged code still present at tests/test_count_guard.py:49 — region unchanged
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: FAIL
  COMPLETE
  — PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'. [band: pass]: tests/test_count_guard.py:401 and :424 both pass env=_hermetic_child_env() to the guard subprocess.run calls (starting at :398 and :420). The helper (line 46) prepends Path(sys.executable).parent (the venv bin) to PATH so the guard's bare `python3` resolves to the venv python. Ran `.venv/bin/python -m pytest -q tests/test_count_guard.py` with PATH stripped to a temp dir containing only system tools (sh/git/tr/grep/tail/printf/dirname/head/sed/cat/mkdir/chmod/rm/cp/mv/ls/echo/touch, NO python3) -> '13 passed in 2.92s', EXIT_CODE=0. Also ran the specific e2e test test_shell_guard_flags_and_clears_stale_class_count under the same stripped PATH -> '1 passed', EXIT_CODE=0. Drift semantics assertions intact: :407 assert stale.returncode == 1, :427 assert restored.returncode == 0. (Note: criterion prose names the helper '_venv_env' but the actual symbol is '_hermetic_child_env'; substance delivered.)
  ✗ Coverage FAILED — not verifiable — needs human review: PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.
The count-guard e2e test now passes env=_hermetic_child_env() to both guard subprocess calls, and the module exits 0 under a PATH stripped of any pytest-bearing interpreter with drift semantics (rc=1 stale, rc=0 restored) intact.

Stage fix_verification: PASS
  fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged code still present at tests/test_count_guard.py:49 — region unchanged
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

Review scope: repo-read (whole worktree; criteria source: task)

Overall: FAIL ✗
