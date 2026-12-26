"""Signed closure, residual proof supports and compatible editorial choices.

These functions accept finite experimental programs. They do not modify the
registered rules, grants or proofs. Negatively signed literals are atoms too.
"""

from dataclasses import dataclass
from itertools import chain, product
from types import MappingProxyType
from collections.abc import Mapping

from .corpus import RULES


def closure(grants, rules=RULES):
    """Least fixed point, including unconditional and cyclic rules."""
    known = set(grants)
    while True:
        before = len(known)
        for rule in rules.values():
            if known.issuperset(rule.premises):
                known.add(rule.conclusion)
        if len(known) == before:
            return frozenset(known)


@dataclass(frozen=True)
class RuleTest:
    """Each guard suffices. Otherwise the pool witnesses a failure of additivity."""

    guards: tuple
    absent: tuple
    counterexample: tuple | None


def audit(documents, rules=RULES):
    """Test preservation of all unions using only the singleton closures.

    Each document maps to its direct grants. The empty pool counts. For each
    unguarded rule, choose one supplier per premise avoiding the conclusion.
    A witness pool need not be minimal.
    """
    suppliers = {}
    for key, grants in documents.items():
        for literal in closure(grants, rules):
            suppliers.setdefault(literal, set()).add(key)
    results = {}
    for name, rule in rules.items():
        heads = suppliers.get(rule.conclusion, set())
        missing = tuple(p for p in rule.premises if p not in suppliers)
        guards = tuple(p for p in rule.premises if suppliers.get(p, set()) <= heads)
        pool = None
        if not guards:
            pool = tuple(dict.fromkeys(
                next(d for d in documents if d in suppliers[p] and d not in heads)
                for p in rule.premises
            ))
        results[name] = RuleTest(guards, missing, pool)
    return results


@dataclass(frozen=True)
class SignTest:
    """Two extremal evaluations and direct grants with the same supplier set."""

    common_proves: bool | None
    outside_proves: bool
    coordinates: frozenset

    @property
    def exact(self):
        return self.common_proves is not False and not self.outside_proves


def lattice_test(documents, query, rules=RULES):
    """Does closure commute at this sign with every union/intersection expression?

    The empty union is allowed. Intersections are nonempty. Without suppliers
    the common-grants test is vacuous and the query must stay absent globally.
    """
    yes, no = [], []
    for raw in documents.values():
        grants = frozenset(raw)
        (yes if query in closure(grants, rules) else no).append(grants)
    outside = frozenset().union(*no)
    creates = query in closure(outside, rules)
    if not yes:
        return SignTest(None, creates, frozenset())
    common = frozenset.intersection(*yes)
    return SignTest(query in closure(common, rules), creates, common - outside)


def intersection_failures(retained, rules=RULES):
    """Find rule bodies witnessing that closure loses information under this intersection.

    Every sign may be granted. For a failing body A and head p the presentations
    A and A ∪ {p} agree after closure but differ after restriction to retained.
    The converse uses induction on proofs (agda/Presentations.agda).
    For restricted direct inputs use supports(vocabulary, rules).intersection_failures(retained).
    """
    keep = frozenset(retained)
    return {name: rule for name, rule in rules.items()
            if rule.conclusion in keep
            and rule.conclusion not in closure(keep.intersection(rule.premises), rules)}


def minimal(family):
    """Keep the inclusion-minimal sets in a finite family."""
    kept = []
    for candidate in sorted(set(map(frozenset, family)), key=len):
        if not any(old <= candidate for old in kept):
            kept.append(candidate)
    return frozenset(kept)


@dataclass(frozen=True)
class Basis:
    vocabulary: frozenset
    requirements: Mapping

    def intersection_failures(self, retained):
        """Map each affected input sign to all minimal supports lost on intersection.

        An empty result means equal closures remain equal after intersecting
        any two records from this vocabulary with the same retained grants.
        Each returned support M for q witnesses failure via M and M ∪ {q}.
        Only eligible heads can be added directly in this construction.
        """
        keep = self.vocabulary.intersection(retained)
        failures = {}
        for q in keep:
            lost = frozenset(m for m in self.requirements[q] if not m <= keep)
            if lost:
                failures[q] = lost
        return failures

    def query_failures(self, retained, query):
        """Map minimal losing inputs to their greatest equal-closure partners.

        Compare one signed query after intersection with retained. Every
        subset of the vocabulary is admissible. The query need not be an
        eligible grant. An empty mapping means its presence is invariant.
        """
        keep = self.vocabulary.intersection(retained)
        direct = frozenset(m for m in self.requirements.get(query, ()) if m <= keep)

        def expansions(support):
            # Recover each retained premise from the original input. Pruning
            # supersets after each union also handles overlapping proofs.
            family = (frozenset(),)
            for p in support:
                family = minimal(a | b for a in family for b in self.requirements[p])
            return family

        recovered = minimal(chain.from_iterable(map(expansions, direct)))
        # A direct support is already minimal for query before intersection,
        # so no recovered support can be a proper subset of it.
        return {m: frozenset(p for p in self.vocabulary
                             if any(s <= m for s in self.requirements[p]))
                for m in recovered - direct}

    def admissible_query_failures(self, records, retained, query):
        """Return one (minimal loser, maximal winner) per split closure class.

        Only the supplied finite records are admissible, each a subset of
        this vocabulary. The signed query may lie outside it. An empty
        frozenset means its presence after intersection is invariant.
        """
        family = set(map(frozenset, records))
        if any(not r <= self.vocabulary for r in family):
            raise ValueError("Use only input grants of this basis")
        keep = self.vocabulary.intersection(retained)
        supports_q = [m for m in self.requirements.get(query, ()) if m <= keep]
        losers, winners = {}, {}
        # Increasing size makes the first loss minimal and last win maximal.
        # Break ties by sign name so the input order cannot select a witness.
        for record in sorted(family, key=lambda r: (len(r), sorted(r))):
            # C(record) intersected with the vocabulary determines C(record).
            key = frozenset(p for p in self.vocabulary
                            if any(m <= record for m in self.requirements[p]))
            if any(m <= record for m in supports_q):
                winners[key] = record
            else:
                losers.setdefault(key, record)
        return frozenset((losers[k], winners[k]) for k in losers.keys() & winners.keys())

    def report(self, grants, queries):
        """Canonical summary for a sequence of unsigned queries."""
        state = frozenset(grants)
        if not state <= self.vocabulary:
            raise ValueError("Use only input grants of this basis")
        return tuple((residual(self.requirements.get(q, ()), state),
                      residual(self.requirements.get("!" + q, ()), state)) for q in queries)


def supports(vocabulary, rules=RULES):
    """All minimal private grant sets for each reachable sign.

    Iterate to a fixed point. The upward closures only grow. There are
    finitely many subsets of the vocabulary, possibly exponentially many.
    """
    vocabulary = frozenset(vocabulary)
    result = {p: frozenset({frozenset({p})}) for p in vocabulary}
    while True:
        changed = False
        for rule in rules.values():
            if any(p not in result for p in rule.premises):
                continue
            head = rule.conclusion
            old = result.get(head, frozenset())
            choices = product(*(result[p] for p in rule.premises))
            new = minimal(chain(old, (frozenset().union(*xs) for xs in choices)))
            if new != old:
                result[head] = new
                changed = True
        if not changed:
            return Basis(vocabulary, MappingProxyType(result))


def residual(requirements, grants):
    """Minimal outstanding requests after the indicated private contributions."""
    given = frozenset(grants)
    return minimal(frozenset(s) - given for s in requirements)


def compatible(families):
    """Natural join of local alternative assignments on their shared variables.

    Each family is a collection of dictionaries. An absent variable imposes
    no constraint. Return distinct partial assignments as sets of key-value pairs.
    """
    choices = {frozenset()}
    for family in families:
        options = [dict(row) for row in family]
        combined = set()
        for choice in choices:
            current = dict(choice)
            for option in options:
                if all(current[k] == option[k] for k in current.keys() & option.keys()):
                    combined.add(frozenset((current | option).items()))
        choices = combined
        if not choices:
            break
    return frozenset(choices)


def obstruction(families):
    """One inclusion-minimal incompatible collection of named constraints, if any."""
    constraints = {k: tuple(rows) for k, rows in families.items()}
    if compatible(constraints.values()):
        return None
    for key in list(constraints):
        if not compatible(rows for k, rows in constraints.items() if k != key):
            del constraints[key]
    return tuple(constraints)
