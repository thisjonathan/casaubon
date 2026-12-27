"""Measure rule omissions in one hypothetical pool of grants."""

from collections.abc import Mapping
from itertools import combinations, islice
from math import comb

from .corpus import DOCS, RULES
from .dialogue import status
from .provenance import build_graph
from .standpoints import grounds
from .theory import minimal


def _selection(values, registry, kind):
    message = f"Give a collection of {kind} keys."
    if isinstance(values, str):
        raise ValueError(message)
    try:
        iterator = iter(values)
    except TypeError as error:
        raise ValueError(message) from error
    keys = set()
    for key in iterator:
        if not isinstance(key, str) or key not in registry:
            raise ValueError(f"Unknown {kind} {key!r}.")
        keys.add(key)
    return sorted(keys)


def minimal_rule_cuts(*, grants, rules, claim):
    """All inclusion-minimal withdrawals losing one signed claim on fixed grants.

    Unselected rules stay enabled. Return None for an absent baseline sign,
    an empty frozenset for an uncuttable sign, otherwise frozensets of labels.
    Like grounds, this exact calculation can take exponential space.
    """
    routes = grounds(grants, _selection(rules, RULES, "rule"), claim)
    if not routes:
        return None
    # Fixing the grants can make formerly incomparable routes redundant.
    permissions = minimal(route.accepts for route in routes)
    cuts = frozenset({frozenset()})
    for required in sorted(permissions, key=lambda s: (len(s), sorted(s))):
        # Meet this route too. Supersets stay redundant under later unions.
        cuts = minimal(cut | {rule} for cut in cuts for rule in required)
    return cuts


def _without(graph, omitted):
    # Removing a rule cannot enable any new step. The baseline graph already
    # contains all candidates, with each premise before every use of it.
    surviving = {}
    changes = {}
    for claim, steps in graph.items():
        remaining = []
        removed = []
        affected = False
        for step in steps:
            premises = step.get("premises", ())
            if step.get("rule") in omitted or not all(p in surviving for p in premises):
                removed.append(step["rule"])
            else:
                remaining.append(step)
                # A last step can survive with fewer proofs of a premise.
                if any(p in changes for p in premises):
                    affected = True
        if remaining:
            surviving[claim] = remaining
        if removed or affected:
            changes[claim] = dict(removed=removed, remaining=remaining)

    # Wait for both signs before computing verdicts, always oriented to +P.
    for claim, change in changes.items():
        atom = claim.removeprefix("!")
        change.update(before=status(graph, atom), after=status(surviving, atom))
    return dict(lost=sorted(graph.keys() - surviving.keys()), changes=changes)


def _inputs(docs, rules, max_checks, local):
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    documents = _selection(docs, DOCS, "document")
    labels = _selection(rules, RULES, "rule")
    if local is not None and not isinstance(local, Mapping):
        raise ValueError("Give a mapping from signed literals to local origins.")
    return documents, labels, build_graph(documents, local=local)


def analyze(*, docs, rules, max_checks, local=None):
    """Return all signed proof changes for a lexical prefix of selected rules.

    Pool documents and optional local origins as in build_graph.
    Each distinct omission costs one check, even
    when inactive. The full baseline is outside the nonnegative trial budget.
    """
    documents, labels, baseline = _inputs(docs, rules, max_checks, local)
    trials = {label: _without(baseline, (label,)) for label in labels[:max_checks]}
    return dict(documents=documents, rules=labels, baseline=baseline, trials=trials,
                max_checks=max_checks, checked=len(trials), truncated=len(trials) < len(labels))


def _required_rules(graph):
    """Find rules common to every proof of each literal, premises first."""
    required = {}
    for claim, steps in graph.items():
        routes = []
        for step in steps:
            # Losing any required premise disables this route. A direct
            # grant needs no rules and survives every omission.
            needs = set()
            if "rule" in step:
                needs.add(step["rule"])
                for premise in step["premises"]:
                    needs.update(required[premise])
            routes.append(needs)
        required[claim] = set.intersection(*routes)
    return required


def analyze_pairs(*, docs, rules, max_checks, local=None):
    """Withhold up to max_checks distinct unordered pairs in lexical order.

    Pool documents and optional local origins as in build_graph.
    Each trial lists all signed losses and the joint_only subset that
    survives either individual omission. No single trials are charged or run.
    """
    documents, labels, baseline = _inputs(docs, rules, max_checks, local)
    total = comb(len(labels), 2)
    required = _required_rules(baseline) if total and max_checks else {}
    trials = []
    for pair in islice(combinations(labels, 2), min(max_checks, total)):
        trial = _without(baseline, pair)
        joint_only = [p for p in trial["lost"] if required[p].isdisjoint(pair)]
        trials.append(dict(pair=list(pair), joint_only=joint_only, **trial))
    return dict(documents=documents, rules=labels, baseline=baseline, trials=trials,
                max_checks=max_checks, checked=len(trials), truncated=len(trials) < total)
