"""Machine-readable logsey documents flow through the absorb CLI."""

import json
import subprocess
import sys

from lore.absorb import absorb_sweep
from lore.evidence import LOGSEY_EXPORT_SHAPE_HINT, parse_logsey_export

COLUMNS = ["rowid", "source", "ts", "level", "message"]
ROWS = [
    [1, "gateway", "2026-10-18T14:30:00Z", "error", "gateway drain 503"],
    [2, "worker", "2026-10-18T14:31:00Z", "info", "worker recovered"],
]


def run_absorb(text):
    return subprocess.run(
        [sys.executable, "-m", "lore", "absorb", "--window", "2h"],
        input=text,
        text=True,
        capture_output=True,
        check=False,
    )


def test_json_document_to_proposals_and_markdown_grouping():
    document = json.dumps({"columns": COLUMNS, "rows": ROWS}, indent=2)
    blocks = parse_logsey_export(document)
    assert len(blocks) == len(ROWS)
    assert [b.detail for b in blocks] == [r[4] for r in ROWS]
    assert [b.source for b in blocks] == [r[1] for r in ROWS]
    assert [b.observed_at for b in blocks] == [r[2] for r in ROWS]
    md = "## logsey evidence block\n| " + " | ".join(COLUMNS) + " |\n"
    md += "| " + " | ".join("---" for _ in COLUMNS) + " |\n"
    md += "".join("| " + " | ".join(map(str, row)) + " |\n" for row in ROWS)
    assert [p["class_id"] for p in absorb_sweep(blocks)] == [
        p["class_id"] for p in absorb_sweep(parse_logsey_export(md))
    ]
    result = run_absorb(document)
    assert result.returncode == 0, result.stderr
    proposals = json.loads(result.stdout)
    assert sum(p["sweep"]["blocks_class"] for p in proposals) == len(ROWS)


def test_negative_controls():
    plain = run_absorb("ordinary prose\n")
    assert plain.returncode == 0
    assert "no classifiable evidence blocks" in plain.stdout
    claimed = run_absorb("## logsey evidence block\n")
    assert claimed.returncode != 0
    assert LOGSEY_EXPORT_SHAPE_HINT in claimed.stderr
