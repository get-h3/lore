# run-README-4-R2 — docs/INSTALL.md test-FILE count drift

Audit: README health sweep, tick `lore-readme-2026-12-01-21-45-10`, lore project.
Audited tip: `b3011f74ab39de07b83fbc9e9b34c9e5917644ad` (origin/main).
README.md content sha256: `716fcf7e6c15865798b05abbda4b3baf6276a043253aff209cbe671073773d8f`
docs/INSTALL.md sha256: `a49c34474cc09bbfd40761aebf146eca25aec7117087c548ac9c3a8ab92e978e`

## Finding

`docs/INSTALL.md:92` (section `## Verify the install`) tells a stranger:

> The count to expect is **593 tests** (51 test files: taxonomy, classifier,
> compiler, evidence, validate, and the CLI/QA-coverage suites added since).

The 593 test count is correct (`uv run pytest -q` -> `593 passed`). The
**file** count is stale: at the audited tip the tree holds **52** `tests/test_*.py`
files.

- The sentence was written at commit `035ee31` (2026-11-25), when the tree held
  exactly 51 `tests/test_*.py` and the sentence said 588 tests.
- Since then the test count was updated to 593, but the file-count clause was
  not: `git diff --name-status 035ee31..b3011f7 -- 'tests/*.py'` shows one file
  ADDED (`tests/test_lore020r2_logsey_md_export.py`) plus two modified.
- The repo's own count guard passes (`uv run bash scripts/check-test-count.sh`
  -> PASS) because `scripts/count_sweep.py` matches test-count literals
  (`N passed`/`N tests`) and class-count literals, not the `N test files`
  phrasing.

This is a recurrence of README-4 (same class: INSTALL test-file count vs the
tree; README-4 closed 2026-10-22 when doc and tree both read 42 files).

## Evidence

`test-file-count.txt` — frozen transcript of every command run at the audited
tip (rc captured per command): the 52-file census, the file list, the
`035ee31..tip` diff, the sentence at both commits, `pytest -q` (593 passed),
and the count-guard PASS.
