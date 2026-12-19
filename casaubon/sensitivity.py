"""Measure single-rule omissions in one hypothetical pool of source grants."""

from .corpus import DOCS, RULES
from .dialogue import status
from .provenance import build_graph


def _selection(values, registry, kind):
    if isinstance(values, str):
        raise ValueError(f"Give a collection of {kind} keys.")
    keys = set()
    for key in values:
        if not isinstance(key, str) or key not in registry:
            raise ValueError(f"Unknown {kind} {key!r}.")
        keys.add(key)
    return sorted(keys)


def _without(graph, label):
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
            if step.get("rule") == label or not all(p in surviving for p in premises):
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


def analyze(*, docs, rules, max_checks):
    """Return all signed proof changes for a lexical prefix of selected rules.

    Pool the documents once. Each distinct omission costs one check, even
    when inactive. The full baseline is outside the nonnegative trial budget.
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    documents = _selection(docs, DOCS, "document")
    labels = _selection(rules, RULES, "rule")
    baseline = build_graph(documents)
    trials = {label: _without(baseline, label) for label in labels[:max_checks]}
    return dict(documents=documents, rules=labels, baseline=baseline, trials=trials,
                max_checks=max_checks, checked=len(trials), truncated=len(trials) < len(labels))
