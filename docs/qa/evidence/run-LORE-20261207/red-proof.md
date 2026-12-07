# LORE-20261207 — red-proof: `test_audit_cli_under_budget` false-fails under host load

Board row: LORE-20261207 (P4 bug, complexity 1).
Test: `tests/test_perf2_audit_single_pass.py::TestAuditSinglePass::test_audit_cli_under_budget`
(flat wall budget `AUDIT_BUDGET_S = 0.100 s` vs a warm `lore audit` over
the 3,165-row synthetic ledger).

Claim under test: the 100 ms wall budget is machine-relative, so on a
loaded host the HEALTHY single-pass audit exceeds it and the tier-1 gate
false-fails — the same sha passes hosted CI. This directory binds three
load-window observations (raw captures beside this file) to that claim.

Host: 16 cpus (`nproc`), shared fleet box. All measurements in the
isolated worktree at base bdd70e3 (pre-fix test code), Python 3.14.5.

## Window 1 — ambient load, healthy margin (raw-redproof-ambient.txt)

- When (UTC): 2026-12-07T08:43:22Z → 08:43:5x
- Loadavg before/after: `28.70 32.75 32.93` / `28.70 32.75 32.93`
- 15 measured runs of the exact test snippet (same ledger, warmup first):
  max **32.6 ms**, median **12.7 ms** — all under the 100 ms budget.
- Conclusion: at load ~30/16 the single pass is fine; ambient load alone
  at this level does not reproduce the flake.

## Window 2 — injected load, RED (raw-redproof-injected.txt)

Injection: 40 CPU spinner processes (`sh -c 'while :; do :; done'`) on
top of ambient load, 90 s warm-up so the 1-minute loadavg climbs.

- When (UTC): 2026-12-07T08:43:59Z start; pytest at loadavg
  **`72.73 46.80 37.96`** (79 running / 4433 total threads)
- Test outcome: **FAILED**
  `AssertionError: lore audit took 198.6 ms (budget 100 ms) on a 3165-row
  ledger — single-pass read regressed?` (1 failed in 9.12 s)
- Same window, 15-run elapsed probe of the identical snippet:
  min 160.1, median **240.6**, max **360.8 ms** — **all 15 runs OVER the
  100 ms budget**; loadavg at probe end `73.94 49.19 38.99`.
- Conclusion: the flake mechanism is reproduced and it is NOT a
  regression — the algorithm is unchanged from window 1; only the host
  load moved the wall clock past the flat budget. Matches the field
  observation on the board row (481.5 ms at loadavg 52 on the identical
  tree whose hosted CI passed).

## Window 3 — post-fix verification, same injection profile (raw-postfix-verification.txt)

Fix under test: load-scaled ceiling (see the test docstring) — idle
budget 100 ms inflated by `1 + (loadavg/cpu_count − 1) × 3`, capped 12x
(1.2 s).

- When (UTC): 2026-12-07T08:47:38Z start; ambient loadavg before
  injection `50.66 49.80 40.41` (≈ the field's load-52 window); pytest
  at loadavg **`72.28 57.11 43.87`**
- Test outcome: **PASSED** (1 passed in 3.31 s)
- Same window, 15-run elapsed probe: median **283.6 ms**, max
  **688.2 ms** — raw elapsed values (probe lines still label them
  against the old flat 100 ms budget on purpose: they show how far past
  it a healthy run lands under load) all inside the new ceiling at this
  load (factor capped at 12 → 1,200 ms).
- Conclusion: the identical contention that red-failed window 2 passes
  with the load-scaled ceiling, and the ceiling is byte-for-byte the old
  budget at idle, so the PERF-2 regression teeth (multi-pass ~144 ms vs
  single-pass ~40 ms) are unchanged where they matter.

## Teeth note (why this fix keeps the test honest)

At idle (loadavg/cpu_count <= 1) the new ceiling equals `AUDIT_BUDGET_S`
exactly — the old 14-pass behaviour measured ~144 ms mean on this same
ledger and still fails hard. Under load the ceiling tolerates the
measured wall inflation of a HEALTHY single pass, which is precisely the
false-fail mode of the board row; the output-contract assertions in the
same test class are untouched.
