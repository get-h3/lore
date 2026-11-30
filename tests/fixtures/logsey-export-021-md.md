## logsey evidence block

- captured: 2026-11-29T16:32:18Z
- corpus: /home/example/.local/share/logsey/corpus.jsonl
- window: last 1h (rows before 2026-11-29T15:32:18Z or without a parsable ts are excluded)
- engine: JSONL corpus mini-engine (pre-DuckDB, LOGSEY-006)

| rowid | source | ts | level | message |
|---|---|---|---|---|
| 1001 | app-watchdog | 2026-11-29T15:35:01Z | INFO | WATCHDOG: example service restarted |
| 1002 | app-scheduler | 2026-11-29T15:36:23Z | WARN | provider lane drained (example incident) |
| 1003 | app-composite | 2026-11-29T15:39:20Z | INFO | [gateway-memory] rc=0 out=0b |
| 1004 | app-watchdog | 2026-11-29T15:45:01Z | INFO | WATCHDOG: heartbeat ok |
| 1005 | app-skill-lock | 2026-11-29T16:17:19Z | WARN | DRIFT in example-skill — reverting |
| 1006 | app-watchdog | 2026-11-29T16:30:01Z | INFO | WATCHDOG: no process (restart in progress?) |
