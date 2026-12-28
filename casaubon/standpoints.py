"""Bounded comparisons between readers of a shared, typed rule vocabulary.

Acceptance is stipulated for an experiment. It never enters the documents,
the dialogue parser or the Agda certificates for the editor's calculus.
"""
from collections.abc import Iterable
from dataclasses import dataclass

from . import dialogue, theory
from .corpus import RULES, Rule
from .terms import require_canonical


def _names(names):
    names = frozenset(names)
    unknown = names.difference(RULES)
    if unknown:
        raise ValueError(f"Unknown inference rules: {sorted(unknown)}")
    return names


@dataclass(frozen=True)
class Reader:
    grants: frozenset[str]
    accepts: frozenset[str]

    def __post_init__(self):
        object.__setattr__(self, "grants", frozenset(self.grants))
        object.__setattr__(self, "accepts", _names(self.accepts))
        for sign in self.grants:
            require_canonical(sign)

    def common(self, other):
        """Only direct premises and named rules accepted by both readers."""
        return Reader(self.grants & other.grants, self.accepts & other.accepts)

    def closure(self):
        rules = {k: r for k, r in RULES.items() if k in self.accepts}
        return theory.closure(self.grants, rules)


def compare(left, right, claim):
    """Separate the editor's judgment on common grants from each reader's own."""
    shared = left.common(right)
    return {name: dialogue.status(reader.closure(), claim) for name, reader in (
        ("editor", Reader(shared.grants, RULES)), ("left", left),
        ("right", right), ("shared", shared)
    )}


def grounds(grants, disputed, claim):
    """Minimal joint requirements on direct grants and rule permissions.

    The auxiliary strings live outside the signed language. A rule can
    consume them but never produces them. The public result separates the
    two kinds of input, even for a proof that uses several disputed rules.
    """
    require_canonical(claim)
    inputs = Reader(grants, disputed)
    tokens = {name: "accept:" + name for name in inputs.accepts}
    rules = {name: Rule((*rule.premises, tokens[name]), rule.conclusion, rule.reason)
             if name in tokens else rule for name, rule in RULES.items()}
    basis = theory.supports(inputs.grants.union(tokens.values()), rules)
    return frozenset(Reader(s & inputs.grants, (k for k, v in tokens.items() if v in s))
                     for s in basis.requirements.get(claim, ()))


def ground_gaps(left: Reader, right: Reader, claim: str) -> dict[Reader, tuple[Reader, Reader]]:
    """Map each minimal ground to the inputs missing on the left and right.

    Search the union of direct grants with every rule permission explicit,
    including rules neither reader accepts. A ground is shared exactly when
    both differences are empty. Differences are per ground, not minimized
    across alternative proofs. Only the requested sign is examined.
    """
    def missing(route, reader):
        return Reader(route.grants - reader.grants, route.accepts - reader.accepts)

    routes = grounds(left.grants | right.grants, RULES, claim)
    return {route: (missing(route, left), missing(route, right))
            for route in sorted(routes, key=lambda r: (sorted(r.grants), sorted(r.accepts)))}


def rule_repairs(left: Reader, right: Reader, claim: str) -> frozenset[
        tuple[frozenset[str], frozenset[str]]]:
    """Minimal extra rule names (left, right) for a shared proof of one sign.

    Grants stay fixed. No pairs means impossible, a pair of empty sets
    means already shared. The opposite sign is independent.
    """
    shared = left.common(right)
    routes = grounds(shared.grants, RULES.keys() - shared.accepts, claim)
    # Once grants are fixed, different routes can require nested permissions.
    # Each disputed name is missing on at least one side, so splitting these
    # sets by reader preserves and reflects inclusion.
    needs = theory.minimal(route.accepts for route in routes)
    return frozenset((names - left.accepts, names - right.accepts) for names in needs)


@dataclass(frozen=True)
class JointGaps:
    additions: frozenset[tuple[Reader, Reader]]
    checked: int
    truncated: bool


def joint_ground_gaps(left: Reader, right: Reader, claims: Iterable[str], *,
                      max_checks: int = 4096) -> JointGaps:
    """Minimal additions (left, right) for shared proofs of all given signs.

    Count pairwise unions, excluding the individual ground_gaps searches.
    Stop before a sign whose full round would exceed the budget and return
    no provisional answers. On completion, no alternatives means impossible
    in this vocabulary, and one empty pair means nothing more is needed.
    """
    if type(max_checks) is not int or max_checks < 0:
        raise ValueError("max_checks must be a nonnegative integer.")
    targets = set(claims)
    for sign in targets:
        require_canonical(sign)

    # Tag inputs so ordinary set inclusion tests all four coordinates.
    def tagged(pair):
        return frozenset((side, kind, value)
                         for side, reader in enumerate(pair)
                         for kind, values in (("grant", reader.grants), ("rule", reader.accepts))
                         for value in values)

    def additions(request, side):
        return Reader({v for i, k, v in request if i == side and k == "grant"},
                      {v for i, k, v in request if i == side and k == "rule"})

    frontier = frozenset({frozenset()})
    checked = 0
    for sign in sorted(targets):
        gaps = ground_gaps(left, right, sign)
        if not gaps:
            return JointGaps(frozenset(), checked, False)
        checks = len(frontier) * len(gaps)
        if checked + checks > max_checks:
            return JointGaps(frozenset(), checked, True)
        # A discarded superset stays redundant after every later union.
        requests = [tagged(pair) for pair in gaps.values()]
        frontier = theory.minimal(old | new for old in frontier for new in requests)
        checked += checks
    pairs = frozenset((additions(s, 0), additions(s, 1)) for s in frontier)
    return JointGaps(pairs, checked, False)
