#!/usr/bin/env python3
"""Products and cores of tiny finite relational structures. Python 3.10+.

Use distinct hashable vertices, named constants and sets of tuples. Each
relation has one arity, declared or inferred from its rows. Only undeclared
empty tables have unknown arity. Homomorphisms preserve names and facts.
"""

import argparse
from dataclasses import dataclass, field, replace
from itertools import combinations, permutations, product as pairs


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


def _check_signature(left, right):
    if left.names.keys() != right.names.keys() or left.relations.keys() != right.relations.keys():
        raise ValueError("different signatures")
    for key, arity in left.arities.items():
        if key in right.arities and right.arities[key] != arity:
            raise ValueError(f"different arities for {key}")


def _validated_models(left, right):
    # Recheck mutable rows through Model, inferring arities on private copies
    # of the arity dictionaries while retaining the original vertices.
    models = replace(left), replace(right)
    _check_signature(*models)
    return models


def product(left: Model, right: Model) -> Model:
    """Pair vertices, constants and corresponding positions of each fact."""
    left, right = _validated_models(left, right)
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


@dataclass(frozen=True)
class Distinction:
    """Search outcome. Integer terms index the witness, strings denote names."""
    status: str
    steps: int
    side: str | None = None
    atoms: tuple[tuple[str | None, tuple[int | str, ...]], ...] = ()
    variable_sorts: tuple[str, ...] = ()
    witness: tuple = ()
    failed_maps: int = 0


def _domains(models, sorts):
    """Check the common argument sorts and index each carrier in vertex order."""
    if sorts is None:
        sorts = tuple(dict.fromkeys(m.vertices, "vertex") for m in models)
    if not isinstance(sorts, (tuple, list)) or len(sorts) != 2:
        raise ValueError("expected two vertex sort dictionaries")
    ports = {}
    domains = []
    for model, kinds in zip(models, sorts):
        if (not isinstance(kinds, dict) or kinds.keys() != set(model.vertices)
                or any(not isinstance(s, str) or not s.strip() for s in kinds.values())):
            raise ValueError("expected one nonblank sort per vertex")
        domain = {}
        for x in model.vertices:
            domain.setdefault(kinds[x], []).append(x)
        domains.append({kind: tuple(values) for kind, values in domain.items()})
        for key, rows in model.relations.items():
            for row in rows:
                signature = tuple(kinds[x] for x in row)
                if ports.setdefault(key, signature) != signature:
                    raise ValueError(f"inconsistent argument sorts for {key}")
    for name, x in models[0].names.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("expected nonblank constant names")
        if sorts[0][x] != sorts[1][models[1].names[name]]:
            raise ValueError(f"different sorts for {name}")
    return sorts, domains


def _facts(model):
    order = {v: i for i, v in enumerate(model.vertices)}
    return [(key, row) for key in sorted(model.relations)
            for row in sorted(model.relations[key], key=lambda r: tuple(order[x] for x in r))]


def _patterns(models, domains, max_atoms, max_variables):
    # An isolated variable can separate only on a missing sort.
    if max_variables:
        for i, domain in enumerate(domains):
            for kind, values in domain.items():
                if kind not in domains[1 - i]:
                    yield i, (), (values[0],)
    if not max_atoms:
        return

    # Test aliases before replacing each named vertex by its first name.
    constants = [{}, {}]
    for i, model in enumerate(models):
        for name in sorted(model.names):
            first = constants[i].setdefault(model.names[name], name)
            if first != name:
                yield i, ((None, (first, name)),), ()

    facts = [_facts(m) for m in models]
    for size in range(1, min(max_atoms, max(map(len, facts))) + 1):
        for i, rows in enumerate(facts):
            for subset in combinations(rows, size):
                # Take the image of a satisfying assignment. Shared vertices
                # get one term even across different facts.
                variables = {}
                atoms = []
                for key, row in subset:
                    terms = tuple(constants[i][x] if x in constants[i]
                                  else variables.setdefault(x, len(variables)) for x in row)
                    atoms.append((key, terms))
                yield i, tuple(atoms), tuple(variables)


def _matches(target, atoms, values):
    for key, terms in atoms:
        if key is None:
            if not _same_vertex(target.names[terms[0]], target.names[terms[1]]):
                return False
            continue
        row = tuple(target.names[t] if isinstance(t, str) else values[t] for t in terms)
        if row not in target.relations[key]:
            return False
    return True


def distinguish(left: Model, right: Model, *, sorts=None, max_atoms=3,
                max_variables=3, limit=100_000) -> Distinction:
    """Find a minimum-atom existential conjunction true on exactly one side.

    Supply sorts as a pair of vertex-to-sort dictionaries. Charge one step per
    candidate and per target assignment. See docs/explore for the fragment.
    """
    for bound in (max_atoms, max_variables, limit):
        if type(bound) is not int or bound < 0:
            raise ValueError("expected nonnegative integer bounds")
    models = _validated_models(left, right)
    sorts, domains = _domains(models, sorts)
    steps = 0
    for i, atoms, witness in _patterns(models, domains, max_atoms, max_variables):
        if steps == limit:
            return Distinction("truncated", steps)
        steps += 1
        if len(witness) > max_variables:
            continue
        kinds = tuple(sorts[i][x] for x in witness)
        failed = 0
        for values in pairs(*(domains[1 - i].get(s, ()) for s in kinds)):
            if steps == limit:
                return Distinction("truncated", steps)
            steps += 1
            if _matches(models[1 - i], atoms, values):
                break
            failed += 1
        else:
            return Distinction("found", steps, ("left", "right")[i], atoms,
                               kinds, witness, failed)
    return Distinction("exhausted", steps)


@dataclass(frozen=True)
class Homomorphisms:
    """Accepted total maps, assignments tested and whether candidates remain."""
    maps: tuple[dict, ...]
    steps: int
    truncated: bool


def enumerate_homomorphisms(source: Model, target: Model, *, sorts=None,
                            limit=100_000) -> Homomorphisms:
    """List total maps preserving sorts, names and positive facts.

    >>> from casaubon.explore import Model, enumerate_homomorphisms
    >>> m = Model((0, 1, 3), {"E": set()}, {"a": 0, "b": 0}, {"E": 2})
    >>> kinds = {0: "A", 1: "A", 3: "B"}
    >>> result = enumerate_homomorphisms(m, m, sorts=(kinds, kinds), limit=4)
    >>> [tuple(f.values()) for f in result.maps]
    [(0, 0, 3), (0, 1, 3)]
    >>> result.steps, result.truncated
    (4, False)

    Sorts and signatures follow distinguish (one sort by default). Each
    dictionary follows source vertex order. Images range over matching
    target vertices in their given order, with repetition, last position
    varying fastest. Each complete sorted assignment costs one step, even
    if a name or fact fails. The empty source has one assignment.

    limit must be a nonnegative integer excluding bool. Truncation means
    untested assignments remain. Use tiny models. Search can be exponential,
    validation and per-map checks are outside the step count, and all
    accepted maps within the budget are stored in memory.
    """
    if type(limit) is not int or limit < 0:
        raise ValueError("expected a nonnegative integer limit")
    source, target = _validated_models(source, target)
    sorts, domains = _domains((source, target), sorts)
    choices = [domains[1].get(sorts[0][x], ()) for x in source.vertices]
    maps = []
    steps = 0
    for images in pairs(*choices):
        if steps == limit:
            return Homomorphisms(tuple(maps), steps, True)
        steps += 1
        mapping = dict(zip(source.vertices, images, strict=True))
        if any(not _same_vertex(mapping[x], target.names[name])
               for name, x in source.names.items()):
            continue
        if all(tuple(mapping[x] for x in row) in target.relations[key]
               for key, rows in source.relations.items() for row in rows):
            maps.append(mapping)
    return Homomorphisms(tuple(maps), steps, False)


@dataclass(frozen=True)
class RetractionSearch:
    """Complete maps tested and the first successful projection, if any."""
    status: str
    steps: int
    witness: dict | None = None


def find_retraction(model: Model, k: int, *, limit=100_000) -> RetractionSearch:
    """Decide whether a single-sort model retracts onto at most k vertices.

    >>> from casaubon.explore import CHAIN, FORK, find_retraction, graph, product
    >>> p = product(graph(FORK, named=True), graph(CHAIN, named=True))
    >>> find_retraction(p, 3, limit=728).status
    'truncated'
    >>> find_retraction(p, 3, limit=729).status
    'exhausted'
    >>> result = find_retraction(p, 4)
    >>> result.status, len(set(result.witness.values()))
    ('found', 4)

    Both bounds must be nonnegative integers excluding bool. Try images
    in increasing size, breaking ties by combinations of unnamed vertices
    in model order. Fix the image and vary the remaining assignments in
    vertex order, last position fastest. Each complete map costs one step,
    including a failed map, the identity or the sole empty map.

    Found returns a projection onto its induced image. Exhausted rules out
    every image through k. Truncated leaves the question undecided because
    another candidate would exceed limit. Both leave witness as None.

    For n vertices and m distinct named vertices, each size s from m to
    min(k, n) contributes C(n-m, s-m) * s**(n-s) candidates before early
    stopping (0**0 = 1). Use tiny models. This can grow superexponentially.
    The limit counts maps only, excluding setup and individual fact checks.
    """
    for bound in (k, limit):
        if type(bound) is not int or bound < 0:
            raise ValueError("expected nonnegative integer bounds")
    named = set(model.names.values())
    unnamed = tuple(x for x in model.vertices if x not in named)
    steps = 0
    for size in range(len(named), min(k, len(model.vertices)) + 1):
        for extra in combinations(unnamed, size - len(named)):
            fixed = named.union(extra)
            image = tuple(x for x in model.vertices if x in fixed)
            choices = [(x,) if x in fixed else image for x in model.vertices]
            for values in pairs(*choices):
                if steps == limit:
                    return RetractionSearch("truncated", steps)
                steps += 1
                mapping = dict(zip(model.vertices, values, strict=True))
                if all(tuple(mapping[x] for x in row) in rows
                       for rows in model.relations.values() for row in rows):
                    return RetractionSearch("found", steps, mapping)
    return RetractionSearch("exhausted", steps)


@dataclass(frozen=True)
class CoreSearch:
    """A completed (core, projection) or no result if the search was cut short."""
    result: tuple[Model, dict] | None
    steps: int
    pruned: int
    retractions: int

    @property
    def truncated(self) -> bool:
        return self.result is None


@dataclass
class _Budget:
    limit: int | None
    steps: int = 0
    pruned: int = 0
    truncated: bool = False

    def __post_init__(self):
        if self.limit is not None and (type(self.limit) is not int or self.limit < 0):
            raise ValueError("expected a nonnegative integer limit or None")


def _proper_retraction(model, budget):
    def search(f):
        if budget.steps == budget.limit:
            budget.truncated = True
            return None
        budget.steps += 1
        # Prune as soon as a fully assigned fact has an impossible image.
        for rows in model.relations.values():
            for row in rows:
                if all(x in f for x in row) and tuple(f[x] for x in row) not in rows:
                    budget.pruned += 1
                    return None
        if len(f) == len(model.vertices):
            return f if any(not _same_vertex(x, y) for x, y in f.items()) else None
        x = next(v for v in model.vertices if v not in f)
        for y in model.vertices:
            if not _same_vertex(f.get(y, y), y):
                continue
            # Idempotence requires every image vertex to be fixed.
            answer = search(f | {x: y, y: y})
            if answer is not None or budget.truncated:
                return answer
        return None

    return search({x: x for x in model.names.values()})


def proper_retraction(model: Model) -> dict | None:
    """Search for a nonidentity idempotent endomorphism, fixing every name."""
    return _proper_retraction(model, _Budget(None))


@dataclass(frozen=True)
class ProperRetractionSearch:
    """One round of core reduction, with a witness only on success."""
    status: str
    steps: int
    pruned: int
    witness: dict | None


def search_retraction(model: Model, *, limit: int | None = None) -> ProperRetractionSearch:
    """Stop at the first proper retraction, counting visits as in search_core.

    'found' returns the map in witness. 'exhausted' rules out a proper
    retraction. 'truncated' leaves a visit unpaid. Both leave witness unset.
    Omit limit or pass None for an unrestricted round.
    """
    budget = _Budget(limit)
    witness = _proper_retraction(model, budget)
    if witness is not None:
        status = "found"
    else:
        status = "truncated" if budget.truncated else "exhausted"
    return ProperRetractionSearch(status, budget.steps, budget.pruned, witness)


def search_core(model: Model, *, limit: int | None = None) -> CoreSearch:
    """Count search nodes across all folds, including the final minimality check.

    Each visit to a partial or total map costs one step, including each
    root. Count a visit as pruned if it loses a fact. A nonnegative integer
    limit stops before the next unpaid visit. None allows exhaustive search.
    """
    budget = _Budget(limit)
    retractions = 0
    projection = {v: v for v in model.vertices}
    while (r := _proper_retraction(model, budget)) is not None:
        retractions += 1
        projection = {x: r[y] for x, y in projection.items()}
        keep = tuple(x for x in model.vertices if _same_vertex(r[x], x))
        tables = {k: {row for row in rows if all(x in keep for x in row)}
                  for k, rows in model.relations.items()}
        model = Model(keep, tables, model.names.copy(), arities=model.arities)
    result = None if budget.truncated else (model, projection)
    return CoreSearch(result, budget.steps, budget.pruned, retractions)


def core(model: Model) -> tuple[Model, dict]:
    """Return an induced core and the retraction from the original model.

    On a finite set, a sufficiently large multiple of all cycle lengths
    sends every point onto a cycle and fixes each cycle point. Thus every
    noninjective endomorphism has a proper retraction as a power.
    Exhaustive search is exponential and intended for small examples.
    """
    result = search_core(model).result
    assert result is not None
    return result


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
    edges = set(edges)
    tables = {"E": closure(edges) if reach else edges}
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


def _alignment_products(*, reach=False):
    fork = graph(FORK, named=True, reach=reach)
    for order in permutations(fork.vertices):
        chain = graph(CHAIN, named=True, reach=reach)
        chain.names = dict(zip(fork.vertices, order))
        yield order, product(fork, chain)


def alignments(*, reach=False):
    """Vary only the correspondence between the three named positions."""
    for order, model in _alignment_products(reach=reach):
        comparison, _ = core(model)
        yield order, comparison


def _bounded_report(limit):
    def summarize(title, model):
        search = search_core(model, limit=limit)
        counts = (f"steps={search.steps} pruned={search.pruned} "
                  f"retractions={search.retractions}")
        if search.result is None:
            print(f"{title}    truncated {counts}")
        else:
            reduced, _ = search.result
            print(f"{title}    complete {counts}, {len(reduced.vertices)} vertices")

    for title, model in examples():
        summarize(title, model)
    for order, model in _alignment_products():
        summarize("".join(order), model)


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


def _visit_limit(value):
    try:
        limit = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("expected a nonnegative integer") from None
    if limit < 0:
        raise argparse.ArgumentTypeError("expected a nonnegative integer")
    return limit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute finite product cores.",
                                     allow_abbrev=False)
    parser.add_argument("--limit", type=_visit_limit, metavar="N",
                        help="allow N visits per search and show counts (default: exhaustive)")
    args = parser.parse_args()
    if args.limit is None:
        main()
    else:
        _bounded_report(args.limit)
