# Dogfood run 20 — shipped logsey export is now consumed, and the docs did not follow

Tick: lore-dogfood-2026-12-02-16-16-25 (delivery 1)
Measured tree: 3c36efa31725bb650ad1ae5f2bb832371d026647 (origin/main, parity 0 0)
Product repo: get-h3/lore; lane stand-in resolved to the canonical checkout at /home/kara/get-h3/lore.

## Promise

A responder can match a fleet symptom to a failure class, obtain a runbook
proposal, and plan a safe validation. A post-incident operator can sweep a
prior evidence trail from the installed `logsey` producer into per-class
absorb proposals.

## Angle

Run 19 (tree a38e231) filed LORE-020-R2: the shipped logsey 0.2.1 Markdown
export was silently treated as empty by `lore absorb`. That row closed with a
parser fix (6d81c3f) whose own evidence replayed one saved export. This run
re-walks the consumer path with exports produced FRESH by the installed
producer today — two windows, two formats — and adjudicates the shipped
documentation against the fixed behaviour.

## Real use

1. Fresh `git archive HEAD` consumer at 3c36efa in scratch, installed with the
   documented path (`uv venv` + `uv pip install -e '.[dev]'`), rc 0.
2. Headline verb: `.venv/bin/python -m lore match "drain 503"` returned
   `gateway-drain-window confidence=0.90`, rc 0.
3. Producer, default documented form: `logsey export --window 24h --format md`
   returned rc 0 after 162.37 s (stale-index warning from logsey itself,
   upstream cost, not lore) and wrote a 23,084-byte, 212-line export: the
   `## logsey evidence block` header, captured/corpus/window metadata, and a
   `| rowid | source | ts | level | message |` pipe table with 201 data rows.
   Consumer: `lore absorb --window 24h --source dogfood-dagger --trail-file
   export-fresh.md` returned rc 0 with ONE `unclassified` proposal carrying
   201 evidence entries — a non-empty proposal where run 19 got an empty one.
   The LORE-020-R2 fix holds on a fresh producer run.
4. Per-class grouping on real rows: `logsey export --window "2026-10-03
   22:20-22:30" --format md` (rc 0 after 109.07 s) produced 212 lines covering
   a real gateway drain window. `lore absorb --window 10m --trail-file` grouped
   it into 2 proposals: `unclassified` (199 entries) and
   `gateway-drain-window` (2 entries). The same trail piped on stdin
   (`cat export-drain.md | lore absorb ...`) produced the identical grouping,
   so the documented stdin path agrees with `--trail-file`.
5. Producer, alternative documented form: `logsey export --window "2026-10-03
   22:20-22:30" --format json` returned rc 0 and a 43,598-byte single JSON
   document (`{"columns": [...], "rows": [[...]]}` — no header, no fence).
   Consumer on that document: rc 0 and
   `no classifiable evidence blocks in the trail (no blocks found — nothing
   proposed, nothing written)` while the file holds 200 rows. logsey's own
   `--help` says the json form exists "so a machine consumer (jq, a pipeline)
   can parse stdout directly"; lore is that consumer and says nothing.

## Findings

- LORE-20261015 (P2) — the LORE-020-R2 fix changed what the parser accepts but
  left every teaching surface stating the old contract: `LOGSEY_EXPORT_SHAPE_HINT`
  (the user-facing hint LORE-053 introduced), the `lore/evidence.py` module
  docstring "Accepted shapes" list, `docs/INSTALL.md` "The `absorb` trail
  contract", `README.md` around line 404, and three current-tense paragraphs in
  `skills/lore-usage/SKILL.md` all say a fenced block plus bare-ISO lines is
  required. A reader following the shipped skill would hand-build a fenced
  fixture; nothing tells them the live producer's table export is now accepted.
- LORE-20261016 (P2) — the shipped producer's other machine-consumer format
  (`--format json`) is silently empty at the consumer: rc 0, "no blocks found",
  on a 43,598-byte / 200-row document. This is the same silent-absence shape
  LORE-020-R2 fixed for the md form, on the unclaimed-JSON path. Row asks for
  either acceptance of the documented JSON document or an explicit
  unsupported-shape diagnosis instead of a bare empty, while keeping plain
  non-export noise an honest rc 0 empty.

- LORE-020-R2-R2 (P3, recurrence of the closed parser fix) — a logsey md export
  built with a custom `--sql` projection gains a phantom evidence row. The
  table header is dropped only when one of its cells is in a fixed vocabulary
  (`timestamp/kind/source/severity/detail/ts/id/level/message/component/unit`);
  `logsey export --sql "SELECT class, count(*) FROM logs GROUP BY class"` emits
  a `class | count` header, which is not in that set, so the header itself
  becomes an evidence block: 143 real rows + 1 fabricated entry, whose detail
  reads literally `class | count`. The closed row's own judge note predicted
  this residual ("header-word drop is vocabulary-sensitive … phantom header
  row risk"); this run is its first live measurement. Fix direction: detect the
  header by the markdown alignment row, which the producer always emits.

## Performance

Host: 16 cores, loadavg 16.25/15.99/14.60 during measurement.
`hyperfine --warmup 3 --runs 10 'python -m lore match "drain 503"'`:
71.2 ms ± 7.4 ms, range 63.2–86.8 ms, every run rc 0.
`hyperfine --warmup 2 --runs 10` on the 201-block real absorb: 89.8 ms ± 8.4 ms,
range 75.1–100.0 ms, every run rc 0. A fresh-venv first process (cold) ran in
0.07 s. One-shot absorb samples were 0.07–0.08 s. Nothing here is a wait a user
would notice, so no PERF row was filed; the 109–162 s sighted on the producer is
logsey's stale-index cost and is not assigned to lore.

## Fresh-machine install

`bunker-qa.sh launch` ran against the bound identity `lore` (the first attempt
was refused TARGET-INVALID because the identity was declared as `get-h3/lore`
instead of the remote-resolved `lore`; that refusal is setup evidence, not a
product result). Agent `efb28188` on bunker-mvp, tested HEAD 3c36efa. Battery
cells collected in `docs/qa/evidence/run20/bunker-cells.txt` with the launch
evidence digest.

## Verdict

PROMISING-BUT-ROUGH. The consumer/producer seam works on real producer output
in both documented md paths (file and stdin) and groups real fleet rows into
the right class. The remaining roughness is documentation and the other
producer format: the tool now does something its own docs say it cannot, and
silently skips a format logsey advertises for machine consumers.

Artifacts: `docs/qa/evidence/run20/INDEX.md`, this report,
`docs/dogfood/diagnostics.md` run-20 section, `skills/lore-usage/SKILL.md`
run-20 note.
