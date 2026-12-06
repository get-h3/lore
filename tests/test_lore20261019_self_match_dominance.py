"""LORE-20261019: class name round-trip dominance + the 'worktree reap' steal fix.

Board row LORE-20261019 (dogfood run 22, tick lore-dogfood-2026-12-05-16-58-37):
6 of 13 curated classes did not classify their own name/title phrasing, and
shared-checkout-collision's bare ``worktree reap`` signature alternative
stole the worktree-reap-data-loss class's own name at 0.90, routing the
tick-start consult (LORE-007) to the wrong runbook.

The pins here iterate the LIVE registry (derived from SEED_CLASSES via
get_registry(), never a hand list), so a new curated class joins the
dominance pin automatically and a count drift lands loudly. Threshold
doctrine is untouched: fixes are token-exact signatures for canonical
phrases, never gate loosening.
"""

from lore.classes import SEED_CLASSES, UNCLASSIFIED_ID, get_registry
from lore.classifier import classify, classify_all


def _name_phrasings(cls):
    """The class's own name/title phrasings: the curated name, its lowercase
    shape, and the id read as a title (the board-title form LORE-007 feeds
    the tick-start consult)."""
    phrasings = [cls.name, cls.name.lower()]
    id_phrasing = cls.id.replace("-", " ")
    if id_phrasing not in phrasings:
        phrasings.append(id_phrasing)
    return phrasings


def test_every_curated_class_name_round_trips_to_itself():
    # Criterion 1: for EVERY curated class, feeding the class's own
    # name/title phrasing must top-match ITSELF at least as high as any
    # other class. Derived from the live registry — never a hand list —
    # so a new class cannot dodge the pin.
    curated = [c for c in get_registry().all_classes() if c.id != UNCLASSIFIED_ID]
    # Sanity anchor: the registry the test sweeps IS the seed table (counts
    # derived, never a literal).
    assert len(curated) == len(SEED_CLASSES)
    for cls in curated:
        for phrasing in _name_phrasings(cls):
            candidates = classify_all(phrasing)
            assert candidates, f"{cls.id}: no candidates for {phrasing!r}"
            top = candidates[0]
            assert top.class_id == cls.id, (
                f"{cls.id}: own name/title {phrasing!r} top-matched "
                f"{top.class_id} (conf={top.confidence}) — the class does "
                "not match its own name"
            )
            other_confs = [
                c.confidence
                for c in candidates
                if c.class_id not in (cls.id, UNCLASSIFIED_ID)
            ]
            assert all(top.confidence >= conf for conf in other_confs), (
                f"{cls.id}: {phrasing!r} ranks another class above itself"
            )


def test_worktree_reap_data_loss_title_is_no_longer_stolen():
    # Criterion 2: the bare reap title classifies the reap class by
    # SIGNATURE — not as a shared-checkout-collision echo.
    result = classify("Worktree reap data loss")
    assert result.class_id == "worktree-reap-data-loss"
    assert result.confidence >= 0.9
    assert result.matched_signature is not None
    assert "reap" in result.matched_signature


def test_genuine_collision_text_still_resolves_collision():
    # Criterion 3 negative control: narrowing the reap alternative must
    # not break the class that owns collisions.
    result = classify("two sessions edited the same checkout, index.lock left behind")
    assert result.class_id == "shared-checkout-collision"
    assert result.confidence >= 0.9


def test_worktree_reap_with_collision_context_stays_collision():
    # The reap alternative's remaining purpose (LORE-034 doctrine): reap
    # phrasing WITH sibling/collision context belongs to the collision
    # family, not the reap class.
    result = classify(
        "worktree reap collision: index.lock fight between sibling workers"
    )
    assert result.class_id == "shared-checkout-collision"
    assert result.confidence >= 0.9


def test_bare_worktree_deleted_with_collision_context_stays_collision():
    # LORE-034 documented intent preserved: bare "worktree deleted" +
    # sibling/collision context still resolves the collision family.
    result = classify(
        "worktree deleted mid-tick; a sibling worker held index.lock "
        "on the same checkout"
    )
    assert result.class_id == "shared-checkout-collision"
    assert result.confidence >= 0.9


def test_disk_pressure_canonical_phrases_resolve():
    # Criterion 4: the canonical disk-full error text and the class's own
    # descriptor phrase resolve disk-pressure-corruption by signature.
    for text in ("no space left on device", "truncated JSONL record"):
        result = classify(text)
        assert result.class_id == "disk-pressure-corruption", text
        assert result.confidence >= 0.9, text


def test_unrelated_phrase_stays_unclassified():
    # Criterion 4 negative control + criterion 5 honesty rule: an
    # unrelated phrase returns unclassified at 0.0 — the fix narrows
    # stolen phrases, it does not loosen thresholds.
    result = classify("connection refused")
    assert result.class_id == UNCLASSIFIED_ID
    assert result.confidence == 0.0
