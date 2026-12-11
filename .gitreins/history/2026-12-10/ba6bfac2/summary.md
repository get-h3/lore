# Verdict: LORE-057-R2

**Task:** Count-guard e2e test must supply venv env to both guard subprocess calls
**Evaluated:** 2026-12-10T22:58:35.536989
**Result:** ✗ FAIL

## Criteria

- — **PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.**
  - git show 720cbba confirms env=_hermetic_child_env() was added to both guard subprocess calls: stale subprocess.run at tests/test_count_guard.py:398 now has env=_hermetic_child_env() at line 401, and restored subprocess.run at line 420 has env=_hermetic_child_env() at line 424. The helper (named _venv_env in the task/docs, renamed _hermetic_child_env in code) at tests/test_count_guard.py:46 puts Path(sys.executable).parent (the venv bin) first in PATH, so the guard's bare python3 resolves to the venv python. Drift semantics remain intact: stale prose asserts stale.returncode == 1 (lines 407-413) and restored count asserts restored.returncode == 0 (lines 427-431). Proof command run: `env PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" .venv/bin/python -m pytest -q tests/test_count_guard.py` → "13 passed in 2.57s", exit_code 0. Focused e2e test `test_shell_guard_flags_and_clears_stale_class_count` also passes (1 passed, exit 0). No LSP diagnostics.

## Could NOT verify — needs human review

- **PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.** — git show 720cbba confirms env=_hermetic_child_env() was added to both guard subprocess calls: stale subprocess.run at tests/test_count_guard.py:398 now has env=_hermetic_child_env() at line 401, and restored subprocess.run at line 420 has env=_hermetic_child_env() at line 424. The helper (named _venv_env in the task/docs, renamed _hermetic_child_env in code) at tests/test_count_guard.py:46 puts Path(sys.executable).parent (the venv bin) first in PATH, so the guard's bare python3 resolves to the venv python. Drift semantics remain intact: stale prose asserts stale.returncode == 1 (lines 407-413) and restored count asserts restored.returncode == 0 (lines 427-431). Proof command run: `env PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" .venv/bin/python -m pytest -q tests/test_count_guard.py` → "13 passed in 2.57s", exit_code 0. Focused e2e test `test_shell_guard_flags_and_clears_stale_class_count` also passes (1 passed, exit 0). No LSP diagnostics.
  - What would settle it: not named

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✗ **tier2**
  - COMPLETE
  — PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'. [band: pass]: git show 720cbba confirms env=_hermetic_child_env() was added to both guard subprocess calls: stale subprocess.run at tests/test_count_guard.py:398 now has env=_hermetic_child_env() at line 401, and restored subprocess.run at line 420 has env=_hermetic_child_env() at line 424. The helper (named _venv_env in the task/docs, renamed _hermetic_child_env in code) at tests/test_count_guard.py:46 puts Path(sys.executable).parent (the venv bin) first in PATH, so the guard's bare python3 resolves to the venv python. Drift semantics remain intact: stale prose asserts stale.returncode == 1 (lines 407-413) and restored count asserts restored.returncode == 0 (lines 427-431). Proof command run: `env PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" .venv/bin/python -m pytest -q tests/test_count_guard.py` → "13 passed in 2.57s", exit_code 0. Focused e2e test `test_shell_guard_flags_and_clears_stale_class_count` also passes (1 passed, exit 0). No LSP diagnostics.
  ✗ Coverage FAILED — not verifiable — needs human review: PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.
The fix correctly passes the hermetic venv env to both guard subprocess calls (lines 398 and 420), preserving the drift semantics assertions, and the module passes under a stripped PATH (13 passed, exit 0).
- ✓ **fix_verification**
  - fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged code still present at tests/test_count_guard.py:367 — region unchanged
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: FAIL
  COMPLETE
  — PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'. [band: pass]: git show 720cbba confirms env=_hermetic_child_env() was added to both guard subprocess calls: stale subprocess.run at tests/test_count_guard.py:398 now has env=_hermetic_child_env() at line 401, and restored subprocess.run at line 420 has env=_hermetic_child_env() at line 424. The helper (named _venv_env in the task/docs, renamed _hermetic_child_env in code) at tests/test_count_guard.py:46 puts Path(sys.executable).parent (the venv bin) first in PATH, so the guard's bare python3 resolves to the venv python. Drift semantics remain intact: stale prose asserts stale.returncode == 1 (lines 407-413) and restored count asserts restored.returncode == 0 (lines 427-431). Proof command run: `env PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" .venv/bin/python -m pytest -q tests/test_count_guard.py` → "13 passed in 2.57s", exit_code 0. Focused e2e test `test_shell_guard_flags_and_clears_stale_class_count` also passes (1 passed, exit 0). No LSP diagnostics.
  ✗ Coverage FAILED — not verifiable — needs human review: PROOF: On the graded tree, with PATH stripped of any pytest-bearing interpreter, .venv/bin/python -m pytest -q tests/test_count_guard.py exits 0 because the guard subprocesses at tests/test_count_guard.py:398 and :420 receive env via _venv_env, and the drift semantics assertions (stale prose rc=1, restored count rc=0) remain. FAILIF: the module fails under stripped PATH with the guard rc=2 'could not determine live test count'.
The fix correctly passes the hermetic venv env to both guard subprocess calls (lines 398 and 420), preserving the drift semantics assertions, and the module passes under a stripped PATH (13 passed, exit 0).

Stage fix_verification: PASS
  fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged code still present at tests/test_count_guard.py:367 — region unchanged
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

Review scope: repo-read (whole worktree; criteria source: task)

Overall: FAIL ✗
