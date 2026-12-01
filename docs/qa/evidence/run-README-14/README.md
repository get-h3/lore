# README-14 evidence — lore README health sweep 2026-12-01

Lane: lore-readme (scheduler tick lore-readme-2026-12-01-21-03-21)
Audited tip: 8d0066f5c67a99092daab33acd137b4a8ac8c97a (origin/main parity verified pre-sweep)
README.md content sha256: 716fcf7e6c15865798b05abbda4b3baf6276a043253aff209cbe671073773d8f

## Finding (P5 — doc severity P5 by Bane ruling 2026-09-30)

README.md:475-480 states the registry has "13 curated classes PLUS the
`unclassified` catch-all bucket (14 rows, **never 14 classes**)" and that the
api/table distinguish the bucket row. The `lore audit` summary line prints the
opposite — it calls all 14 rows "classes":

    $ uv run python -m lore audit | tail -1
    summary: 14 classes; 1 with zero real commands; ...

(captured in `audit-summary.txt`, rc=0). The table above that line correctly
renders 13 curated rows plus `[bucket] unclassified` (bucket column `yes`),
and `--format json` carries `bucket: true` on the unclassified entry only —
both verified this sweep — so the summary string is the lying surface.

Source: `lore/__main__.py:805` (table renderer) and `:754` (md renderer) both
build the line as `f"summary: {len(rows)} classes; ..."`, and `len(rows)` is
14 (13 curated + bucket).

Supported side: the README taxonomy and the table/JSON renderers (13 classes
+ 1 bucket = 14 rows). Fix direction: change the audit summary string to
"14 rows (13 classes + 1 unclassified bucket)" or simply
`{len(rows)} rows`, in BOTH renderers (lore/__main__.py:754 and :805). Do not
rewrite the README paragraph — it is accurate.

Exact probes (frozen in `audit-summary.txt`, sha256
1ae94cbe888df83e8314e503a6d98171c1e47ad7d44a38528ce23230447d0aa3):

    $ uv run python -m lore audit | tail -1
    summary: 14 classes; 1 with zero real commands; last_validated is never ...

    $ grep -n 'classes; ' lore/__main__.py
    754:            f"**Summary:** {len(rows)} classes; {zero_command} with zero real "
    805:        f"summary: {len(rows)} classes; {zero_command} with zero real "

## Scope of this sweep

Same sweep as README-13; see that artifact for the full command matrix.
Twenty-three documented command invocations ran at the audited tip
(README.md:26 "Every command below was run and its output pasted verbatim"),
including the stranger install path; all other samples matched live output.
