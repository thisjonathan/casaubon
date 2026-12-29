"""Verdicts under alternative grant assignments and distinctions made by documents."""

from collections.abc import Mapping
from dataclasses import dataclass
from itertools import combinations
from types import MappingProxyType

from . import agreement, dialogue, theory
from .language import parse_phrase
from .terms import require_canonical


def _close(grants, label):
    if isinstance(grants, (str, bytes)):
        raise TypeError("Expected a collection of signed grants.")
    return dialogue.close(local=dict.fromkeys(grants, label))


@dataclass(frozen=True)
class Assessment:
    """One verdict per named mapping. Both signs count as evidence independently."""

    verdicts: Mapping[str, str]

    @property
    def attainable(self):
        return frozenset(self.verdicts.values())

    @property
    def supporters(self):
        return frozenset(k for k, v in self.verdicts.items() if v in ("supported", "both"))

    @property
    def opponents(self):
        return frozenset(k for k, v in self.verdicts.items() if v in ("opposed", "both"))

    @property
    def robust(self):
        return len(self.supporters) == len(self.verdicts)

    @property
    def possible(self):
        return bool(self.supporters)

    @property
    def contested(self):
        # A clash in a single mapping need not mean two editors disagree.
        return any(a != b for a in self.supporters for b in self.opponents)

    @property
    def underdetermined(self):
        return self.attainable == {"open"}


def assess(literal, mappings):
    """Compare a nonempty family of complete assignments without pooling their grants."""
    require_canonical(literal)
    if not isinstance(mappings, Mapping) or not mappings:
        raise ValueError("Supply at least one named mapping.")
    verdicts = {}
    for name, grants in mappings.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each mapping needs a nonempty name.")
        verdicts[name] = dialogue.status(_close(grants, name), literal)
    return Assessment(MappingProxyType(verdicts))


def preserving_rows(literal, alternatives):
    """Local choices preserving each registered source's full verdict.

    Supply a family of complete named mappings per document, as for assess.
    Each document has its own column, even when choice names coincide.
    Pass the returned families to theory.compatible or theory.obstruction
    alongside any editorial constraints on those columns.
    """
    require_canonical(literal)
    if not isinstance(alternatives, Mapping) or not alternatives.keys() <= dialogue.DOCS.keys():
        raise ValueError("Expected alternatives keyed by registered document.")
    rows = {}
    for key, mappings in alternatives.items():
        target = dialogue.status(dialogue.close((key,)), literal)
        verdicts = assess(literal, mappings).verdicts
        rows[key] = tuple({key: name} for name, verdict in verdicts.items() if verdict == target)
    return rows


def _records(replacements):
    if replacements is None:
        replacements = {}
    if not isinstance(replacements, Mapping) or not replacements.keys() <= dialogue.DOCS.keys():
        raise ValueError("Expected replacements keyed by registered document.")
    for key, doc in dialogue.DOCS.items():
        yield key, replacements.get(key, doc.claims)


@dataclass(frozen=True)
class AgreementLayers:
    """Maximal groups of documents, suitable for agreement.triangle_class."""

    grounds: tuple[tuple[str, ...], ...]
    conclusions: tuple[tuple[str, ...], ...]


def agreement_layers(literals, *, replacements=None):
    """Compare common proofs with common conclusions under the registered rules.

    Each group must share one of the requested signed literals. For grounds
    it must also share a single support for that literal. Call with one sign
    at a time to retain the labels. Replacements are complete direct records
    as in distinctions, with unmentioned documents left intact.
    """
    if isinstance(literals, (str, bytes)):
        raise TypeError("Expected a collection of signed literals.")
    questions = tuple(literals)
    for sign in questions:
        require_canonical(sign)
    records = {}
    for key, grants in _records(replacements):
        if isinstance(grants, (str, bytes)):
            raise TypeError("Expected a collection of signed grants.")
        records[key] = frozenset(grants)
    vocabulary = frozenset().union(*records.values())
    for sign in vocabulary:
        require_canonical(sign)
    requirements = theory.supports(vocabulary).requirements
    grounds, conclusions = [], []
    for sign in questions:
        witnesses = set()
        for support in requirements.get(sign, ()):
            group = {key for key, grants in records.items() if support <= grants}
            grounds.append(group)
            witnesses.update(group)
        conclusions.append(witnesses)
    return AgreementLayers(agreement.maximal(grounds), agreement.maximal(conclusions))


def distinctions(*, replacements=None, coordinate="full"):
    """Pairs separated within each phrase, one set per document.

    A replacement supplies the entire set of direct grants of that fragment.
    An empty replacement silences the fragment. No document is pooled with another.
    """
    projections = {
        "full": lambda v: v,
        "positive": lambda v: v in ("supported", "both"),
        "negative": lambda v: v in ("opposed", "both"),
    }
    if coordinate not in projections:
        raise ValueError("Use full, positive or negative.")
    project = projections[coordinate]
    readings = {p: parse_phrase(p).readings for p in dialogue.PHRASES}
    result = {}
    for key, grants in _records(replacements):
        known = _close(grants, key)
        separated = set()
        for phrase, senses in readings.items():
            values = {r: project(dialogue.status(known, str(s))) for r, s in senses.items()}
            separated.update((phrase, a, b) for a, b in combinations(values, 2)
                             if values[a] != values[b])
        result[key] = frozenset(separated)
    return result


def realizations(rows, *, max_states=4096):
    """One shortest realizing subcorpus per separation set, including the empty set.

    After each document keep the shortest prefix for each union. Longer prefixes
    with the same union cannot improve any extension by the remaining documents.
    Fail on overflow so that a partial family cannot be mistaken for a lattice.
    """
    if type(max_states) is not int or max_states < 1:
        raise ValueError("max_states must be a positive integer.")
    best = {frozenset(): ()}
    for doc, row in rows.items():
        row = frozenset(row)
        for state, group in list(best.items()):
            union = state | row
            if union not in best:
                if len(best) >= max_states:
                    raise ValueError("Distinct unions exceed max_states.")
            elif len(best[union]) <= len(group) + 1:
                continue
            best[union] = (*group, doc)
    return best


def meet(rows, left, right):
    """Greatest realizable subset of the common distinctions, ordered by inclusion."""
    common = left & right
    return frozenset().union(*(row for row in rows.values() if row <= common))
