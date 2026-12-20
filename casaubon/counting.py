"""Finite counts relative to a bearer domain, a respect and an identity criterion.

The partitions here are proposed interpretations. They never silently create
count(Axis,Number) grants in the dialogue engine.
"""

from dataclasses import dataclass

from .terms import Term


@dataclass(frozen=True)
class CountFrame:
    """The eligible bearers are the specified extension of the counting predicate."""

    axis: Term
    subject: Term
    respect: str
    bearers: frozenset[Term]

    def __post_init__(self):
        if not isinstance(self.axis, Term) or self.axis.sort != "Axis":
            raise ValueError("Expected a counting axis")
        if not isinstance(self.subject, Term) or self.subject.sort != "Person":
            raise ValueError("Expected the person relative to whom the count is made")
        if not isinstance(self.respect, str) or not self.respect.strip():
            raise ValueError("State the respect in which the bearers are counted")
        domain = frozenset(self.bearers)
        if any(not isinstance(term, Term) for term in domain) or len({x.sort for x in domain}) > 1:
            raise ValueError("Bearers must be terms of one sort")
        object.__setattr__(self, "bearers", domain)


@dataclass(frozen=True)
class Count:
    """A partition presents the equivalence relation extensionally on this frame."""

    frame: CountFrame
    classes: frozenset[frozenset[Term]]

    def __post_init__(self):
        if not isinstance(self.frame, CountFrame):
            raise ValueError("Expected a CountFrame")
        groups = frozenset(frozenset(group) for group in self.classes)
        seen = set()
        for group in groups:
            if not group or seen.intersection(group):
                raise ValueError("Classes must be nonempty and disjoint")
            seen.update(group)
        if seen != self.frame.bearers:
            raise ValueError("Classes must cover precisely the eligible bearers")
        object.__setattr__(self, "classes", groups)

    @property
    def number(self):
        return len(self.classes)

    def certifies(self, representatives):
        """Check eligibility, pairwise distinction and coverage, even for zero."""
        reps = tuple(representatives)
        return (len(reps) == self.number
                and all(sum(x in group for x in reps) == 1 for group in self.classes))

    def refines(self, other):
        if self.frame != other.frame:
            raise ValueError("Counts use different frames")
        return all(any(block <= target for target in other.classes) for block in self.classes)
