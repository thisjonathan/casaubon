#!/usr/bin/env python3
"""Products and cores of tiny finite relational structures. Python 3.10+.

Use distinct hashable vertices, named constants and sets of tuples. Each
relation has one arity, declared or inferred from its rows. Only undeclared
empty tables have unknown arity. Homomorphisms preserve names and facts.
"""

from dataclasses import dataclass, field
from itertools import permutations, product as pairs


@dataclass
class Model:
    vertices: tuple
    relations: dict[str, set[tuple]]
    names: dict[str, object] = field(default_factory=dict)
    arities: dict[str, int] = field(default_factory=dict)

    def __post_init__(self):
        try:
            universe = set(self.vertices)
            named = set(self.names.values())
        except TypeError as error:
            raise ValueError("unhashable vertex") from error
        if len(universe) != len(self.vertices):
            raise ValueError("duplicate vertex")
        if not universe.issuperset(named):
            raise ValueError("unknown named vertex")
        if not isinstance(self.arities, dict):
            raise ValueError("expected a dictionary of relation arities")
        self.arities = self.arities.copy()
        for key, arity in self.arities.items():
            if key not in self.relations:
                raise ValueError(f"unknown relation {key}")
            if type(arity) is not int or arity < 0:
                raise ValueError(f"invalid arity for {key}")
        for key, rows in self.relations.items():
            if not isinstance(key, str) or not key.strip():
                raise ValueError("expected a nonblank relation name")
            for row in rows:
                if not isinstance(row, tuple):
                    raise ValueError(f"expected a tuple in {key}")
                if self.arities.setdefault(key, len(row)) != len(row):
                    raise ValueError(f"mixed arities in {key}")
                if any(x not in universe for x in row):
                    raise ValueError(f"unknown vertex in {key}")


def product(left: Model, right: Model) -> Model:
    """Pair vertices, constants and corresponding positions of each fact."""
    if left.names.keys() != right.names.keys() or left.relations.keys() != right.relations.keys():
        raise ValueError("different signatures")
    for key, arity in left.arities.items():
        if key in right.arities and right.arities[key] != arity:
            raise ValueError(f"different arities for {key}")
    names = {k: (x, right.names[k]) for k, x in left.names.items()}
    tables = {}
    for k, rows in left.relations.items():
        other = right.relations[k]
        tables[k] = {tuple(zip(u, v, strict=True)) for u in rows for v in other}
    return Model(tuple(pairs(left.vertices, right.vertices)), tables, names,
                 arities=left.arities | right.arities)


def _same_vertex(x, y):
    """Match set and dict membership even when a vertex is unequal to itself."""
    return x is y or x == y


def proper_retraction(model: Model) -> dict | None:
    """Search for a nonidentity idempotent endomorphism, fixing every name."""
    def search(f):
        # Prune as soon as a fully assigned fact has an impossible image.
        for rows in model.relations.values():
            for row in rows:
                if all(x in f for x in row) and tuple(f[x] for x in row) not in rows:
                    return None
        if len(f) == len(model.vertices):
            return f if any(not _same_vertex(x, y) for x, y in f.items()) else None
        x = next(v for v in model.vertices if v not in f)
        for y in model.vertices:
            if not _same_vertex(f.get(y, y), y):
                continue
            # Idempotence requires every image vertex to be fixed.
            answer = search(f | {x: y, y: y})
            if answer is not None:
                return answer
        return None

    return search({x: x for x in model.names.values()})


def core(model: Model) -> tuple[Model, dict]:
    """Return an induced core and the retraction from the original model.

    On a finite set, a sufficiently large multiple of all cycle lengths
    sends every point onto a cycle and fixes each cycle point. Thus every
    noninjective endomorphism has a proper retraction as a power.
    Exhaustive search is exponential and intended for small examples.
    """
    projection = {v: v for v in model.vertices}
    while (r := proper_retraction(model)) is not None:
        projection = {x: r[y] for x, y in projection.items()}
        keep = tuple(x for x in model.vertices if _same_vertex(r[x], x))
        tables = {k: {row for row in rows if all(x in keep for x in row)}
                  for k, rows in model.relations.items()}
        model = Model(keep, tables, model.names.copy(), arities=model.arities)
    return model, projection


def closure(edges: set[tuple]) -> set[tuple]:
    """Reachability by paths of positive length, including actual cycles."""
    while True:
        more = {(x, z) for x, y in edges for u, z in edges if _same_vertex(y, u)}
        if more <= edges:
            return edges
        edges = edges | more


FORK = {("a", "b"), ("a", "c")}
CHAIN = {("a", "b"), ("b", "c")}
INWARD = {("a", "c"), ("b", "c")}


def graph(edges, *, named=False, apart=False, reach=False):
    """Choose the comparison language on one three-vertex graph."""
    vertices = ("a", "b", "c")
    tables = {"E": closure(edges) if reach else set(edges)}
    if apart:
        tables["Apart"] = {(x, y) for x in vertices for y in vertices if x != y}
    names = {x: x for x in vertices} if named else {}
    return Model(vertices, tables, names, arities=dict.fromkeys(tables, 2))


def examples():
    cases = [
        ("Immediate", CHAIN, {}),
        ("Immediate, named", CHAIN, dict(named=True)),
        ("Immediate, Apart", CHAIN, dict(apart=True)),
        ("Reachability, Apart", CHAIN, dict(apart=True, reach=True)),
        ("Reachability, Apart, inward fork control", INWARD, dict(apart=True, reach=True)),
    ]
    for title, other, options in cases:
        yield title, product(graph(FORK, **options), graph(other, **options))


def alignments(*, reach=False):
    """Vary only the correspondence between the three named positions."""
    fork = graph(FORK, named=True, reach=reach)
    for order in permutations(fork.vertices):
        chain = graph(CHAIN, named=True, reach=reach)
        chain.names = dict(zip(fork.vertices, order))
        comparison, _ = core(product(fork, chain))
        yield order, comparison


def main():
    def label(pair):
        return f"({pair[0]},{pair[1]})"

    for title, p in examples():
        result, _ = core(p)
        print(f"{title}    {len(p.vertices)} → {len(result.vertices)} vertices")
        print("  V   ", " ".join(map(label, result.vertices)))
        print("  E   ", "  ".join(f"{label(x)}→{label(y)}"
                                 for x, y in sorted(result.relations["E"])))
        if "Apart" in result.relations:
            print("  Apart  ", len(result.relations["Apart"]), "ordered pairs")
        print()


    print("Where do we send the three named fork positions a,b,c?")
    for order, result in alignments():
        n = len(result.relations["E"])
        print(f"  {''.join(order)}   {len(result.vertices)} vertices, {n} edge{'s' if n != 1 else ''}")


if __name__ == "__main__":
    main()
