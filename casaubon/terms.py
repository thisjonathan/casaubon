"""Immutable ground syntax for dialogue input. Certificates parse independently."""
from collections.abc import Collection, Iterator, Mapping
from dataclasses import dataclass, field
from itertools import product
from math import prod
import re
from types import MappingProxyType
from typing import NamedTuple

from .corpus import PREDS, SORTS


class Suggestions(NamedTuple):
    names: tuple[str, ...]
    truncated: bool


def _distance(value, name):
    """Levenshtein distance, keeping one row per prefix of value."""
    previous = list(range(len(name) + 1))
    for i, char in enumerate(value, 1):
        row = [i]
        for j, other in enumerate(name, 1):
            row.append(min(previous[j] + 1, row[-1] + 1,
                           previous[j - 1] + (char != other)))
        previous = row
    return previous[-1]


class SortError(ValueError):
    """A readable diagnostic with optional details for programmatic use."""

    def __init__(self, message, *, code=None, head=None, position=None,
                 expected=None, actual=None, value=None):
        super().__init__(message)
        self.code = code
        self.head = head
        self.position = position
        self.expected = expected
        self.actual = actual
        self.value = value

    def diagnostic(self) -> str:
        r"""Show the message on one line with Python escapes for nonprinting characters.

        Backslashes are escaped too, so literal escape sequences stay distinct.
        An empty string at an argument position gets an explicit marker. Only
        the parsed value survives trimming. This view leaves str(error) and
        dialogue output unchanged.

            from casaubon.terms import SortError, parse_claim

            try:
                parse_claim("god(wor\u200bd)")
            except SortError as error:
                print(error.diagnostic())
        """
        message = str(self)
        if self.position is not None and type(self.value) is str and self.value == "":
            message += " [empty argument: '']"
        if message.isprintable() and "\\" not in message:
            return message
        return repr(message)[1:-1]

    def suggestions(self, *, limit: int = 3) -> Suggestions:
        """List close predicate or sort-compatible argument spellings without retrying."""
        if type(limit) is not int or limit < 0:
            raise ValueError("limit must be a nonnegative integer.")
        if not issubclass(type(self.value), str) or not self.value:
            return Suggestions((), False)
        if self.code == "unknown_predicate":
            candidates = PREDS
        elif self.code == "unknown_term" and self.position is not None:
            candidates = {name for name in SORTS.get(self.expected, ())
                          if issubclass(type(name), str) and TERM_SORT.get(name) == self.expected}
        else:
            return Suggestions((), False)

        matches = []
        for name in candidates:
            # Bound the distance calculation by vocabulary length even for huge inputs.
            if abs(len(self.value) - len(name)) <= 2:
                distance = _distance(self.value, name)
                if 0 < distance <= 2:
                    matches.append((distance, name))
        matches.sort()
        return Suggestions(tuple(name for _, name in matches[:limit]), len(matches) > limit)


def _display(value, render=str):
    # Even a built-in integer can exceed Python's decimal conversion limit.
    try:
        return str.__str__(render(value))
    except Exception:
        return "<unprintable>"


def _check_string(text):
    if not issubclass(type(text), str):
        raise SortError(f"Expected a signed literal string, got {_display(text, repr)}.",
                        code="non_string", expected="str", actual=type(text).__name__, value=text)


TERM_SORT = MappingProxyType({name: sort for sort, names in SORTS.items() for name in names})


@dataclass(frozen=True)
class Term:
    name: str
    sort: str = field(init=False)

    def __post_init__(self):
        is_string = issubclass(type(self.name), str)
        if not is_string or self.name not in TERM_SORT:
            raise SortError(f"Unknown term {_display(self.name, repr)}.", code="unknown_term",
                            expected=None if is_string else "str",
                            actual=None if is_string else type(self.name).__name__, value=self.name)
        object.__setattr__(self, "sort", TERM_SORT[self.name])

    def __str__(self):
        return self.name


def _signature(head):
    is_string = issubclass(type(head), str)
    if not is_string or head not in PREDS:
        raise SortError(f"Unknown predicate {_display(head)}. See --language.",
                        code="unknown_predicate", head=head, value=head,
                        expected=None if is_string else "str",
                        actual=None if is_string else type(head).__name__)
    return PREDS[head]


def _domain(head, args):
    domain = _signature(head)
    if len(args) != len(domain):
        position = min(len(domain), len(args)) + 1
        message = f"{_display(head)} expects ({', '.join(domain)}), got {len(args)} arguments."
        if len(args) > len(domain):
            value = args[len(domain)]
            message += f" Unexpected argument {position}: {_display(value)}."
        else:
            value = None
            message += f" Missing argument {position} of sort {domain[len(args)]}."
        raise SortError(message, code="arity", head=head, position=position,
                        expected=len(domain), actual=len(args), value=value)
    return domain


def _check_argument(head, position, expected, value, *, parsed=False):
    if parsed and not issubclass(type(value), str):
        raise SortError(f"{head} argument {position} needs a term name.",
                        code="unknown_term", head=head, position=position,
                        expected="str", actual=type(value).__name__, value=value)
    if not parsed and not issubclass(type(value), Term):
        actual = type(value).__name__
        detail = "expected a Term"
        code = "not_term"
    else:
        actual = TERM_SORT.get(value) if parsed else value.sort
        if actual == expected:
            return
        detail = "unknown term" if actual is None else _display(actual)
        code = "unknown_term" if actual is None else "wrong_sort"
    raise SortError(f"{_display(head)} argument {position} needs {expected}, "
                    f"got {_display(value)} ({detail}).",
                    code=code, head=head, position=position, expected=expected,
                    actual=actual, value=value)


@dataclass(frozen=True)
class Atom:
    head: str
    args: tuple[Term, ...] = ()

    def __post_init__(self):
        if not issubclass(type(self.args), tuple):
            raise SortError("Expected a tuple of ground terms.", code="not_tuple", head=self.head,
                            expected="tuple", actual=type(self.args).__name__, value=self.args)
        domain = _domain(self.head, self.args)
        for i, (term, expected) in enumerate(zip(self.args, domain), 1):
            _check_argument(self.head, i, expected, term)

    def __str__(self):
        return self.head + ("(" + ",".join(map(str, self.args)) + ")" if self.args else "")


@dataclass(frozen=True)
class SignedClaim:
    atom: Atom
    denied: bool = False

    def __post_init__(self):
        message = "Expected an atom and a boolean denial flag."
        if not issubclass(type(self.atom), Atom):
            raise SortError(message, code="not_atom", expected="Atom",
                            actual=type(self.atom).__name__, value=self.atom)
        if type(self.denied) is not bool:
            raise SortError(message, code="not_bool", head=self.atom.head, expected="bool",
                            actual=type(self.denied).__name__, value=self.denied)

    def __str__(self):
        return ("!" if self.denied else "") + str(self.atom)


class GroundAtoms:
    """A repeatable, bounded prefix of one predicate's ground questions.

    Bind one-based positions to names. Omit signs for Atom values or select
    SignedClaim.denied flags. The limit counts individual output values.
    SORTS selections must be finite and reusable. Iterators and wrappers
    that return the same iterator twice raise ValueError before consumption.
    """

    def __init__(self, head: str, *, limit: int, bindings: Mapping[int, str] | None = None,
                 signs: Collection[bool] | None = None):
        if type(limit) is not int or limit < 0:
            raise ValueError("limit must be a nonnegative integer.")
        domain = _signature(head)
        pools = []
        for position, sort in enumerate(domain, 1):
            selection = SORTS[sort]
            if isinstance(selection, Iterator) or iter(selection) is iter(selection):
                raise ValueError(f"{sort} needs a reusable finite selection. "
                                 "Convert the iterator with tuple(selection).")
            pool = tuple(selection)
            for name in pool:
                _check_argument(head, position, sort, name, parsed=True)
            pools.append(tuple(dict.fromkeys(pool)))
        if bindings is not None:
            if not isinstance(bindings, Mapping):
                raise ValueError("bindings must map argument positions to term names.")
            for position, name in bindings.items():
                if type(position) is not int or not 1 <= position <= len(domain):
                    raise SortError(f"{head} has no argument at position {_display(position)}.",
                                    code="position", head=head, position=position,
                                    expected=len(domain), actual=position, value=position)
                sort = domain[position - 1]
                _check_argument(head, position, sort, name, parsed=True)
                pools[position - 1] = (name,) if name in pools[position - 1] else ()

        if signs is None:
            self._signs = (None,)
        else:
            if (not isinstance(signs, Collection) or isinstance(signs, (str, bytes))
                    or any(type(flag) is not bool for flag in signs)):
                raise ValueError("signs must be a collection of boolean denial flags.")
            self._signs = tuple(flag for flag in (False, True) if flag in signs)
        self._head = head
        self._pools = pools
        self._limit = limit
        self.total = len(self._signs) * prod(map(len, pools))
        self.truncated = self.total > limit

    def __iter__(self) -> Iterator[Atom | SignedClaim]:
        remaining = min(self.total, self._limit)
        if not remaining:
            return
        for names in product(*self._pools):
            atom = Atom(self._head, tuple(map(Term, names)))
            for flag in self._signs:
                yield atom if flag is None else SignedClaim(atom, flag)
                remaining -= 1
                if not remaining:
                    return


def parse_claim(text: str) -> SignedClaim:
    _check_string(text)
    match = re.fullmatch(r"(!?)([a-z][a-z0-9]*)(?:\(([^()]*)\))?", text.strip())
    if not match:
        raise SortError("Expected a predicate with typed arguments, or a registered phrase.",
                        code="syntax", value=text)
    sign, head, raw = match.groups()
    names = [name.strip() for name in raw.split(",")] if raw else []
    domain = _domain(head, names)
    terms = []
    for i, (name, expected) in enumerate(zip(names, domain), 1):
        _check_argument(head, i, expected, name, parsed=True)
        terms.append(Term(name))
    return SignedClaim(Atom(head, tuple(terms)), denied=bool(sign))


def require_canonical(text: str) -> None:
    """Check a literal used as a shared closure and certificate key."""
    _check_string(text)
    canonical = str(parse_claim(text.lower()))
    if text != canonical:
        raise SortError(f"Noncanonical literal {_display(text, repr)}. Use {canonical!r}.",
                        code="noncanonical", expected=canonical, actual=text, value=text)
