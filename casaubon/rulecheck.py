"""Check ground dependencies without importing the corpus or either engine."""
from collections.abc import Mapping
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from itertools import pairwise
import re


def validate_rules(rules) -> tuple[str, ...]:
    """Return signed literals in prerequisite order, or raise ValueError.

    Accept a mapping of identifiers to Rule-like records. Literal strings are
    opaque here so temporary graphs need no entry in the corpus vocabulary.
    """
    if not isinstance(rules, Mapping):
        raise ValueError("rules must be a mapping")

    # Compare diagnostic text because invalid keys can have unrelated types.
    invalid = (repr(label) for label in rules
               if not isinstance(label, str) or not re.fullmatch(r"[A-Za-z0-9]+", label))
    if (identifier := min(invalid, default=None)) is not None:
        raise ValueError(f"invalid rule identifier {identifier}")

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
        duplicates = set()
        for premise in premises:
            if not isinstance(premise, str) or not premise.strip():
                raise ValueError(f"rule {label} has an invalid premise")
            if premise in seen:
                duplicates.add(premise)
            seen.add(premise)
            # Parallel edges need only one witness. Keep the first label.
            edges.setdefault((premise, conclusion), label)
        if duplicates:
            raise ValueError(f"rule {label} has duplicate premise {min(duplicates)!r}")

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


@dataclass
class RuleAudit:
    """Shared bodies and replayable rule labels for each independent trial."""

    duplicate_bodies: dict[tuple[str, ...], tuple[str, ...]]
    redundant_premises: dict[tuple[str, str], tuple[str, ...]]
    alternatives: dict[str, tuple[str, ...]]


def diagnose_rules(rules) -> RuleAudit:
    """Audit a validated DAG without changing rules or selecting documents.

    Group equal sets of signed premises across labels. With each label disabled,
    try deriving its conclusion from its body, then each premise from the rest.
    Each success records one prerequisite-first sequence of other labels.
    """
    order = validate_rules(rules)
    incoming = {literal: [] for literal in order}
    groups = {}
    labels = sorted(rules)
    for label in labels:
        rule = rules[label]
        incoming[rule.conclusion].append(label)
        groups.setdefault(tuple(sorted(rule.premises)), []).append(label)

    def witness(goal, seeds, excluded):
        if not seeds or not any(k != excluded for k in incoming[goal]):
            return ()
        known = set(seeds)
        chosen = {}
        # All possible prerequisites have been settled at each step.
        for literal, choices in incoming.items():
            if literal in known:
                continue
            for key in choices:
                if key != excluded and known.issuperset(rules[key].premises):
                    known.add(literal)
                    chosen[literal] = key
                    break
            if literal == goal:
                break
        # Keep just the ancestors of the goal, once per derived literal.
        needed = {goal}
        steps = []
        for literal, key in reversed(chosen.items()):
            if literal in needed:
                steps.append(key)
                needed.update(rules[key].premises)
        return tuple(reversed(steps))

    duplicates = {body: tuple(keys) for body, keys in groups.items() if len(keys) > 1}
    redundant = {}
    alternatives = {}
    for label in labels:
        rule = rules[label]
        body = set(rule.premises)
        if path := witness(rule.conclusion, body, label):
            alternatives[label] = path
        for premise in rule.premises:
            if incoming[premise] and (path := witness(premise, body - {premise}, label)):
                redundant[label, premise] = path
    return RuleAudit(duplicates, redundant, alternatives)
