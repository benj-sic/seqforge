"""The stage of life an age is, by the cutoffs MmusDv and HsapDv publish."""

from __future__ import annotations

from typing import Any

import pytest

from seqforge.study.stages import can_mean, stage_at

MOUSE, HUMAN, RAT = "10090", "9606", "10116"


@pytest.mark.parametrize(
    ("taxid", "value", "unit", "name"),
    [
        (MOUSE, 4, "weeks", "juvenile"),
        (MOUSE, 6, "week", "young adult"),
        (MOUSE, 9.9, "months", "young adult"),
        (MOUSE, 10, "month", "middle aged"),
        (MOUSE, 18, "mo", "late adult"),
        (MOUSE, 668, "days", "late adult"),
        (MOUSE, [22, 24], "months", "late adult"),
        (HUMAN, 14, "years", "juvenile"),
        (HUMAN, 39, "y", "young adult"),
        (HUMAN, 40, "yr", "middle aged"),
        (HUMAN, 60, "Years", "late adult"),
        # A range over two stages, an age before birth, no number, no unit of age, no stage list.
        (MOUSE, [2, 24], "months", None),
        (MOUSE, 14.5, "days", None),
        (HUMAN, 16, "weeks", None),
        (MOUSE, None, "months", None),
        (MOUSE, 5, "passages", None),
        (MOUSE, 5, None, None),
        (RAT, 28, "months", None),
        (None, 28, "months", None),
    ],
)
def test_an_age_is_the_stage_its_species_list_starts_at_or_before_it(
    taxid: str | None, value: Any, unit: str | None, name: str | None
) -> None:
    """Contract: an age has one stage, and none where the species' list cannot say."""
    stage = stage_at(taxid, value, unit)
    assert (stage and stage.name) == name


def test_a_general_word_can_mean_some_stages_and_an_exact_one_is_left_to_the_text() -> None:
    """Contract: "adult" can mean any adult stage, "old" only the last, and "fetal" is not judged."""
    late = stage_at(MOUSE, 24, "months")
    assert late is not None
    assert [can_mean(w, late) for w in ("adult", "Old", "aged mice", "young", "fetal")] == [
        True,
        True,
        True,
        False,
        None,
    ]


def test_an_age_beside_or_in_place_of_a_stages_word_does_not_make_the_word_an_exact_one() -> None:
    """Contract: an age names no stage, so it hides no general word and contradicts nothing, and an
    exact stage stays exact with a number in it."""
    late = stage_at(MOUSE, 24, "months")
    assert late is not None
    said = {
        "24 months": True,
        "22-24-month-old": True,
        "old (24 months)": True,
        "young (3 months old)": False,
        "young (3 months) mice": False,
        "3 month old adult mice": True,
        "14.5 days post coitum": None,
        "E14.5": None,
        "Theiler stage 20": None,
    }
    assert {words: can_mean(words, late) for words in said} == said
