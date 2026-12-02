Producer wire shapes observed on 2026-12-02 with logsey 0.2.1 (values redacted/placeholder)

A) `logsey export --format md` (default) — accepted by lore absorb at 3c36efa

```
## logsey evidence block

- captured: <ISO-8601 utc stamp>
- corpus: <host path to corpus.jsonl>
- window: last 24h (rows before <ISO-8601 utc stamp> or without a parsable ts are excluded)
- engine: JSONL corpus mini-engine (pre-DuckDB, LOGSEY-006)

| rowid | source | ts | level | message |
| --- | --- | --- | --- | --- |
| <n> | <source> | <ISO-8601 utc stamp> | <level or empty> | <message text> |
```

No fenced block, no bare-ISO evidence lines, one pipe table. Note the `level`
column is frequently empty in the shipped corpus.

B) `logsey export --format json` — NOT consumed by lore absorb at 3c36efa

```
{
  "columns": ["rowid","source","ts","level","message"],
  "rows": [[<n>, "<source>", "<ISO-8601 utc stamp>", "<level or empty>", "<message text>"], ...]
}
```

`logsey export --help` says this form exists "so a machine consumer (jq, a
pipeline) can parse stdout directly". `lore absorb --trail-file <that document>`
answers rc 0 with `no classifiable evidence blocks in the trail (no blocks
found — nothing proposed, nothing written)`.

C) The shape the shipped docs still require (a fenced block plus bare-ISO lines)
   is the PRD-level legacy shape and still parses; it is no longer the shape the
   installed producer emits by default.
