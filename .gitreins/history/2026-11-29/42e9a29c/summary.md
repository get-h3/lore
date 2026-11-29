# Verdict: DOC-15

**Task:** Board evidence citation corrections
**Evaluated:** 2026-11-29T01:28:17.471068
**Result:** ✗ FAIL (DEGRADED — skipped checks)

## Criteria

- ✗ **FAILIF: any of the 21 named complete rows lacks an id-bearing foreman_note with a resolvable repo-relative path or none: reason, or the new audit event omits event ids 170, 171, 174.**
  - Criterion's PROOF command run verbatim from repo root: exit_code=1, AssertionError. Decomposition: all 21 rows exist in .coding-hermes/board/tasks.jsonl and every foreman_note contains its row id (conjunct 1 ok); events 170/171/174 exist as real event rows (qa_recurrence, QA-LORE-2/QA-LORE-3) and are cited in new audit event 502 events_reviewed=[170,171,174] (conjunct 3 ok). Failing conjunct 2: 5 complete rows have neither a 'none:' substring nor any whitespace-separated token resolving via pathlib.Path(p).is_file(): LORE-046 (note cites 'test=tests/test_lore046_match_output.py evidence=gitreins-verdict-c3bf13c9' — key=value tokens never resolve), LORE-055, LORE-056, LORE-062, LORE-20261008. Identical failure against committed state (git show HEAD:.coding-hermes/board/tasks.jsonl → committed BAD rows: same 5). Root cause: audit event 502 in commit 9a04f1a (merged 0ab9b17) lists rows_already_resolvable=['LORE-046','LORE-20261008','LORE-055','LORE-056','LORE-062','README-3'] and only edited rows_corrected (15 rows); that exemption was wrong for 5 of the 6 rows (only README-3 actually resolves), leaving 15/21 rows compliant instead of 21/21.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✗ **tier2**
  - INCOMPLETE
  ✗ FAILIF: any of the 21 named complete rows lacks an id-bearing foreman_note with a resolvable repo-relative path or none: reason, or the new audit event omits event ids 170, 171, 174.: Criterion's PROOF command run verbatim from repo root: exit_code=1, AssertionError. Decomposition: all 21 rows exist in .coding-hermes/board/tasks.jsonl and every foreman_note contains its row id (conjunct 1 ok); events 170/171/174 exist as real event rows (qa_recurrence, QA-LORE-2/QA-LORE-3) and are cited in new audit event 502 events_reviewed=[170,171,174] (conjunct 3 ok). Failing conjunct 2: 5 complete rows have neither a 'none:' substring nor any whitespace-separated token resolving via pathlib.Path(p).is_file(): LORE-046 (note cites 'test=tests/test_lore046_match_output.py evidence=gitreins-verdict-c3bf13c9' — key=value tokens never resolve), LORE-055, LORE-056, LORE-062, LORE-20261008. Identical failure against committed state (git show HEAD:.coding-hermes/board/tasks.jsonl → committed BAD rows: same 5). Root cause: audit event 502 in commit 9a04f1a (merged 0ab9b17) lists rows_already_resolvable=['LORE-046','LORE-20261008','LORE-055','LORE-056','LORE-062','README-3'] and only edited rows_corrected (15 rows); that exemption was wrong for 5 of the 6 rows (only README-3 actually resolves), leaving 15/21 rows compliant instead of 21/21.
  ✗ Coverage FAILED — ungraded: FAILIF: any of the 21 named complete rows lacks an id-bearing foreman_note with a resolvable repo-relative path or none: reason, or the new audit event omits event ids 170, 171, 174. PROOF: python3 -c "import json, pathlib; ids={\"LORE-046\",\"LORE-047\",\"SUP-DEPS-LORE-20261006\",\"SUP-DEPS-20261013-LORE\",\"LORE-20261008\",\"LORE-055\",\"LORE-056\",\"LORE-062\",\"LORE-063\",\"README-3\",\"README-5\",\"LORE-060-R2\",\"README-9\",\"DOC-7\",\"LORE-070\",\"DOC-8\",\"PERF-3\",\"README-11-R2\",\"DOC-5-R2\",\"DOC-9\",\"QA-LORE-4-SUP-1\"}; rows={}; [rows.__setitem__(x[\"id\"],x) for x in map(json.loads,pathlib.Path(\".coding-hermes/board/tasks.jsonl\").read_text().splitlines()) if x.get(\"id\") in ids]; assert len(rows)==21 and all(i in rows and i in (rows[i].get(\"foreman_note\") or \"\") and (\"none:\" in (rows[i].get(\"foreman_note\") or \"\") or any(pathlib.Path(p).is_file() for p in (rows[i].get(\"foreman_note\") or \"\").split() if not p.startswith(\"http\"))) for i in ids); events=pathlib.Path(\".coding-hermes/board/events.jsonl\").read_text(); assert \"170\" in events and \"171\" in events and \"174\" in events"
The DOC-15 commit added resolvable citations to only 15 of the 21 named rows — audit event 502 wrongly exempted LORE-046, LORE-055, LORE-056, LORE-062 and LORE-20261008 as 'already resolvable' when their key=value citations resolve under no path check — so the criterion's own proof command exits 1 with AssertionError despite the 588-test suite passing (uv run pytest: 588 passed in 5.69s).
- ✓ **fix_verification**
  - fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged line content could not be resolved to verify .coding-hermes/board/tasks.jsonl; reported unhandled (fail-closed)
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: FAIL
  INCOMPLETE
  ✗ FAILIF: any of the 21 named complete rows lacks an id-bearing foreman_note with a resolvable repo-relative path or none: reason, or the new audit event omits event ids 170, 171, 174.: Criterion's PROOF command run verbatim from repo root: exit_code=1, AssertionError. Decomposition: all 21 rows exist in .coding-hermes/board/tasks.jsonl and every foreman_note contains its row id (conjunct 1 ok); events 170/171/174 exist as real event rows (qa_recurrence, QA-LORE-2/QA-LORE-3) and are cited in new audit event 502 events_reviewed=[170,171,174] (conjunct 3 ok). Failing conjunct 2: 5 complete rows have neither a 'none:' substring nor any whitespace-separated token resolving via pathlib.Path(p).is_file(): LORE-046 (note cites 'test=tests/test_lore046_match_output.py evidence=gitreins-verdict-c3bf13c9' — key=value tokens never resolve), LORE-055, LORE-056, LORE-062, LORE-20261008. Identical failure against committed state (git show HEAD:.coding-hermes/board/tasks.jsonl → committed BAD rows: same 5). Root cause: audit event 502 in commit 9a04f1a (merged 0ab9b17) lists rows_already_resolvable=['LORE-046','LORE-20261008','LORE-055','LORE-056','LORE-062','README-3'] and only edited rows_corrected (15 rows); that exemption was wrong for 5 of the 6 rows (only README-3 actually resolves), leaving 15/21 rows compliant instead of 21/21.
  ✗ Coverage FAILED — ungraded: FAILIF: any of the 21 named complete rows lacks an id-bearing foreman_note with a resolvable repo-relative path or none: reason, or the new audit event omits event ids 170, 171, 174. PROOF: python3 -c "import json, pathlib; ids={\"LORE-046\",\"LORE-047\",\"SUP-DEPS-LORE-20261006\",\"SUP-DEPS-20261013-LORE\",\"LORE-20261008\",\"LORE-055\",\"LORE-056\",\"LORE-062\",\"LORE-063\",\"README-3\",\"README-5\",\"LORE-060-R2\",\"README-9\",\"DOC-7\",\"LORE-070\",\"DOC-8\",\"PERF-3\",\"README-11-R2\",\"DOC-5-R2\",\"DOC-9\",\"QA-LORE-4-SUP-1\"}; rows={}; [rows.__setitem__(x[\"id\"],x) for x in map(json.loads,pathlib.Path(\".coding-hermes/board/tasks.jsonl\").read_text().splitlines()) if x.get(\"id\") in ids]; assert len(rows)==21 and all(i in rows and i in (rows[i].get(\"foreman_note\") or \"\") and (\"none:\" in (rows[i].get(\"foreman_note\") or \"\") or any(pathlib.Path(p).is_file() for p in (rows[i].get(\"foreman_note\") or \"\").split() if not p.startswith(\"http\"))) for i in ids); events=pathlib.Path(\".coding-hermes/board/events.jsonl\").read_text(); assert \"170\" in events and \"171\" in events and \"174\" in events"
The DOC-15 commit added resolvable citations to only 15 of the 21 named rows — audit event 502 wrongly exempted LORE-046, LORE-055, LORE-056, LORE-062 and LORE-20261008 as 'already resolvable' when their key=value citations resolve under no path check — so the criterion's own proof command exits 1 with AssertionError despite the 588-test suite passing (uv run pytest: 588 passed in 5.69s).

Stage fix_verification: PASS
  fix_verification: 1 finding(s) verified
  ✗ tier2:item_0 [unclassified] not_fixed: flagged line content could not be resolved to verify .coding-hermes/board/tasks.jsonl; reported unhandled (fail-closed)
  ⚠ verdict capped at needs_review by 1 unhandled finding(s)

Overall: FAIL ✗
