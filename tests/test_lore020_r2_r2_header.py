"""LORE-020-R2-R2 — non-vocabulary Markdown table headers must not become evidence.

Recurrence of the LORE-020-R2 judge residual (dogfood run 20, docs/qa/evidence/
run20/): a custom-SQL logsey export
(``logsey export --format md --sql "SELECT class, count(*) FROM logs GROUP BY class"``)
emits a pipe table whose header cells ('class | count') are NOT in the parser's
fixed ``header_words`` vocabulary, so ``_markdown_table_rows`` returned the
header row as a data row and ``lore absorb`` emitted a fabricated evidence
block whose detail was literally 'class | count'.

Contracts pinned here:

1. A header followed by a Markdown alignment row (cells of only dashes/colons)
   is dropped STRUCTURALLY: the export yields exactly its data-row count, and
   no evidence detail equals the header text.
2. The absorb integration (the exact run-20 consumer command) produces a total
   evidence count equal to the data-row count — never data rows + 1.
3. Fallback preserved: a table WITHOUT an alignment row still drops its header
   via the vocabulary check.
4. Default-column path unchanged: the shipped-export fixture still parses to
   its derived data-row count and its header never appears as a detail.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from lore.evidence import parse_logsey_export

FIXTURE = Path(__file__).parent / "fixtures" / "logsey-export-021-md.md"

HEADER_TEXT = "class | count"
DATA_ROWS = [
    "| gateway-drain-window | 12 |",
    "| guard-degradation | 3 |",
    "| unclassified | 128 |",
]

CUSTOM_SQL_EXPORT = "\n".join(
    [
        "## logsey evidence block",
        "",
        "- captured: 2026-12-02T09:14:00Z",
        "- corpus: /home/example/.local/share/logsey/corpus.jsonl",
        "- window: 2026-10-03 22:20-22:30",
        "",
        "| class | count |",
        "| --- | --- |",
        *DATA_ROWS,
        "",
    ]
)


def test_custom_sql_header_not_emitted_as_evidence() -> None:
    """Non-vocabulary header + alignment row: header dropped, data rows kept."""
    blocks = parse_logsey_export(CUSTOM_SQL_EXPORT)
    assert len(blocks) == len(DATA_ROWS), (
        f"expected {len(DATA_ROWS)} data-row blocks, got {len(blocks)}: "
        f"{[b.detail for b in blocks]}"
    )
    details = [b.detail for b in blocks]
    assert HEADER_TEXT not in details, (
        f"table header emitted as fabricated evidence block: {details}"
    )
    assert details[0].startswith("gateway-drain-window")


def test_absorb_custom_sql_export_evidence_total_matches_data_rows(
    tmp_path: Path,
) -> None:
    """Integration: the run-20 consumer command never counts the header."""
    trail = tmp_path / "export-classes.md"
    trail.write_text(CUSTOM_SQL_EXPORT, encoding="utf-8")
    r = subprocess.run(
        [
            sys.executable,
            "-m",
            "lore",
            "absorb",
            "--window",
            "10m",
            "--source",
            "dogfood-dagger",
            "--trail-file",
            str(trail),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0, (r.returncode, r.stdout, r.stderr)
    proposals = json.loads(r.stdout)
    assert proposals, "non-empty export must yield proposals"
    total = sum(len(p["added"]["evidence_trail"]) for p in proposals)
    assert total == len(DATA_ROWS), (
        f"evidence total {total} exceeds data-row count {len(DATA_ROWS)} "
        "(header counted as evidence)"
    )
    all_details = [
        entry.get("detail", "")
        for p in proposals
        for entry in p["added"]["evidence_trail"]
    ]
    assert HEADER_TEXT not in all_details


def test_vocabulary_header_without_alignment_row_still_dropped() -> None:
    """Fallback: no alignment row — the vocabulary check still drops the header."""
    text = (
        "## logsey evidence block\n"
        "\n"
        "| timestamp | message |\n"
        "| 2026-12-02T09:14:00Z | first data row |\n"
        "| 2026-12-02T09:15:00Z | second data row |\n"
        "\n"
    )
    blocks = parse_logsey_export(text)
    assert len(blocks) == 2, [b.detail for b in blocks]
    assert all("timestamp | message" not in b.detail for b in blocks)


def test_default_column_fixture_path_unchanged() -> None:
    """The shipped 0.2.1 export shape still parses to its derived row count."""
    text = FIXTURE.read_text(encoding="utf-8")
    rows = 0
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and "rowid" not in s and not _is_alignment(s):
            rows += 1
    blocks = parse_logsey_export(text)
    assert len(blocks) == rows
    assert all(not b.detail.startswith("rowid") for b in blocks)


def _is_alignment(s: str) -> bool:
    import re

    return bool(re.fullmatch(r"[\s|:-]+", s))
