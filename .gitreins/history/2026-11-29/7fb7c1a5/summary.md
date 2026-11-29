# Verdict: README-12

**Task:** README Quickstart compile sample fidelity
**Evaluated:** 2026-11-29T10:34:16.849597
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.**
  - Commit 3ac2c65 changed README.md:114-116 from a bare 4-space-indented logsey line to a ```sh fenced block. README.md:101-120 (the ````text sample, intro'd by 'Abridged real output') now shows Check 1 exactly as lore/runbook.py:126-130 renders it: '### Check 1 (read-only)', blank, '```sh', c.command, '```', then '- Healthy/- Incident/- Decision'. Ran `uv run python -m lore compile --class gateway-drain-window --format md` (exit=0): its Check 1 section is byte-identical to the README sample's shown lines, and the only omitted lines are trailing (Checks 2-7, Recovery ladder, Guardrails, plus the local-history 'Last lint-validated' line that appears after the shown prefix) — licensed by the 'Abridged' qualifier, so no unconditional pasted-verbatim claim remains. Repo-wide `grep -nP '^(    \S)' README.md` finds only lines 312/318, which are JSON keys inside the fenced ```json consult example, not check commands. Fresh test run `uv run pytest -q` exit_code=0 → '588 passed in 5.24s'.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.: Commit 3ac2c65 changed README.md:114-116 from a bare 4-space-indented logsey line to a ```sh fenced block. README.md:101-120 (the ````text sample, intro'd by 'Abridged real output') now shows Check 1 exactly as lore/runbook.py:126-130 renders it: '### Check 1 (read-only)', blank, '```sh', c.command, '```', then '- Healthy/- Incident/- Decision'. Ran `uv run python -m lore compile --class gateway-drain-window --format md` (exit=0): its Check 1 section is byte-identical to the README sample's shown lines, and the only omitted lines are trailing (Checks 2-7, Recovery ladder, Guardrails, plus the local-history 'Last lint-validated' line that appears after the shown prefix) — licensed by the 'Abridged' qualifier, so no unconditional pasted-verbatim claim remains. Repo-wide `grep -nP '^(    \S)' README.md` finds only lines 312/318, which are JSON keys inside the fenced ```json consult example, not check commands. Fresh test run `uv run pytest -q` exit_code=0 → '588 passed in 5.24s'.
README-12 is complete: the Quickstart compile sample's Check 1 command now carries the same ```sh fence the binary prints (lore/runbook.py:127-130), no bare indented check commands remain anywhere in README.md, and the abridged sample remains a byte-identical prefix of fresh `lore compile --class gateway-drain-window --format md` output (exit 0), with the full suite green (588 passed). [uncovered failure paths: failure mode 0 (Future changes to runbook.py's markdown renderer (e.g. reordering bullets or renaming the sh fence) would silently desync the README sample again): detected_by is empty — uncovered failure path]
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.: Commit 3ac2c65 changed README.md:114-116 from a bare 4-space-indented logsey line to a ```sh fenced block. README.md:101-120 (the ````text sample, intro'd by 'Abridged real output') now shows Check 1 exactly as lore/runbook.py:126-130 renders it: '### Check 1 (read-only)', blank, '```sh', c.command, '```', then '- Healthy/- Incident/- Decision'. Ran `uv run python -m lore compile --class gateway-drain-window --format md` (exit=0): its Check 1 section is byte-identical to the README sample's shown lines, and the only omitted lines are trailing (Checks 2-7, Recovery ladder, Guardrails, plus the local-history 'Last lint-validated' line that appears after the shown prefix) — licensed by the 'Abridged' qualifier, so no unconditional pasted-verbatim claim remains. Repo-wide `grep -nP '^(    \S)' README.md` finds only lines 312/318, which are JSON keys inside the fenced ```json consult example, not check commands. Fresh test run `uv run pytest -q` exit_code=0 → '588 passed in 5.24s'.
README-12 is complete: the Quickstart compile sample's Check 1 command now carries the same ```sh fence the binary prints (lore/runbook.py:127-130), no bare indented check commands remain anywhere in README.md, and the abridged sample remains a byte-identical prefix of fresh `lore compile --class gateway-drain-window --format md` output (exit 0), with the full suite green (588 passed). [uncovered failure paths: failure mode 0 (Future changes to runbook.py's markdown renderer (e.g. reordering bullets or renaming the sh fence) would silently desync the README sample again): detected_by is empty — uncovered failure path]

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Overall: PASS ✓
