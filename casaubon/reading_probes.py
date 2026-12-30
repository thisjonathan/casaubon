"""Find unregistered binary rules that single-document verdicts would miss."""
from dataclasses import dataclass
from itertools import chain, combinations

from .corpus import DOCS, RULES
from .rulecheck import dependencies, validate_rules
from .theory import audit, closure


@dataclass(frozen=True)
class Probe:
    premises: tuple[str, str]
    conclusion: str
    suppliers: tuple[frozenset, frozenset]
    already: frozenset

    @property
    def pattern(self):
        """Forget wording and premise order, retaining all three supplier sets."""
        return frozenset(self.suppliers), self.already

    @property
    def examples(self):
        left, right = self.suppliers
        return left & right

    @property
    def affected(self):
        left, right = self.suppliers
        return frozenset(frozenset((a, b)) for a in left - self.already
                         for b in right - self.already)

    @property
    def score(self):
        return len(self.examples), -len(self.affected)


def pooled_probes(documents, rules=RULES):
    """Yield acyclic proposals over reachable signs, without modifying the program.

    The baseline must preserve unions of individual closures. Then the first
    new firing in any pool needs two suppliers outside the conclusion set.
    """
    validate_rules(rules)
    grants = {key: frozenset(row) for key, row in documents.items()}
    if any(not test.guards for test in audit(grants, rules).values()):
        raise ValueError("The baseline must preserve unions of document closures.")
    known = {key: closure(row, rules) for key, row in grants.items()}
    signs = sorted(frozenset().union(*known.values()))
    suppliers = {p: frozenset(k for k, row in known.items() if p in row) for p in signs}
    ancestors = {p: frozenset(chain.from_iterable(dependencies(rules, p).layers))
                 for p in signs}
    for a, b in combinations(signs, 2):
        left, right = suppliers[a], suppliers[b]
        examples = left & right
        if not examples:
            continue
        cyclic = ancestors[a] | ancestors[b]
        for q, already in suppliers.items():
            if q in cyclic or not examples <= already:
                continue
            if left - already and right - already:
                yield Probe((a, b), q, (left, right), already)


def main():
    proposals = list(pooled_probes({key: doc.claims for key, doc in DOCS.items()}))
    print(len(proposals), "rules in", len({p.pattern for p in proposals}), "supplier patterns")
    if proposals:
        best = max(p.score for p in proposals)
        for p in proposals:
            if p.score == best:
                print(" & ".join(p.premises), "=>", p.conclusion)
                print("  Already together:", ", ".join(sorted(p.examples)))
                for pair in sorted(map(sorted, p.affected)):
                    print("  Changes:", " + ".join(pair))


if __name__ == "__main__":
    main()
