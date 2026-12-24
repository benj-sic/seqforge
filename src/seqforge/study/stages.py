"""The stage of life an age is, by the cutoffs of the species' own stage list.

MmusDv, for the mouse, and HsapDv, for human, give each stage the age it starts at. So for a sample of
either species whose age is a number, code names the ``development_stage``, and every writing model's
reading says the same. :data:`STAGES` copies those cutoffs, because liulab-data's ontology store keeps a
term's names and not its ages. No other species has a row here: its stage is what the text names.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

#: Days in each unit of age, under the names writers give it, each without a plural ``s``.
_DAYS = {
    **dict.fromkeys(("d", "day"), 1.0),
    **dict.fromkeys(("w", "wk", "week"), 7.0),
    **dict.fromkeys(("m", "mo", "mon", "month"), 365.25 / 12),
    **dict.fromkeys(("y", "yr", "year"), 365.25),
}


@dataclass(frozen=True)
class Stage:
    """One stage of a species' list, and the age it starts at. It ends where the next one starts."""

    name: str
    id: str
    from_age: float
    unit: str


#: Each species' stages, by NCBI Taxonomy id, youngest first. Both lists start after birth, later than
#: any length of gestation in the same units, so an age before birth gets no stage here.
STAGES: dict[str, tuple[Stage, ...]] = {
    "10090": (
        Stage("juvenile", "MmusDv:0000178", 23, "day"),
        Stage("young adult", "MmusDv:0000153", 6, "week"),
        Stage("middle aged", "MmusDv:0000135", 10, "month"),
        Stage("late adult", "MmusDv:0000134", 18, "month"),
    ),
    "9606": (
        Stage("child", "HsapDv:0000265", 1, "year"),
        Stage("juvenile", "HsapDv:0000271", 5, "year"),
        Stage("young adult", "HsapDv:0000266", 15, "year"),
        Stage("middle aged", "HsapDv:0000267", 40, "year"),
        Stage("late adult", "HsapDv:0000227", 60, "year"),
    ),
}

_ADULT = frozenset({"young adult", "middle aged", "late adult"})
_YOUNG = frozenset({"child", "juvenile", "young adult"})
_OLD = frozenset({"late adult"})
#: The stages each general word for a stage can mean, by the word folded to lower case.
_MEANS = {
    "adult": _ADULT,
    "adulthood": _ADULT,
    "mature": _ADULT,
    "young": _YOUNG,
    "young adult": frozenset({"young adult"}),
    "juvenile": frozenset({"juvenile"}),
    "adolescent": frozenset({"juvenile", "young adult"}),
    "middle aged": frozenset({"middle aged"}),
    "middle-aged": frozenset({"middle aged"}),
    "old": _OLD,
    "aged": _OLD,
    "elderly": _OLD,
    "late adult": _OLD,
}

#: Nouns a general word may stand before without saying more, as in "adult animals".
_NOUNS = ("stage", "mouse", "mice", "animal", "animals")

#: An age written out, with its brackets, as in "old (24 months)". It names no stage.
_AGE = re.compile(
    rf"\(?\b\d+(\.\d+)?(\s*[-–]\s*\d+(\.\d+)?)?[\s-]*({'|'.join(_DAYS)})s?\b([\s-]*old\b)?\)?"
)


def stage_at(taxid: str | None, value: Any, unit: str | None) -> Stage | None:
    """The stage of an age, or ``None``.

    ``value`` is a number or a ``[low, high]`` range. There is no stage for a species with no row in
    :data:`STAGES`, a unit that is no unit of age, an age below the first stage, or a range that
    crosses from one stage into another.
    """
    folded = (unit or "").strip().lower()
    days = _DAYS.get(folded) or _DAYS.get(folded.removesuffix("s"))
    if days is None or value is None:
        return None
    ends = value if isinstance(value, list) else [value]
    at = set()
    for end in ends:
        begun = [s for s in STAGES.get(str(taxid), ()) if s.from_age * _DAYS[s.unit] <= end * days]
        at.add(begun[-1] if begun else None)
    return at.pop() if len(at) == 1 else None


def can_mean(text: str, stage: Stage) -> bool | None:
    """Whether a stage's words can mean ``stage``; ``None`` for words that are no general one.

    An age among the words is passed over, and words that are only an age contradict no stage.
    """
    word = " ".join(_AGE.sub(" ", text.lower()).split())
    if not word and text.strip():
        return True
    for noun in _NOUNS:
        word = word.removesuffix(f" {noun}")
    means = _MEANS.get(word)
    return None if means is None else stage.name in means
