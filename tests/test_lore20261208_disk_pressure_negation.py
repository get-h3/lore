"""Disk-pressure signatures must not treat a denial as corruption."""

from lore.classes import SEED_CLASSES
from lore.classifier import classify, classify_all

DISK_CLASS = "disk-pressure-corruption"


def test_negators_in_gap_do_not_produce_confident_disk_match():
    for negator in ("no", "not", "without", "never", "but no"):
        text = f"disk pressure {negator} corruption"
        assert all(
            candidate.class_id != DISK_CLASS or candidate.confidence < 0.30
            for candidate in classify_all(text)
        ), text


def test_positive_disk_pressure_signatures_and_local_negation_scope():
    for text in (
        "disk pressure corrupted the sqlite file",
        "disk-pressure corruption",
        "disk pressure ... and then corrupt",
        "no alerts; disk pressure and then corruption",
        "disk pressure and then corruption, but no alerts",
        "disk pressure notification followed by corruption",
    ):
        result = classify(text)
        assert result.class_id == DISK_CLASS, text
        assert result.confidence == 0.90, text


def test_all_seed_class_names_still_match_at_signature_confidence():
    for cls in SEED_CLASSES:
        result = classify(cls.name)
        assert result.class_id == cls.id, cls.name
        assert result.confidence == 0.90, cls.name
