"""Agreement complexes of a finite collection of direct grants.

A face has one common proof. For two questions a face may use either
question, but cannot change question partway through a simplex.
"""
from functools import lru_cache
from itertools import combinations


def rank(columns):
    """Column rank over F₂. A set records the nonzero rows of a boundary."""
    return len(_basis(columns))


def _basis(columns):
    basis = {}
    for column in columns:
        while column:
            pivot = max(column)
            if pivot not in basis:
                basis[pivot] = column
                break
            column = column ^ basis[pivot]
    return basis


def ordered(sets):
    return sorted(sets, key=lambda s: (len(s), sorted(s)))


def maximal(families):
    sets = set(map(frozenset, families))
    return tuple(tuple(sorted(f)) for f in ordered(sets) if f and not any(f < g for g in sets))


def _faces(facets, size):
    # Over F₂ the same face must cancel even when traversed in reverse.
    return {face for f in facets for face in combinations(sorted(set(f)), size)}


def edges(facets):
    return _faces(facets, 2)


def minimal_edge_losses(baseline, readings, *, required, forbidden):
    """Compare a baseline facet family with a mapping of labels to facet families.

    Require every listed edge and reject any facet containing a forbidden face.
    Map each inclusion-minimal set of missing baseline edges to all its labels
    in input order. Gains do not offset losses. Return {} if infeasible,
    or a single frozenset() key if a lossless reading exists.
    """
    from .theory import minimal

    rim = set()
    for edge in required:
        pair = tuple(sorted(edge))
        if len(pair) != 2 or pair[0] == pair[1]:
            raise ValueError("Expected two distinct vertices per required edge")
        rim.add(pair)
    blocked = [frozenset(face) for face in forbidden]
    if any(not face for face in blocked):
        raise ValueError("Expected nonempty forbidden faces")

    original = edges(baseline)
    witnesses = {}
    for label, reading in readings.items():
        facets = [frozenset(f) for f in reading]
        if any(face <= facet for face in blocked for facet in facets):
            continue
        pairs = edges(facets)
        if rim <= pairs:
            loss = frozenset(original - pairs)
            witnesses.setdefault(loss, []).append(label)
    return {loss: witnesses[loss] for loss in ordered(minimal(witnesses))}


def edge_changes(before, after):
    """Compare two (grounds, verdicts) pairs of facet families on shared labels.

    Each family and facet may be a finite one-shot iterable. Return sorted
    edge lists. verdict_only includes every pair lacking common grounds
    in the new reading, even if it lacked them in the old reading too.
    """
    old_g, old_v = (edges(maximal(layer)) for layer in before)
    new_g, new_v = (edges(maximal(layer)) for layer in after)
    return dict(grounds_gained=sorted(new_g - old_g), grounds_lost=sorted(old_g - new_g),
                verdicts_gained=sorted(new_v - old_v), verdicts_lost=sorted(old_v - new_v),
                verdict_only=sorted(new_v - new_g))


def support_changes(before, after):
    """Compare complex_data routes for one question on shared witness labels.

    Return only pairs whose set of shared supports changed. Each entry lists
    gained, lost and retained supports as sorted tuples of direct premises.
    Different derivations from the same premises count once.
    """
    def by_pair(routes):
        result = {}
        for route in routes:
            support = tuple(route["leaves"])  # complex_data sorts the premises
            for pair in edges([route["witnesses"]]):
                result.setdefault(pair, set()).add(support)
        return result

    old, new = by_pair(before), by_pair(after)
    changes = {}
    for pair in sorted(old.keys() | new.keys()):
        left, right = old.get(pair, set()), new.get(pair, set())
        if left != right:
            changes[pair] = dict(gained=sorted(right - left), lost=sorted(left - right),
                                 retained=sorted(left & right))
    return changes


def _triangles(facets):
    return _faces(facets, 3)


def _boundary_columns(triangles):
    return (set(combinations(t, 2)) for t in triangles)


def boundaries(facets):
    return list(_boundary_columns(_triangles(facets)))


def betti1(facets):
    """First Betti number over F₂. Both iterable levels may be one-shot."""
    # Edges and triangle boundaries must see the same faces. Cache their
    # contents so that iterators are neither retained nor used as keys.
    return _betti1(tuple(map(tuple, facets)))


@lru_cache(maxsize=4096)
def _betti1(facets):
    pairs = edges(facets)
    return len(pairs) - rank(map(set, pairs)) - rank(boundaries(facets))


def inclusion(source, target):
    """Image rank and a kernel basis for H₁(source) → H₁(target) over F₂.

    Each input generates a complex by taking all subsets of its facets.
    Vertex labels must be sortable and agree across the two complexes.
    Each kernel entry gives source edges and target triangles bounding them.
    """
    result, _ = _inclusion(source, target)
    return result


def inclusion_basis(source, target):
    """Return inclusion's rank and kernel plus an image basis over F₂.

    Each entry in image is a sorted list of source edges representing
    one class in the target. The basis need not minimize cycle lengths.
    """
    result, free_edges = _inclusion(source, target)
    return dict(**result, image=[sorted(chain) for chain in _cycles(free_edges)])


def _cycles(pairs):
    # Reduce vertex boundaries, tracking the chain behind each column.
    # Each dependency has a distinct last edge and gives one basis cycle.
    basis = {}
    for edge in sorted(pairs):
        column, chain = set(edge), {edge}
        while column:
            pivot = max(column)
            if pivot not in basis:
                basis[pivot] = column, chain
                break
            boundary, path = basis[pivot]
            column ^= boundary
            chain ^= path
        else:
            yield chain


def map_rank(source, target, vertex_map):
    """Rank on H₁ over F₂ of a simplicial map between facet families.

    Supply a mapping on all source vertices. Labels must be sortable
    within each complex. Raise ValueError for missing vertices or faces.
    """
    source, target, push = _simplicial_map(source, target, vertex_map)
    # Source boundaries already map into the target boundary space.
    columns = boundaries(target)
    before = rank(columns)
    columns.extend(push(cycle) for cycle in _cycles(edges(source)))
    return rank(columns) - before


def _simplicial_map(source, target, vertex_map):
    source, target = maximal(source), maximal(target)
    images = {}
    for face in source:
        for v in face:
            if v not in vertex_map:
                raise ValueError(f"Missing image of vertex {v!r}")
            images[v] = vertex_map[v]
        mapped = {images[v] for v in face}
        if not any(mapped.issubset(f) for f in target):
            raise ValueError(f"Target lacks image of source face {face!r}")

    def push(cycle):
        chain = set()
        for u, v in cycle:
            a, b = images[u], images[v]
            if a != b:
                chain ^= {tuple(sorted((a, b)))}
        return chain

    return source, target, push


def map_cycle(source, target, vertex_map, vertices):
    """Push a simple source rim (vertices once in cyclic order) as in map_rank.

    Return sorted image edges over F₂. Status 'boundary' gives a triangle
    filling (empty for complete cancellation), 'nonzero' gives edge marks
    odd on the image and even on each target triangle. A missing source
    edge gives 'absent'. Unused lists are empty.
    """
    source, target, push = _simplicial_map(source, target, vertex_map)
    rim = _rim(vertices)
    if not rim <= edges(source):
        return dict(status="absent", edges=[], filling=[], marks=[])
    chain = push(rim)
    image = sorted(chain)
    filling = set()
    if chain:
        # With no preferred edges every pivot is the largest edge of its column.
        _, basis = _reduce_triangles(set(), set(), _triangles(target))
        while chain:
            pivot = max(chain)
            if pivot not in basis:
                marks = _marks(pivot, {p: col for p, (col, _) in basis.items()})
                return dict(status="nonzero", edges=image, filling=[], marks=marks)
            column, patch = basis[pivot]
            chain ^= column
            filling ^= patch
    return dict(status="boundary", edges=image, filling=sorted(filling), marks=[])


def _validate_inclusion(source, target):
    for face in source:
        if not any(set(face).issubset(f) for f in target):
            raise ValueError(f"Target lacks source face {face!r}")


def endpoint_relations(a, lower, b, upper):
    """Dimensions of relations on H₁(A) × H₁(B) over F₂, for facet families.

    A ← lower → B gives pairs with a common preimage. A → upper ← B
    gives pairs with equal images. Return both dimensions and the latter
    minus the former. As for inclusion, use shared sortable vertex labels.
    Raise ValueError if any of the four inclusions fails.
    """
    a, lower, b, upper = map(maximal, (a, lower, b, upper))
    for endpoint in (a, b):
        _validate_inclusion(lower, endpoint)
        _validate_inclusion(endpoint, upper)

    # Tag the two edge spaces separately. Each lower cycle contributes
    # one column with both copies, modulo independent endpoint fillings.
    columns = [{(side, e) for e in boundary}
               for side, endpoint in enumerate((a, b)) for boundary in boundaries(endpoint)]
    before = rank(columns)
    columns.extend({(side, e) for side in (0, 1) for e in cycle}
                   for cycle in _cycles(edges(lower)))
    common = rank(columns) - before

    # In upper the labels coincide. Equal images form the kernel of the
    # sum map, whose image is spanned by cycles from either endpoint.
    columns = boundaries(upper)
    before = rank(columns)
    for endpoint in (a, b):
        columns.extend(_cycles(edges(endpoint)))
    equal = betti1(a) + betti1(b) - (rank(columns) - before)
    return dict(common_preimage=common, equal_image=equal, difference=equal - common)


def endpoint_contributions(a, lower, b, upper):
    """Extend endpoint_relations with the intermediate dimension and two gaps.

    Below counts pairs gained by enlarging lower to A ∩ B. Above counts
    pairs gained by enlarging A ∪ B to upper. Both gains are dimensions
    over F₂ and sum to difference. Inputs may be one-shot facet families.
    """
    a, b = maximal(a), maximal(b)
    result = endpoint_relations(a, lower, b, upper)
    # Every common face lies in a facet from each side, possibly different.
    intersection = (set(x).intersection(y) for x in a for y in b)
    middle = endpoint_relations(a, intersection, b, a + b)
    # Splitting a union filling gives a common cycle in the intersection.
    assert middle["difference"] == 0
    dimension = middle["common_preimage"]
    below = dimension - result["common_preimage"]
    above = result["equal_image"] - dimension
    assert below >= 0 and above >= 0 and below + above == result["difference"]
    return dict(result, intermediate=dimension, below=below, above=above)


def _inclusion(source, target):
    source, target = maximal(source), maximal(target)
    _validate_inclusion(source, target)
    old_edges = edges(source)
    kernel, basis = _reduce_triangles(old_edges, _triangles(source), _triangles(target))
    # Clearing source pivots leaves a unique representative on free edges.
    return dict(rank=betti1(source) - len(kernel), kernel=kernel), old_edges - basis.keys()


def _reduce_triangles(old_edges, old, triangles):
    """Return new boundaries on old_edges and the full basis with fillings."""
    basis = {}
    kernel = []

    # Seed with source boundaries. Try direct fillings before patches.
    def order(t):
        return (t not in old, len(set(combinations(t, 2)) - old_edges), t)

    for triangle in sorted(triangles, key=order):
        column = set(combinations(triangle, 2))
        filling = {triangle}
        while column:
            # Eliminate every outside edge before pivoting on a source edge.
            pivot = max(column - old_edges or column)
            if pivot not in basis:
                basis[pivot] = column, filling
                if triangle not in old and pivot in old_edges:
                    kernel.append(dict(cycle=sorted(column), filling=sorted(filling)))
                break
            boundary, chain = basis[pivot]
            column ^= boundary
            filling ^= chain
    return kernel, basis


def _rim(vertices):
    walk = tuple(vertices)
    if len(walk) < 3 or len(set(walk)) != len(walk):
        raise ValueError("Expected at least three distinct vertices without repeats")
    return {tuple(sorted((walk[i - 1], v))) for i, v in enumerate(walk)}


def _cycle_faces(facets, vertices, exclude):
    """Keep the full edge set and omit only specified triangle columns."""
    rim = _rim(vertices)
    omitted = set()
    for triple in exclude:
        triangle = tuple(sorted(triple))
        if len(triangle) != 3 or len(set(triangle)) != 3:
            raise ValueError("Expected three distinct vertices per excluded triangle")
        omitted.add(triangle)
    facets = maximal(facets)
    pairs = edges(facets)
    if not rim <= pairs:
        return None
    return rim, pairs, _triangles(facets) - omitted


def cycle_cocycle(facets, vertices, *, exclude=()):
    """Return sorted edges detecting a simple cyclic walk over F₂, or None
    for a missing or bounding rim. The support need not be minimal.
    Exclude unordered triangles as in cycle_filling.
    """
    faces = _cycle_faces(facets, vertices, exclude)
    if faces is None:
        return None
    rim, _, triangles = faces
    basis = _basis(_boundary_columns(triangles))
    # Clear leading pivots until the largest remaining edge is free.
    while rim and max(rim) in basis:
        rim ^= basis[max(rim)]
    if not rim:
        return None
    return _marks(max(rim), basis)


def _marks(free_edge, basis):
    # Mark that free edge alone among free edges. Each pivot is larger
    # than its other terms, so force even parity in increasing order.
    marks = {free_edge}
    for pivot in sorted(basis):
        if len(marks & basis[pivot]) % 2:
            marks.add(pivot)
    return sorted(marks)


def verify_cocycle(facets, vertices, marks, *, exclude=()):
    """Check distinct unordered marks against the rim and every triangle
    retained under the exclusions of cycle_filling.
    """
    faces = _cycle_faces(facets, vertices, exclude)
    if faces is None:
        return False
    rim, pairs, triangles = faces
    marked = set()
    for pair in marks:
        edge = tuple(sorted(pair))
        if edge not in pairs or edge in marked:
            return False
        marked.add(edge)
    return len(marked & rim) % 2 == 1 and all(
        len(marked & boundary) % 2 == 0 for boundary in _boundary_columns(triangles))


def cycle_filling(facets, vertices, *, exclude=()):
    """Check a simple rim over F₂. List sortable vertices once in cyclic order.

    Omit unordered triangle triples from the boundary matrix only. Missing
    triples have no effect. Return status 'absent' for a missing rim edge,
    'nonzero' for a surviving class, or 'boundary' with a sorted filling
    (not necessarily shortest). Otherwise the filling list is empty.
    """
    faces = _cycle_faces(facets, vertices, exclude)
    if faces is None:
        return dict(status="absent", filling=[])
    rim, _, triangles = faces
    # A simple rim has just one nonempty binary cycle, so any kernel
    # generator of its inclusion into the retained two-skeleton fills it.
    kernel, _ = _reduce_triangles(rim, set(), triangles)
    if kernel:
        return dict(status="boundary", filling=kernel[0]["filling"])
    return dict(status="nonzero", filling=[])


def triangle_class(facets, vertices):
    """Test the named cycle against *all* triangle boundaries in the complex."""
    vertices = set(vertices)
    if len(vertices) != 3:
        raise ValueError("Expected three distinct vertices")
    cycle = set(combinations(sorted(vertices), 2))
    facets = maximal(facets)
    if not cycle <= edges(facets):
        return "absent"
    columns = boundaries(facets)
    return "boundary" if rank(columns + [cycle]) == rank(columns) else "nonzero"


def passage_choices(passages, partners, requirements, requests, *, verdicts=False):
    """Find citations for one witness across (signed claim, partner key) requests.

    Passages and partners map names to sets of direct grants. Supply
    theory.supports(...).requirements over the combined grant vocabulary.
    By default both sides must contain the same whole minimal support.
    With verdicts=True each side may use a different support for the claim.

    eligible maps each request to its qualifying passage names. missing
    contains requests with no qualifying passage. fixed contains names
    that satisfy every request, hence all names for an empty request list.
    With passages available, empty fixed and empty missing together mean
    the requests are individually feasible but incompatible.
    """
    from .theory import compatible

    eligible = {}
    for claim, partner in requests:
        grants = partners[partner]
        supports = requirements.get(claim, ())
        options = [s for s in supports if s <= grants]
        if verdicts and options:
            options = supports
        eligible[claim, partner] = frozenset(
            name for name, facts in passages.items() if any(s <= facts for s in options))

    missing = frozenset(key for key, names in eligible.items() if not names)
    families = [[{"passage": name} for name in names] for names in eligible.values()]
    fixed = (frozenset(dict(row)["passage"] for row in compatible(families))
             if families else frozenset(passages))
    return dict(eligible=eligible, missing=missing, fixed=fixed)


def _suppliers(grants, support):
    return [name for name, facts in grants.items() if support <= facts]


def passage_supports(passages, partners, requirements):
    """Attribute each minimal support available to the union of the passages.

    As in passage_choices, map passage and partner names to direct grant
    sets and supply theory.supports(...).requirements for the full vocabulary.
    Pass only the partners to compare against the union.

    Both inherited and distributed map (signed claim, sorted premise tuple)
    to the passages and partners supplying that whole support. Distributed
    means no single passage supplies it. Keep even supports with no partner.
    """
    pooled = frozenset().union(*passages.values())
    result = dict(inherited={}, distributed={})
    for claim, supports in requirements.items():
        for support in supports:
            if support <= pooled:
                names = frozenset(_suppliers(passages, support))
                kind = "inherited" if names else "distributed"
                result[kind][claim, tuple(sorted(support))] = dict(
                    passages=names, partners=frozenset(_suppliers(partners, support)))
    return result


def passage_union(passages, partners):
    """Compare separate passages with their union under the registered rules.

    Map labels to direct grant sets. gained contains new signed conclusions,
    agreements_gained the (partner, sign) pairs also proved independently.
    Shared supports are (partner, sign, sorted premise tuple) triples. The
    baseline allows a different single passage for each complete support.
    Pure union cannot lose a support.

    For each partner, selections gives all inclusion-minimal passage sets
    retaining every sign proved from common grants, allowing a change of
    proof. The empty selection suffices for no common grounds. Intended for
    small passage families, since the search can be exponential.
    """
    from .corpus import RULES
    from .theory import closure, minimal, supports

    pooled = frozenset().union(*passages.values())
    separate = frozenset().union(*(closure(g) for g in passages.values()))
    gained = closure(pooled) - separate
    agreements = {(key, sign) for key, grants in partners.items()
                  for sign in gained & closure(grants)}

    def shared(rows):
        return {(key, sign, premises) for (sign, premises), row in rows.items()
                for key in row["partners"]}

    routes = passage_supports(passages, partners, supports(pooled).requirements)
    before = shared(routes["inherited"])
    after = before | shared(routes["distributed"])

    selections = {}
    for key, grants in partners.items():
        common = closure(pooled & grants)
        # In the acyclic program the roots generate this closure and must
        # occur directly in every selection that recovers it.
        roots = common - {rule.conclusion for rule in RULES.values()
                          if common.issuperset(rule.premises)}
        suppliers = (_suppliers(passages, {root}) for root in roots)
        choices = frozenset({frozenset()})
        for names in sorted(suppliers, key=len):
            # Any later extension of a superset can also extend its subset.
            choices = minimal(choice | {name} for choice in choices for name in names)
        selections[key] = choices
    return dict(gained=gained, agreements_gained=agreements, selections=selections,
                supports_gained=after - before, supports_lost=before - after,
                supports_retained=before & after)


def complex_data(grants, requirements):
    routes = [dict(leaves=sorted(s), witnesses=_suppliers(grants, s))
              for s in ordered(requirements)]
    facets = maximal(r["witnesses"] for r in routes)
    return dict(routes=routes, facets=list(map(list, facets)),
                edges=sorted(edges(facets)), betti1=betti1(facets))


def _transpose(columns):
    """Maximal nonempty sets of column indices occurring in a single row."""
    rows = {}
    for i, column in enumerate(columns):
        for item in column:
            rows.setdefault(item, []).append(i)
    return maximal(rows.values())


def collapse(facets):
    """Record elementary collapses of free codimension-one faces.

    A residual graph certifies the homotopy type. A higher-dimensional
    remainder is deliberately left unclassified. Isolated vertices stay.
    """
    current = maximal(facets)
    steps = []
    while True:
        free = next(((f, t) for t in current if len(t) > 1
                     for f in combinations(t, len(t) - 1)
                     if all(u == t or not set(f).issubset(u) for u in current)), None)
        if free is None:
            break
        f, t = free
        steps.append(free)
        rest = [u for u in current if u != t]
        rest.extend(u for u in combinations(t, len(f)) if u != f)
        current = maximal(rest)
    return dict(steps=steps, remainder=current)


def _claim_supports(requirements, questions):
    for q in dict.fromkeys(questions):
        yield q, ordered({frozenset(s) for s in requirements[q]})


def _labelled_relations(left, right, requirements, questions):
    """Compute the original square and both intermediate relations together."""
    if left.keys() != right.keys():
        raise ValueError("Expected the same witnesses at both endpoints")
    pooled = {k: left[k] | right[k] for k in left}
    a, b, lower, upper = [], [], [], []
    fixed, combined = [], []
    for _, supports in _claim_supports(requirements, questions):
        # Keep all routes until the labels have been compared. Even a
        # contained supplier set may be the only one with a matching label.
        xs = [set(_suppliers(left, s)) for s in supports]
        ys = [set(_suppliers(right, s)) for s in supports]
        a.extend(xs)
        b.extend(ys)
        for x, y in zip(xs, ys):
            lower.append(x & y)
            combined.append(x | y)
        fixed.extend(x & y for x in xs for y in ys if x and y)
        upper.extend(_suppliers(pooled, s) for s in supports)

    result = endpoint_contributions(a, lower, b, upper)
    return result, endpoint_relations(a, fixed, b, combined)


def labelled_contributions(left, right, requirements, questions):
    """Refine endpoint_contributions for two records of the same witnesses.

    Supply theory.supports(...).requirements on the combined grant vocabulary
    under fixed rules. Lower and upper use pointwise intersection and union
    of direct grants. fixed_claim is the common-preimage dimension allowing
    different supports for the same signed question across endpoints.
    support_change and claim_change split below in that order.
    """
    result, middle = _labelled_relations(left, right, requirements, questions)
    dimension = middle["common_preimage"]
    support_change = dimension - result["common_preimage"]
    claim_change = result["intermediate"] - dimension
    assert support_change >= 0 and claim_change >= 0
    assert support_change + claim_change == result["below"]
    return dict(result, fixed_claim=dimension, support_change=support_change,
                claim_change=claim_change)


def upper_contributions(left, right, requirements, questions):
    """Refine above in endpoint_contributions, with labelled_contributions inputs.

    combined_suppliers is the equal-image dimension after uniting suppliers
    of each fixed signed claim and minimal support across the two records.
    supplier_gain measures the increase over the union of endpoint complexes.
    premise_gain is the further increase from pooling each witness's grants.
    """
    result, middle = _labelled_relations(left, right, requirements, questions)
    dimension = middle["equal_image"]
    supplier_gain = dimension - result["intermediate"]
    premise_gain = result["equal_image"] - dimension
    assert supplier_gain >= 0 and premise_gain >= 0
    assert supplier_gain + premise_gain == result["above"]
    return dict(result, combined_suppliers=dimension, supplier_gain=supplier_gain,
                premise_gain=premise_gain)


def dowker(grants, requirements, questions):
    """Dual of the document complex, with one column per realised labelled support.

    The full dual retains equal and contained supplier sets. For the facet
    nerve we use one representative per maximal supplier set. Nerve indices
    refer to the cover, whose entries in turn index the complete columns.
    """
    columns = []
    for q, supports in _claim_supports(requirements, questions):
        for support in supports:
            witnesses = tuple(sorted(_suppliers(grants, support)))
            if witnesses:
                columns.append(dict(claim=q, leaves=sorted(support), witnesses=witnesses))
    suppliers = [entry["witnesses"] for entry in columns]
    facets = maximal(suppliers)
    cover = [suppliers.index(f) for f in facets]
    nerve = _transpose(facets)
    dual = _transpose(suppliers)
    if betti1(facets) != betti1(dual) or betti1(dual) != betti1(nerve):
        raise ValueError("Document, support and facet calculations disagree")
    return dict(columns=columns, dual=dual, cover=cover, nerve=nerve,
                betti1=betti1(nerve), **collapse(nerve))


def dowker_comparison(grants, requirements, questions):
    """Compare the full Dowker dual with agreement on verdicts over F₂.

    Use dowker's inputs with sortable claims. Both facet families and the
    inclusion_basis certificates use (claim, sorted tuple of leaves) vertices.
    On verdicts a witness carries every realised label for each conclusion
    it reaches through the supplied requirements.
    """
    data = dowker(grants, requirements, questions)
    labels = [(c["claim"], tuple(c["leaves"])) for c in data["columns"]]
    grounds = maximal(tuple(labels[i] for i in face) for face in data["dual"])
    by_claim = {}
    for label in labels:
        by_claim.setdefault(label[0], set()).add(label)
    # Expanding a contained row still gives a contained row, so the full
    # dual's maximal faces suffice even when several columns share suppliers.
    verdicts = maximal(set().union(*(by_claim[q] for q, _ in face)) for face in grounds)
    return dict(grounds=grounds, verdicts=verdicts, **inclusion_basis(grounds, verdicts))


def components(facets):
    """Include isolated vertices, omitting empty faces even from iterators."""
    groups = []
    for face in facets:
        part = set(face)
        if not part:
            continue
        rest = []
        for group in groups:
            if group & part:
                part.update(group)
            else:
                rest.append(group)
        groups = rest + [part]
    return sorted(sorted(group) for group in groups)


def _intersections(left, right):
    return (set(a).intersection(b) for a in left for b in right)


def incidence(left, right):
    """The component map in Mayer–Vietoris. Parallel edges must stay distinct."""
    left, right = maximal(left), maximal(right)
    sides = [components(faces) for faces in (left, right)]
    places = [{x: i for i, xs in enumerate(side) for x in xs} for side in sides]
    shared = components(_intersections(left, right))
    columns = [{(i, lookup[group[0]]) for i, lookup in enumerate(places)} for group in shared]
    return dict(components=sides, intersection=shared, kernel=len(shared) - rank(columns))


def triple_parity(x, y, z):
    """Image on H₁ over F₂ when each grounds family becomes a simplex.

    Supply three finite facet families on shared sortable labels, including
    isolated suppliers as singletons. Each target simplex uses all vertices
    of its own family. Rank one gives sorted source cycle edges and target
    marks odd on that cycle and even on every target triangle. Rank zero
    leaves both lists empty, even if the target has a class of its own.
    """
    families = [list(map(frozenset, family)) for family in (x, y, z)]
    a, b, c = (set().union(*family) for family in families)
    # The nerve of the three simplices has H₁ only for a hollow triangle.
    if a & b and b & c and c & a and not a & b & c:
        # Cut A at its contact with B. Neither B nor C contains a cut edge.
        marks = {tuple(sorted((u, v))) for u in a & b for v in a - b}
        pairs = edges(face for family in families for face in family)
        for cycle in _cycles(pairs):
            if len(cycle & marks) % 2:
                return dict(rank=1, cycle=sorted(cycle), marks=sorted(marks))
    return dict(rank=0, cycle=[], marks=[])


def component_map(x, y, z, *, allow_internal=False):
    """Certify H₁(X ∪ Y ∪ Z) → H₁(Δ(vertices X) ∪ Y ∪ Z) over F₂.

    Supply three facet families on shared sortable labels. X must have
    vanishing H₁, Y and Z must be simplices, and the three vertex sets
    must meet pairwise with empty triple intersection. Each contact
    indexes an X component and names its target intersection component.
    by_component[i]["Y"] and ["Z"] list the vertex lists of contacts
    on each side, including empty lists for sides the component misses.
    Source, target, rank (image), kernel and cokernel are dimensions.

    With allow_internal=True, drop only the vanishing H₁ requirement.
    The extra field internal counts independent classes from X still
    present after adjoining Y and Z. All lie in the reported kernel.
    """
    x, y, z = map(maximal, (x, y, z))
    if len(y) != 1 or len(z) != 1:
        raise ValueError("Y and Z must each be a nonempty simplex")
    a, b, c = set().union(*x), set(y[0]), set(z[0])
    if not (a & b and a & c and b & c) or a & b & c:
        raise ValueError("Expected pairwise contacts and no triple contact")
    internal = betti1(x)
    if internal and not allow_internal:
        raise ValueError("X must have vanishing first homology")
    if internal:
        # Exactness kills only the image of intersection cycles in X.
        internal -= inclusion(_intersections(x, y + z), x)["rank"]

    info = incidence(x, y + z)
    groups = info["components"][0]
    location = {v: i for i, group in enumerate(groups) for v in group}
    contacts = []
    by_component = [dict(Y=[], Z=[]) for _ in groups]
    for vertices in info["intersection"]:
        i = location[vertices[0]]
        side = "Y" if vertices[0] in b else "Z"
        contacts.append(dict(vertices=vertices, component=i, side=side))
        by_component[i][side].append(vertices)
    # A pair in one X component maps to the target generator iff
    # its contacts land on opposite sides of the hollow triangle.
    image = int(any(row["Y"] and row["Z"] for row in by_component))
    source = info["kernel"] + internal
    result = dict(components=groups, contacts=contacts, by_component=by_component,
                  source=source, target=1,
                  rank=image, kernel=source - image, cokernel=1 - image)
    if allow_internal:
        result["internal"] = internal
    return result


def census(families):
    """Sparse list of the nonzero ranks, with a check on the single-complex hypothesis."""
    # Both the hypothesis check and every pair need the same vertices.
    families = {q: tuple(map(tuple, faces)) for q, faces in families.items()}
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
    """Compare the full union and its restriction to keys.

    Each family and each facet may be a finite one-shot iterable.
    Normalize both sides before reusing them for incidence and boundaries.
    """
    left, right = (maximal(families[q]) for q in pair)
    info = incidence(left, right)
    n = betti1(left + right)
    if n != info["kernel"]:
        raise ValueError("Component calculation disagrees with simplicial boundaries")
    witnesses = frozenset(keys)
    restricted = [maximal(witnesses.intersection(f) for f in side) for side in (left, right)]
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
