"""Check ground dependencies without importing the corpus or either engine."""
from dataclasses import dataclass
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


@dataclass
class RuleGraph:
    """Reachable conclusion → rule label → premises, and prerequisite layers."""

    routes: dict[str, dict[str, tuple[str, ...]]]
    layers: tuple[tuple[str, ...], ...]

    @property
    def leaves(self) -> tuple[str, ...]:
        """All literals with no incoming rule across the alternative routes."""
        return self.layers[0]


def dependencies(rules, query: str) -> RuleGraph:
    """Validate the whole DAG, then trace one exact signed literal backwards.

    A layer is the longest distance from a leaf across all alternatives.
    No grants are considered and no proof trees are expanded.
    """
    order = validate_rules(rules)
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a nonblank literal")

    incoming = {}
    for label in sorted(rules):
        rule = rules[label]
        incoming.setdefault(rule.conclusion, {})[label] = tuple(rule.premises)
    if query not in incoming:
        return RuleGraph({}, ((query,),))

    # Each conclusion is visited before any of its shared prerequisites.
    needed = {query}
    for literal in reversed(order):
        if literal in needed:
            for premises in incoming.get(literal, {}).values():
                needed.update(premises)

    depths = {}
    buckets = []
    for literal in order:
        if literal not in needed:
            continue
        choices = incoming.get(literal, {})
        depth = 1 + max((depths[p] for ps in choices.values() for p in ps), default=-1)
        depths[literal] = depth
        if depth == len(buckets):
            buckets.append([])
        buckets[depth].append(literal)

    layers = tuple(tuple(sorted(group)) for group in buckets)
    routes = {q: incoming[q] for layer in layers[1:] for q in layer}
    return RuleGraph(routes, layers)
