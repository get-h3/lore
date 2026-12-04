# Verdict: LORE-20261015

**Task:** Teach the markdown-table logsey export shape in hint + docstring + docs
**Evaluated:** 2026-12-03T04:21:33.483463
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: LOGSEY_EXPORT_SHAPE_HINT constant names the markdown-table export (table form first) with one example line AND still names the legacy fenced shape; lore/evidence.py 'Accepted shapes' docstring lists the markdown table branch; docs/INSTALL.md, README.md and skills/lore-usage/SKILL.md no longer state a fenced block as a requirement (grep 'fenced block' returns only clearly legacy-labelled mentions). FAILIF: any of those surfaces still requires a fenced block; or the exit-2 unparseable error no longer quotes the hint constant; or the md-table arm returns an empty proposal (behaviour regression).**
  - LOGSEY_EXPORT_SHAPE_HINT (lore/evidence.py:75-88) names the markdown-table export first — "(1) the shipped Markdown table export — a '## logsey evidence block' header line followed by pipe-table rows (e.g. | 2026-10-18T14:30:00Z | incident | gateway drain 503 |)" — and still names the legacy fenced shape — "(2) the legacy fenced code block (``` or ```jsonl) ... bare ISO-8601 timestamp". 'Accepted shapes' docstring (lore/evidence.py:30-34) lists "A Markdown pipe table under a '## logsey evidence block' header". Docs: INSTALL.md:412 "legacy fenced block of log lines" (legacy-labelled); SKILL.md:63 & 143 "legacy fenced block" (legacy-labelled, markdown table named first); SKILL.md:423 "no fenced block" describes the producer, not a requirement; README.md has zero 'fenced block' mentions. FAILIF checks all clear: (1) no surface requires a fenced block; (2) exit-2 error quotes the hint — verified via subprocess: rc=2, 'hint quoted: True' with stderr 'found export marker but no fenced block; accepted shapes: (1) the shipped Markdown table export ...'; (3) md-table arm returns non-empty proposal — verified parse_logsey_export on a markdown table returns count=1 block with detail '1 | gateway | 2026-10-18T14:30:00Z | error | gateway drain 503'. Tests: targeted run of test_lore020r2_logsey_md_export.py + test_lore053_absorb_window_error.py + test_evidence_json_doc.py = 11 passed (exit 0); prior stage full suite 595 passed.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: LOGSEY_EXPORT_SHAPE_HINT constant names the markdown-table export (table form first) with one example line AND still names the legacy fenced shape; lore/evidence.py 'Accepted shapes' docstring lists the markdown table branch; docs/INSTALL.md, README.md and skills/lore-usage/SKILL.md no longer state a fenced block as a requirement (grep 'fenced block' returns only clearly legacy-labelled mentions). FAILIF: any of those surfaces still requires a fenced block; or the exit-2 unparseable error no longer quotes the hint constant; or the md-table arm returns an empty proposal (behaviour regression).: LOGSEY_EXPORT_SHAPE_HINT (lore/evidence.py:75-88) names the markdown-table export first — "(1) the shipped Markdown table export — a '## logsey evidence block' header line followed by pipe-table rows (e.g. | 2026-10-18T14:30:00Z | incident | gateway drain 503 |)" — and still names the legacy fenced shape — "(2) the legacy fenced code block (``` or ```jsonl) ... bare ISO-8601 timestamp". 'Accepted shapes' docstring (lore/evidence.py:30-34) lists "A Markdown pipe table under a '## logsey evidence block' header". Docs: INSTALL.md:412 "legacy fenced block of log lines" (legacy-labelled); SKILL.md:63 & 143 "legacy fenced block" (legacy-labelled, markdown table named first); SKILL.md:423 "no fenced block" describes the producer, not a requirement; README.md has zero 'fenced block' mentions. FAILIF checks all clear: (1) no surface requires a fenced block; (2) exit-2 error quotes the hint — verified via subprocess: rc=2, 'hint quoted: True' with stderr 'found export marker but no fenced block; accepted shapes: (1) the shipped Markdown table export ...'; (3) md-table arm returns non-empty proposal — verified parse_logsey_export on a markdown table returns count=1 block with detail '1 | gateway | 2026-10-18T14:30:00Z | error | gateway drain 503'. Tests: targeted run of test_lore020r2_logsey_md_export.py + test_lore053_absorb_window_error.py + test_evidence_json_doc.py = 11 passed (exit 0); prior stage full suite 595 passed.
The markdown-table logsey export shape is now taught in the hint constant (table form first, legacy fenced shape retained), the 'Accepted shapes' docstring, and all three docs surfaces, with no fenced-block requirement remaining and no behaviour regression in the exit-2 error or md-table arm.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: LOGSEY_EXPORT_SHAPE_HINT constant names the markdown-table export (table form first) with one example line AND still names the legacy fenced shape; lore/evidence.py 'Accepted shapes' docstring lists the markdown table branch; docs/INSTALL.md, README.md and skills/lore-usage/SKILL.md no longer state a fenced block as a requirement (grep 'fenced block' returns only clearly legacy-labelled mentions). FAILIF: any of those surfaces still requires a fenced block; or the exit-2 unparseable error no longer quotes the hint constant; or the md-table arm returns an empty proposal (behaviour regression).: LOGSEY_EXPORT_SHAPE_HINT (lore/evidence.py:75-88) names the markdown-table export first — "(1) the shipped Markdown table export — a '## logsey evidence block' header line followed by pipe-table rows (e.g. | 2026-10-18T14:30:00Z | incident | gateway drain 503 |)" — and still names the legacy fenced shape — "(2) the legacy fenced code block (``` or ```jsonl) ... bare ISO-8601 timestamp". 'Accepted shapes' docstring (lore/evidence.py:30-34) lists "A Markdown pipe table under a '## logsey evidence block' header". Docs: INSTALL.md:412 "legacy fenced block of log lines" (legacy-labelled); SKILL.md:63 & 143 "legacy fenced block" (legacy-labelled, markdown table named first); SKILL.md:423 "no fenced block" describes the producer, not a requirement; README.md has zero 'fenced block' mentions. FAILIF checks all clear: (1) no surface requires a fenced block; (2) exit-2 error quotes the hint — verified via subprocess: rc=2, 'hint quoted: True' with stderr 'found export marker but no fenced block; accepted shapes: (1) the shipped Markdown table export ...'; (3) md-table arm returns non-empty proposal — verified parse_logsey_export on a markdown table returns count=1 block with detail '1 | gateway | 2026-10-18T14:30:00Z | error | gateway drain 503'. Tests: targeted run of test_lore020r2_logsey_md_export.py + test_lore053_absorb_window_error.py + test_evidence_json_doc.py = 11 passed (exit 0); prior stage full suite 595 passed.
The markdown-table logsey export shape is now taught in the hint constant (table form first, legacy fenced shape retained), the 'Accepted shapes' docstring, and all three docs surfaces, with no fenced-block requirement remaining and no behaviour regression in the exit-2 error or md-table arm.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
