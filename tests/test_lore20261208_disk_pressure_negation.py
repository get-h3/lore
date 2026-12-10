"""Disk-pressure denials cannot become affirmative keyword labels."""

from lore.__main__ import main
from lore.classes import SEED_CLASSES, UNCLASSIFIED_ID
from lore.classifier import classify, classify_all

DISK_CLASS = "disk-pressure-corruption"


def test_denied_disk_pressure_is_not_a_classification(capsys):
    for negator in ("no", "not", "without", "never", "but no"):
        text = f"disk pressure {negator} corruption"
        assert classify(text).class_id == UNCLASSIFIED_ID
        assert all(c.class_id != DISK_CLASS for c in classify_all(text))
        assert main(["match", text]) == 0
        output = capsys.readouterr().out
        assert output.startswith("unclassified\t"), output
        assert DISK_CLASS not in output


def test_positive_disk_pressure_signatures_and_local_negation_scope():
    for text in (
        "disk pressure corrupted the sqlite file",
        "disk-pressure corruption",
        "disk pressure and then corrupt",
        "no alerts; disk pressure and then corruption",
        "disk pressure and then corruption, but no alerts",
        "disk pressure notification followed by corruption",
        "disk pressure but no corruption; ENOSPC",
    ):
        result = classify(text)
        assert result.class_id == DISK_CLASS, text
        assert result.confidence == 0.90, text


def test_all_seed_class_names_still_match_at_signature_confidence():
    for cls in SEED_CLASSES:
        result = classify(cls.name)
        assert result.class_id == cls.id, cls.name
        assert result.confidence == 0.90, cls.name


def test_non_negated_keyword_fallback_remains_unchanged():
    result = classify("disk pressure on the volume")
    assert result.class_id == DISK_CLASS
    assert result.confidence == 0.267
    assert result.matched_keywords == ("disk pressure", "volume")
