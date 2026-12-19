"""Check ground dependencies without importing the corpus or either engine."""
from graphlib import CycleError, TopologicalSorter
from itertools import pairwise
import re


def validate_rules(rules) -> tuple[str, ...]:
    """Return signed literals in prerequisite order, or raise ValueError.

    Accept a mapping of identifiers to Rule-like records. Literal strings are
    opaque here so temporary graphs need no entry in the corpus vocabulary.
    """
    for label in rules:
        if not isinstance(label, str) or not re.fullmatch(r"[A-Za-z0-9]+", label):
            raise ValueError(f"invalid rule identifier {label!r}")

    edges = {}
    for label in sorted(rules):
        rule = rules[label]
        premises = getattr(rule, "premises", None)
        if not isinstance(premises, (tuple, list)) or not premises:
            raise ValueError(f"rule {label} needs a nonempty list or tuple of premises")
        conclusion = getattr(rule, "conclusion", None)
        if not isinstance(conclusion, str) or not conclusion.strip():
            raise ValueError(f"rule {label} needs a conclusion")
        reason = getattr(rule, "reason", None)
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"rule {label} needs a nonempty reason")
        seen = set()
        for premise in premises:
            if not isinstance(premise, str) or not premise.strip():
                raise ValueError(f"rule {label} has an invalid premise")
            if premise in seen:
                raise ValueError(f"rule {label} has duplicate premise {premise!r}")
            seen.add(premise)
            # Parallel edges need only one witness. Keep the first label.
            edges.setdefault((premise, conclusion), label)

    graph = TopologicalSorter()
    for premise, conclusion in sorted(edges):
        graph.add(conclusion, premise)
    try:
        return tuple(graph.static_order())
    except CycleError as error:
        cycle = error.args[1]
        path = "".join(f" -[{edges[a, b]}]-> {b}" for a, b in pairwise(cycle))
        raise ValueError(f"rule cycle: {cycle[0]}{path}") from None
