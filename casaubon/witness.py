"""Verify finite maps independently of search and print bundled retractions."""

from collections.abc import Mapping
from itertools import permutations

from .explore import CHAIN, FORK, Model, core, examples, graph, product


def _checked_map(source: Model, target: Model, mapping: Mapping) -> dict:
    """Return the checked assignments so all obligations use the same values."""
    if not isinstance(mapping, Mapping):
        raise ValueError("expected a mapping from source vertices to target vertices")
    if (source.names.keys() != target.names.keys()
            or source.relations.keys() != target.relations.keys()):
        raise ValueError("different signatures")
    for key, arity in source.arities.items():
        if key in target.arities and target.arities[key] != arity:
            raise ValueError(f"different arities for {key}")

    # Dictionary lookup requires hashable keys. Set membership alone would
    # silently accept a mutable set equal to a frozenset vertex.
    domain = dict.fromkeys(source.vertices)
    images = dict.fromkeys(target.vertices)
    f = {}
    for x in mapping:
        try:
            if x not in domain:
                raise ValueError(f"extra map key {x!r}")
            f[x] = mapping[x]
        except (TypeError, KeyError) as error:
            raise ValueError(f"invalid map key {x!r}") from error
    for x in source.vertices:
        if x not in f:
            raise ValueError(f"missing image for {x!r}")
        y = f[x]
        try:
            valid = y in images
        except TypeError:
            valid = False
        if not valid:
            raise ValueError(f"image of {x!r} outside target: {y!r}")

    for name, x in source.names.items():
        expected = target.names[name]
        if f[x] not in {expected}:
            raise ValueError(f"name {name}: {x!r} maps to {f[x]!r}, expected {expected!r}")
    for key, rows in source.relations.items():
        for row in rows:
            image = tuple(f[x] for x in row)
            if image not in target.relations[key]:
                raise ValueError(f"{key}{row!r} maps to absent {key}{image!r}")
    return f


def verify_homomorphism(source: Model, target: Model, mapping: Mapping) -> None:
    """Raise ValueError on a failed signature, map, name or fact obligation."""
    _checked_map(source, target, mapping)


def verify_retraction(source: Model, retained: Model, mapping: Mapping) -> None:
    """Check projection, inclusion and fixed points. Minimality is separate."""
    f = _checked_map(source, retained, mapping)
    verify_homomorphism(retained, source, {x: x for x in retained.vertices})
    for x in retained.vertices:
        if f[x] not in {x}:
            raise ValueError(f"retained vertex {x!r} must be fixed, got {f[x]!r}")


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


def main():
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
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from None
