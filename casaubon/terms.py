"""Immutable ground syntax for dialogue input. Certificates parse independently."""
from dataclasses import dataclass, field
import re
from types import MappingProxyType

from .corpus import PREDS, SORTS


class SortError(ValueError):
    pass


TERM_SORT = MappingProxyType({name: sort for sort, names in SORTS.items() for name in names})


@dataclass(frozen=True)
class Term:
    name: str
    sort: str = field(init=False)

    def __post_init__(self):
        if not isinstance(self.name, str) or self.name not in TERM_SORT:
            raise SortError(f"Unknown term {self.name!r}.")
        object.__setattr__(self, "sort", TERM_SORT[self.name])

    def __str__(self):
        return self.name


def _domain(head, args):
    if not isinstance(head, str) or head not in PREDS:
        raise SortError(f"Unknown predicate {head}. See --language.")
    domain = PREDS[head]
    if len(args) != len(domain):
        message = f"{head} expects ({', '.join(domain)}), got {len(args)} arguments."
        if len(args) > len(domain):
            message += f" Unexpected argument {len(domain) + 1}: {args[len(domain)]}."
        else:
            message += f" Missing argument {len(args) + 1} of sort {domain[len(args)]}."
        raise SortError(message)
    return domain


@dataclass(frozen=True)
class Atom:
    head: str
    args: tuple[Term, ...] = ()

    def __post_init__(self):
        if not isinstance(self.args, tuple):
            raise SortError("Expected a tuple of ground terms.")
        domain = _domain(self.head, self.args)
        for i, (term, expected) in enumerate(zip(self.args, domain), 1):
            if not isinstance(term, Term) or term.sort != expected:
                actual = term.sort if isinstance(term, Term) else "expected a Term"
                raise SortError(f"{self.head} argument {i} needs {expected}, got {term} ({actual}).")

    def __str__(self):
        return self.head + ("(" + ",".join(map(str, self.args)) + ")" if self.args else "")


@dataclass(frozen=True)
class SignedClaim:
    atom: Atom
    denied: bool = False

    def __post_init__(self):
        if not isinstance(self.atom, Atom) or not isinstance(self.denied, bool):
            raise SortError("Expected an atom and a boolean denial flag.")

    def __str__(self):
        return ("!" if self.denied else "") + str(self.atom)


def parse_claim(text: str) -> SignedClaim:
    match = re.fullmatch(r"(!?)([a-z][a-z0-9]*)(?:\(([^()]*)\))?", text.strip())
    if not match:
        raise SortError("Expected a predicate with typed arguments, or a registered phrase.")
    sign, head, raw = match.groups()
    names = [name.strip() for name in raw.split(",")] if raw else []
    domain = _domain(head, names)
    terms = []
    for i, (name, expected) in enumerate(zip(names, domain), 1):
        try:
            terms.append(Term(name))
        except SortError as error:
            raise SortError(f"{head} argument {i} needs {expected}, got {name} (unknown term).") from error
    return SignedClaim(Atom(head, tuple(terms)), denied=bool(sign))


def require_canonical(text: str) -> None:
    """Check a literal used as a shared closure and certificate key."""
    if not isinstance(text, str):
        raise SortError(f"Expected a signed literal string, got {text!r}.")
    canonical = str(parse_claim(text.lower()))
    if text != canonical:
        raise SortError(f"Noncanonical literal {text!r}. Use {canonical!r}.")
