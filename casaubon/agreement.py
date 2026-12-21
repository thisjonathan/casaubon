"""Agreement complexes of a finite collection of direct grants.

A face has one common proof. For two questions a face may use either
question, but cannot change question partway through a simplex.
"""
from functools import lru_cache
from itertools import combinations


def rank(columns):
    """Column rank over F₂. A set records the nonzero rows of a boundary."""
    basis = {}
    for column in columns:
        while column:
            pivot = max(column)
            if pivot not in basis:
                basis[pivot] = column
                break
            column = column ^ basis[pivot]
    return len(basis)


def ordered(sets):
    return sorted(sets, key=lambda s: (len(s), sorted(s)))


def maximal(families):
    sets = set(map(frozenset, families))
    return tuple(tuple(sorted(f)) for f in ordered(sets) if f and not any(f < g for g in sets))


def edges(facets):
    return {e for f in facets for e in combinations(f, 2)}


def boundaries(facets):
    triangles = {t for f in facets for t in combinations(f, 3)}
    return [set(combinations(t, 2)) for t in triangles]


@lru_cache(maxsize=4096)
def betti1(facets):
    """Use sorted vertex tuples. The two-skeleton suffices, even for larger facets."""
    pairs = edges(facets)
    return len(pairs) - rank(map(set, pairs)) - rank(boundaries(facets))


def triangle_class(facets, vertices):
    """Test the named cycle against *all* triangle boundaries in the complex."""
    if len(set(vertices)) != 3:
        raise ValueError("Expected three distinct vertices")
    cycle = set(combinations(sorted(set(vertices)), 2))
    if not cycle <= edges(facets):
        return "absent"
    columns = boundaries(facets)
    return "boundary" if rank(columns + [cycle]) == rank(columns) else "nonzero"


def complex_data(grants, requirements):
    routes = [dict(leaves=sorted(s), witnesses=[d for d, g in grants.items() if s <= g])
              for s in ordered(requirements)]
    facets = maximal(r["witnesses"] for r in routes)
    return dict(routes=routes, facets=list(map(list, facets)),
                edges=sorted(edges(facets)), betti1=betti1(facets))


def components(facets):
    """Include isolated vertices, omitting the empty face."""
    groups = []
    for face in facets:
        if not face:
            continue
        part = set(face)
        rest = []
        for group in groups:
            if group & part:
                part.update(group)
            else:
                rest.append(group)
        groups = rest + [part]
    return sorted(sorted(group) for group in groups)


def incidence(left, right):
    """The component map in Mayer–Vietoris. Parallel edges must stay distinct."""
    sides = [components(faces) for faces in (left, right)]
    places = [{x: i for i, xs in enumerate(side) for x in xs} for side in sides]
    shared = components(set(a).intersection(b) for a in left for b in right)
    columns = [{(i, lookup[group[0]]) for i, lookup in enumerate(places)} for group in shared]
    return dict(components=sides, intersection=shared, kernel=len(shared) - rank(columns))


def census(families):
    """Sparse list of the nonzero ranks, with a check on the single-complex hypothesis."""
    if any(betti1(faces) for faces in families.values()):
        raise ValueError("Component kernel alone requires vanishing individual H₁")
    rows = []
    for p, q in combinations(sorted(families), 2):
        left, right = families[p], families[q]
        n = betti1(left + right)
        if n:
            rows.append(dict(claims=[p, q], betti1=n))
    return rows


def comparison(families, pair, keys):
    """Keep the four-witness illustration separate from the full computation."""
    left, right = (families[q] for q in pair)
    info = incidence(left, right)
    n = betti1(left + right)
    if n != info["kernel"]:
        raise ValueError("Component calculation disagrees with simplicial boundaries")
    restricted = [maximal(set(f).intersection(keys) for f in side) for side in (left, right)]
    return dict(**info, betti1=n, local=betti1(restricted[0] + restricted[1]),
                facets=restricted)


def lattice_violations(grants, candidate):
    """Membership in the nonempty union/intersection lattice, without enumerating it.

    For each proposed grant take the meet of all its suppliers. If those
    meets exist and stay inside the proposal, their join recovers it. The
    empty proposal requires the meet of the entire nonempty family.
    """
    if not grants:
        raise ValueError("Expected a nonempty family")
    conflicts = []
    for p in sorted(candidate) or [None]:
        keys = sorted(k for k, g in grants.items() if p is None or p in g)
        if not keys:
            conflicts.append(dict(premise=p, required=[], witnesses=[]))
            continue
        missing = set.intersection(*(set(grants[k]) for k in keys)) - set(candidate)
        if missing:
            conflicts.append(dict(premise=p, required=sorted(missing), witnesses=keys))
    return conflicts
