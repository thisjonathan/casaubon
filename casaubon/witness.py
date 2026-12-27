"""Verify finite maps independently of search and print bundled retractions."""

import argparse
from collections.abc import Mapping
from functools import partial
from itertools import chain, permutations
import json
import sys

from .explore import CHAIN, FORK, Model, _domains, _facts, core, examples, graph, product


class WitnessError(ValueError):
    """First failed obligation, with the original objects available for inspection."""

    def __init__(self, code, message, *, phase, vertex=None, image=None,
                 symbol=None, symbol_kind=None, row=None, expected=None, actual=None,
                 first_index=None, repeated_index=None, first_image=None, repeated_image=None):
        super().__init__(message)
        self.code = code
        self.phase = phase
        self.vertex = vertex
        self.image = image
        self.symbol = symbol
        self.symbol_kind = symbol_kind
        self.row = row
        self.expected = expected
        self.actual = actual
        self.first_index = first_index
        self.repeated_index = repeated_index
        self.first_image = first_image
        self.repeated_image = repeated_image


def _failure(code, template, *, phase, **fields):
    try:
        message = template.format(**fields)
    except Exception:
        # Even a valid vertex can fail to render, including inside a tuple.
        message = f"{phase}: {code} (details unavailable for display)"
    return WitnessError(code, message, phase=phase, **fields)


def _checked_map(source: Model, target: Model, mapping: Mapping, sorts, phase) -> dict:
    """Return the checked assignments so all obligations use the same values."""
    failure = partial(_failure, phase=phase)
    if not isinstance(mapping, Mapping):
        raise failure("mapping", "expected a mapping from source vertices to target vertices")
    for kind, left, right in (("constant", source.names, target.names),
                              ("relation", source.relations, target.relations)):
        if left.keys() == right.keys():
            continue
        differences = left.keys() ^ right.keys()
        if all(isinstance(key, str) for key in chain(left, right)):
            symbol = min(differences)
        else:
            # Legacy constants need not be comparable, even within one model.
            symbol = next(key for key in chain(left, right) if key in differences)
        raise failure("signature", "different signatures", symbol=symbol, symbol_kind=kind,
                      expected=symbol in left, actual=symbol in right)
    for key, arity in sorted(source.arities.items()):
        if key in target.arities and target.arities[key] != arity:
            raise failure("arity", "different arities for {symbol}", symbol=key,
                          expected=arity, actual=target.arities[key])
    if sorts is not None:
        try:
            _domains((source, target), sorts)
        except (TypeError, ValueError) as error:
            raise WitnessError("sort_signature", str(error), phase=phase) from error

    # Dictionary lookup requires hashable keys. Set membership alone would
    # silently accept a mutable set equal to a frozenset vertex.
    domain = dict.fromkeys(source.vertices)
    images = dict.fromkeys(target.vertices)
    f = {}
    for x in mapping:
        try:
            if x in domain:
                f[x] = mapping[x]
                continue
        except (TypeError, ValueError, KeyError) as error:
            raise failure("invalid_key", "invalid map key {vertex!r}", vertex=x) from error
        raise failure("extra", "extra map key {vertex!r}", vertex=x)
    for x in source.vertices:
        if x not in f:
            raise failure("missing", "missing image for {vertex!r}", vertex=x)
        y = f[x]
        try:
            valid = y in images
        except (TypeError, ValueError):
            # Hashing a writable memoryview raises ValueError.
            valid = False
        if not valid:
            raise failure("outside", "image of {vertex!r} outside target: {image!r}",
                          vertex=x, image=y)
        if sorts is not None and sorts[0][x] != sorts[1][y]:
            raise failure("sort", "{vertex!r} maps to {image!r} of sort {actual!r}, "
                          "expected {expected!r}", vertex=x, image=y,
                          expected=sorts[0][x], actual=sorts[1][y])

    # Legacy single-sort models can have incomparable constant keys.
    names = source.names
    if all(isinstance(name, str) for name in names):
        names = sorted(names)
    for name in names:
        x = source.names[name]
        expected = target.names[name]
        if f[x] not in {expected}:
            raise failure("moved_name", "name {symbol}: {vertex!r} maps to {image!r}, "
                          "expected {expected!r}", symbol=name, vertex=x,
                          image=f[x], expected=expected)
    for key, row in _facts(source):
        image = tuple(f[x] for x in row)
        if image not in target.relations[key]:
            raise failure("lost_tuple", "{symbol}{row!r} maps to absent {symbol}{image!r}",
                          symbol=key, row=row, image=image)
    return f


def verify_homomorphism(source: Model, target: Model, mapping: Mapping, *, sorts=None) -> None:
    """Raise WitnessError on the first failure. Optional sorts follow explore.distinguish."""
    _checked_map(source, target, mapping, sorts, "homomorphism")


def verify_retraction(source: Model, retained: Model, mapping: Mapping, *, sorts=None) -> None:
    """Check projection, inclusion and fixed points. Minimality is separate."""
    f = _checked_map(source, retained, mapping, sorts, "projection")
    reverse = None if sorts is None else (sorts[1], sorts[0])
    _checked_map(retained, source, {x: x for x in retained.vertices}, reverse, "inclusion")
    for x in retained.vertices:
        if f[x] not in {x}:
            raise _failure("not_fixed", "retained vertex {vertex!r} must be fixed, got {image!r}",
                           phase="fixed_point", vertex=x, image=f[x], expected=x)


def _comparisons():
    yield from examples()
    # explore.alignments discards the projection. Keep each original board.
    for reach, label in [(False, "Immediate"), (True, "Reachability")]:
        fork = graph(FORK, named=True, reach=reach)
        for order in permutations(fork.vertices):
            chain = graph(CHAIN, named=True, reach=reach)
            chain.names = dict(zip(fork.vertices, order))
            yield f"{label} alignment {''.join(order)}", product(fork, chain)


def certificates():
    """Yield title, product, retained model and verified projection."""
    for title, source in _comparisons():
        retained, mapping = core(source)
        verify_retraction(source, retained, mapping)
        yield title, source, retained, mapping


_MAX_CHARS = 65536


def verify_json(title: str, text: str) -> None:
    """Check JSON [source, image] rows against the named comparison's retained model."""
    source = next((board for name, board in _comparisons() if name == title), None)
    if source is None:
        raise ValueError(f"unknown comparison {title!r}")
    if not isinstance(text, str):
        raise ValueError("expected JSON text")
    if len(text) > _MAX_CHARS:
        raise ValueError(f"witness exceeds {_MAX_CHARS} characters")
    try:
        rows = json.loads(text)
    except RecursionError as error:
        raise ValueError("JSON nested too deeply") from error
    if not isinstance(rows, list):
        raise ValueError("expected an array of assignments")

    def is_vertex(value):
        return (isinstance(value, list) and len(value) == 2
                and all(isinstance(c, str) for c in value))

    mapping = {}
    first_index = {}
    for index, row in enumerate(rows, 1):
        if not isinstance(row, list) or len(row) != 2 or not all(map(is_vertex, row)):
            raise ValueError(f"assignment {index}: expected two pairs of strings")
        vertex, image = map(tuple, row)
        if vertex in mapping:
            raise _failure("duplicate_source", "assignment {repeated_index}: duplicate source {vertex!r}",
                           phase="input", vertex=vertex,
                           first_index=first_index[vertex], repeated_index=index,
                           first_image=mapping[vertex], repeated_image=image)
        first_index[vertex] = index
        mapping[vertex] = image

    retained, _ = core(source)
    verify_retraction(source, retained, mapping)


def _check_message(error):
    if not isinstance(error, WitnessError) or error.code != "duplicate_source":
        return str(error)
    first, repeated = error.first_index, error.repeated_index
    if error.first_image == error.repeated_image:
        return f"{error} with the same image (assignments {first} and {repeated}: {error.first_image!r})"
    return (f"{error} with conflicting images (assignment {first}: {error.first_image!r}, "
            f"assignment {repeated}: {error.repeated_image!r})")


def main(argv=()):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--check", action="append", nargs=2, metavar=("TITLE", "FILE"),
                        help="verify a JSON projection using an exact title from the default report")
    args = parser.parse_args(argv)
    if args.check:
        if len(args.check) > 1:
            parser.error("--check may be specified only once")
        title, path = args.check[0]
        try:
            with open(path, encoding="utf-8", newline="") as stream:
                text = stream.read(_MAX_CHARS + 1)
            verify_json(title, text)
        except (OSError, ValueError) as error:
            parser.error(_check_message(error))
        print(f"{title} | retraction verified (minimality unchecked)")
        return

    def label(pair):
        return f"({pair[0]},{pair[1]})"

    print("Checking projections and inclusions (minimality unchecked).")
    for title, source, retained, mapping in certificates():
        print(f"\n{title} | retraction verified | {len(retained.vertices)} of "
              f"{len(source.vertices)} vertices retained")
        print("  Fixed:", " ".join(map(label, retained.vertices)))
        if source.names:
            print("  Names:", " ".join(f"{name}={label(x)}" for name, x in source.names.items()))
        for x in source.vertices:
            print(f"    {label(x)} -> {label(mapping[x])}")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as error:
        raise SystemExit(str(error)) from None
