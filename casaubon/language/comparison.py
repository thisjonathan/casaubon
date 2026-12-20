"""The consequences of changing a reading while keeping a document fixed."""
from collections.abc import Mapping, Sequence

from .. import dialogue


def _environment(side, choices):
    if not isinstance(choices, Mapping):
        raise ValueError(f"Give a mapping of reading axes to senses for {side}.")
    readings = dict(choices)
    for axis, sense in readings.items():
        if axis not in dialogue.READINGS:
            raise ValueError(f"Unknown reading axis {axis!r} on {side}.")
        senses = dialogue.READINGS[axis]
        if not isinstance(sense, str) or sense not in senses:
            raise ValueError(f"Unknown reading {sense!r} for {axis} on {side}. "
                             f"Choose from {', '.join(senses)}.")
    return readings


def reading_delta(questions: Sequence[str], document: str, left: Mapping[str, str],
                  right: Mapping[str, str]) -> list[dict]:
    """Compare two reading environments over one fixed document closure.

    Keep changed occurrences in input order, with original text and 1-based
    positions. An ambiguous side has neither a claim nor a verdict.
    """
    if not isinstance(questions, Sequence) or isinstance(questions, (str, bytes)):
        raise ValueError("Give an ordered sequence of questions.")
    if not isinstance(document, str) or document not in dialogue.DOCS:
        raise ValueError(f"Unknown document {document!r}. See python3 -m casaubon list.")
    left = _environment("left", left)
    right = _environment("right", right)
    known = dialogue.close((document,))

    def answer(question, readings):
        try:
            claim = dialogue.elaborate(question, readings)
        except dialogue.Ambiguous:
            return {"claim": None, "verdict": None, "ambiguous": True}
        return {"claim": claim, "verdict": dialogue.status(known, claim), "ambiguous": False}

    rows = []
    for position, question in enumerate(questions, 1):
        if not isinstance(question, str):
            raise ValueError(f"Question {position} must be text.")
        before, after = answer(question, left), answer(question, right)
        if before != after:
            rows.append({"position": position, "question": question, "left": before, "right": after})
    return rows
