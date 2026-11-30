"""LORE-020-R2 — shipped logsey Markdown export must not silently become empty.

Recurrence of LORE-020 with a new mechanism: logsey 0.2.1 (shipped) emits a
``## logsey evidence block`` header plus a Markdown pipe table — no fenced
block, no bare ISO lines. ``parse_logsey_export`` used to fall through every
shape branch and return ``[]``, so ``lore absorb`` answered exit 0 with "no
classifiable evidence blocks" for a non-empty 40+ row export (dogfood run 19,
measured tree a38e231: producer rc 0, consumer rc 0, zero proposals).

Contracts pinned here:

1. The shipped Markdown export shape parses into ``logsey-export`` blocks
   (fixture mirrors the real producer wire shape; row counts are DERIVED from
   the fixture file, never hardcoded).
2. Producer-to-consumer integration: the exact dogfood command
   (``absorb --window 1h --source dogfood-dagger --trail-file <export>``)
   yields a proposal carrying ``source=dogfood-dagger`` with every block
   classified — an exit-0 "no classifiable evidence blocks" result for this
   fixture FAILS.
3. Header present but no Markdown table rows stays an explicit failure
   (never a silent empty result).
4. Near-miss guards: the legacy fenced shape still parses; pipe-table text
   WITHOUT the logsey header stays unclaimed empty input (no false positive).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from lore.evidence import LogseyExportParseError, parse_logsey_export

FIXTURE = Path(__file__).parent / "fixtures" / "logsey-export-021-md.md"


def _fixture_text() -> str:
    return FIXTURE.read_text(encoding="utf-8")


def _fixture_row_count() -> int:
    """DERIVED count: data rows of the fixture's pipe table."""
    rows = 0
    for line in _fixture_text().splitlines():
        s = line.strip()
        if s.startswith("|") and not _is_separator(s) and not _is_header_row(s):
            rows += 1
    return rows


def _is_separator(s: str) -> bool:
    import re

    return bool(re.fullmatch(r"[\s|:-]+", s))


def _is_header_row(s: str) -> bool:
    return "rowid" in s


def test_md_export_shape_parses_to_blocks():
    """The shipped 0.2.1 Markdown export shape parses into evidence blocks."""
    text = _fixture_text()
    blocks = parse_logsey_export(text)
    expected = _fixture_row_count()
    assert len(blocks) == expected, (len(blocks), expected)
    assert expected >= 2  # sanity: the fixture is a real table, not degenerate
    for b in blocks:
        assert b.kind == "logsey-export"
        assert b.observed_at is not None  # the ts column parsed
        assert b.detail  # row cells joined, never blank
    assert blocks[0].detail.startswith("1001 | app-watchdog")


def test_md_export_header_without_table_rows_is_explicit_failure():
    """Marker present, no Markdown table: explicit error, NOT a silent []."""
    text = "## logsey evidence block\n\n- captured: 2026-11-29T16:32:18Z\n\nno table here\n"
    with pytest.raises(LogseyExportParseError) as ei:
        parse_logsey_export(text)
    assert "export" in str(ei.value).lower() or "fenced" in str(ei.value).lower()


def test_legacy_fenced_export_still_parses():
    """Near-miss guard: the older header+fenced shape still goes through."""
    text = (
        "logsey export --window 1h\n"
        "```\n"
        '2026-10-18T14:30:00Z kind=logsey-export detail="legacy fenced row"\n'
        "```\n"
    )
    blocks = parse_logsey_export(text)
    assert len(blocks) == 1
    assert blocks[0].kind == "logsey-export"
    assert blocks[0].observed_at is not None


def test_pipe_table_without_header_stays_unclaimed_empty():
    """Pipe-table text with NO logsey marker: still empty (unclaimed input)."""
    text = "| a | b |\n|---|---|\n| 1 | 2 |\n"
    assert parse_logsey_export(text) == []


def test_absorb_md_export_fixture_produces_dogfood_dagger_proposals():
    """Integration: the exact run-19 consumer command classifies every row.

    FAILIF: exit 0 with "no classifiable evidence blocks" (the LORE-020
    regression) — the fixture is non-empty, so the proposal must carry
    source=dogfood-dagger with blocks_total == blocks_classified > 0.
    """
    r = subprocess.run(
        [
            sys.executable,
            "-m",
            "lore",
            "absorb",
            "--window",
            "1h",
            "--source",
            "dogfood-dagger",
            "--trail-file",
            str(FIXTURE),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert "no classifiable evidence blocks" not in r.stdout
    assert r.returncode == 0, (r.returncode, r.stdout, r.stderr)
    proposals = json.loads(r.stdout)
    assert isinstance(proposals, list) and proposals
    p = proposals[0]
    assert p["source"] == "dogfood-dagger"
    sweep = p["sweep"]
    assert sweep["blocks_total"] == sweep["blocks_class"]
    assert sweep["blocks_total"] == _fixture_row_count()
    assert sweep["blocks_total"] > 0
    assert p["added"]["evidence_trail"], "proposal must carry the parsed trail"
