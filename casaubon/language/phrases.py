"""Typed interpretations of a phrase before a speaker selects a reading."""
from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

from .. import dialogue
from ..terms import SignedClaim, parse_claim


@dataclass(frozen=True)
class Phrase:
    """The available typed readings before a speaker chooses a sense."""

    text: str
    key: str
    readings: Mapping[str, SignedClaim]


def lookup_phrase(text: str) -> Phrase | None:
    """Return the readings of a registered phrase, or None for other input such as a formula."""
    if not isinstance(text, str):
        raise TypeError("Expected a phrase as text.")
    phrase = " ".join(text.lower().split())
    unsigned = phrase.removeprefix("!").strip()
    entry = dialogue.PHRASES.get(unsigned)
    if entry is None:
        return None
    key, _ = entry
    senses = dialogue.READINGS.get(key)
    if not senses:
        raise ValueError(f"No readings registered for {key!r}.")
    readings = {
        sense: parse_claim(dialogue.elaborate(phrase, {key: sense}))
        for sense in senses
    }
    return Phrase(phrase, key, MappingProxyType(readings))


def parse_phrase(text: str) -> Phrase:
    """Require a registered phrase and enumerate its readings without consulting the sources.

    A leading exclamation mark denies each alternative independently.
    For an explicit formula such as count(natures,one), use parse_claim.
    """
    phrase = lookup_phrase(text)
    if phrase is None:
        raise ValueError(f"Unknown phrase {text!r}. See python3 dialogue.py --language.")
    return phrase
