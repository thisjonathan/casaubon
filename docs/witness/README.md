# Check a proposed finite map

The creed attributed to Constantinople in 381 speaks of the Son begotten
of the Father and the Spirit proceeding from the Father. If we draw
both links of origin as arrows from the Father, can one arrow stand
for both?

In Casaubon’s reading of the Exposition of the 150 (`381`), the
editors grant `begotten(word,father)` for the Son and
`proceeds(spirit,father)` for the Spirit. We choose to treat
generation and procession as a single relation `E`, drawing each arrow from
source to recipient. In the resulting fork `p`, 0 stands for the
Father, 1 for the Son, and 2 for the Spirit. Only the Father has
a name in the model, `root`.

The smaller diagram `k` keeps just `0 → 1`. The proposed map `fold`
keeps 0 and 1 and sends 2 to 1. **Replace both ends of each arrow
and look up the result.** Both `0 → 1` and `0 → 2` become `0 → 1`,
an arrow in `k`. The name `root` still picks out 0. We can still
tell that an arrow leaves the Father, but a reader following it
back to the creed can no longer tell which clause to cite.

```python
from casaubon.explore import Model
from casaubon.witness import verify_homomorphism, verify_retraction

p = Model((0, 1, 2), {"E": {(0, 1), (0, 2)}}, {"root": 0})
k = Model((0, 1), {"E": {(0, 1)}}, {"root": 0})
fold = {0: 0, 1: 1, 2: 1}
verify_homomorphism(p, k, fold)
verify_retraction(p, k, fold)
```

The first check verifies that `fold` preserves names and facts from
`p` to `k`. Such a map is a **homomorphism**. To establish that it
is also a **retraction**, the second function checks the return trip.
Including 0 and 1 in `p` under their own numbers preserves `root`
and the arrow `0 → 1`. Folding them back into `k` leaves both fixed.

Neither function searches for a map. Both calls here return `None`,
which means the proposed map passed. At the first failure either
function raises `WitnessError`, a subclass of `ValueError`.

## Check a JSON file

Run `python3 -B -m casaubon.witness` from the repository root with
Python 3.10 or newer. For each of the 17 bundled titles,
[the search](../../casaubon/explore.py) chooses which vertices to
keep and proposes a fold. The [verifier](../../casaubon/witness.py)
checks the fold independently. The map from the full diagram to
the retained part is the **projection**. Each block lists the fixed
vertices, any names, and all nine assignments from the original product.

Where do the nine vertices come from? In `Immediate, named` we compare
the [fork and chain](../patterns/README.md#reproduce-the-fourth-witness).
The letters a, b, and c take the place of 0, 1, and 2 in the fork.
We pair each fork vertex with each position in an imagined chain
a → b → c. These nine pairs are the vertices of the **product**.
Here all three positions have names. The name a picks out (a,a),
b picks out (b,b), and c picks out (c,c).

Each fork arrow (a → b or a → c) combines with each chain arrow
(a → b or b → c), giving four product arrows in all. For instance,
pairing a → c with a → b gives (a,a) → (c,b).

The report’s `(c,b) -> (b,b)` tells us where the fold sends (c,b).
To see what happens to the arrow **into** (c,b), we also need the
assignment for (a,a). It stays fixed, so the arrow becomes
(a,a) → (b,b). This arrow belongs to the retained diagram because
a → b occurs in both inputs and the fold keeps both pairs.

Can we change an assignment and still pass? With `--check`, the
search still determines which vertices to keep, but the file supplies
the map. For another retained set or signature, use the Python
functions above.

Copy a title exactly as printed before the first ` |` in the default report.
For `Immediate, named`, save this alternative projection as `fold.json`.

```json
[
  [["a","a"],["a","a"]], [["a","b"],["a","b"]], [["a","c"],["c","c"]],
  [["b","a"],["a","a"]], [["b","b"],["b","b"]], [["b","c"],["c","c"]],
  [["c","a"],["a","a"]], [["c","b"],["b","b"]], [["c","c"],["c","c"]]
]
```

```sh
python3.12 -B -m casaubon.witness --check 'Immediate, named' fold.json
```

Expect `Immediate, named | retraction verified (minimality unchecked)`.
Row 3 sends (a,c) to (c,c) in place of the default (a,a). No arrow
touches (a,c), and no name picks it out. The change therefore leaves
the images of all four arrows and all three names intact. Both maps
fix all four retained cells, including the unnamed (a,b).

Supply a JSON array of `[source, image]` rows. Each vertex is a pair
of strings, fork first, partner second. Include all nine sources
exactly once in any order, even fixed and isolated vertices. Images
may repeat. Use UTF-8 and at most 65,536 characters including whitespace.
Longer inputs fail even after a complete witness.

Invalid input gives a diagnostic on stderr and exit status 2. Use
`--check TITLE FILE` at most once per invocation. Repeating it, even
with identical arguments, exits with status 2 before opening any input.

```python
from pathlib import Path
from casaubon.witness import verify_json

verify_json("Immediate, named", Path("fold.json").read_text(encoding="utf-8"))
```

`verify_json(title, text)` takes JSON text with the same character limit.
It returns `None` on success. Catch `ValueError` for invalid titles or data.
It checks each row’s shape and then checks for a repeated source
in file order. Only after all rows pass does it call `verify_retraction`.

## Did the second row change the assignment?

Unlike (a,c), the pair (c,b) receives an arrow. Suppose we change
only row 8 of `fold.json` to send (c,b) to (a,a), then try to undo
the change by appending the original row. Does the later assignment
replace the earlier one?

The checker rejects the first duplicate even if the images agree.
It leaves the file unchanged and stdout empty. For the competing
rows the diagnostic on stderr ends with

```text
assignment 10: duplicate source ('c', 'b') with conflicting images (assignment 8: ('a', 'a'), assignment 10: ('b', 'b'))
```

If row 10 simply repeats row 8, the diagnostic instead says
`with the same image (assignments 8 and 10: ('a', 'a'))`. In either
case `--check` exits with status 2 before checking target membership.

In Python, `verify_json` records both proposals on `WitnessError`.
Here are the competing rows on their own.

```python
from casaubon.witness import WitnessError, verify_json

proposal = '[[["c","b"],["a","a"]],[["c","b"],["b","b"]]]'
try:
    verify_json("Immediate, named", proposal)
except WitnessError as error:
    assert (error.phase, error.code) == ("input", "duplicate_source")
    assert error.vertex == ("c", "b")
    assert (error.first_index, error.repeated_index) == (1, 2)
    assert error.first_image == ("a", "a")
    assert error.repeated_image == ("b", "b")
```

The indices count assignments from one, regardless of line breaks.
Removing row 8 from the full file restores the verified map. Removing
row 10 also resolves the duplicate, but leaves an arrow to check.

## Inspect the first failure

Trace (a,a) → (c,b) again. Row 8 sends the second endpoint to (a,a)
while the first stays fixed. The result would be a **loop**, an arrow
from (a,a) to itself. The retained diagram has none.

Making the same change to the default projection gives both the
original arrow and its required image in the error fields.

```python
from casaubon.explore import core, examples
from casaubon.witness import WitnessError, verify_retraction

_, board = list(examples())[1]
kept, projection = core(board)
verify_retraction(board, kept, projection)
a = ("a", "a")
try:
    verify_retraction(board, kept, projection | {("c", "b"): a})
except WitnessError as error:
    assert (error.phase, error.code) == ("projection", "lost_tuple")
    assert (error.symbol, error.row) == ("E", (a, ("c", "b")))
    assert error.image == (a, a)
    assert error.image not in kept.relations[error.symbol]
```

Here `row` is a tuple of vertices in the relation `E`. Its two
endpoints lead us back to assignments 1 and 8 in the file. Since
(a,a) must stay fixed, we need to change assignment 8. In general,
several repairs may be possible.

A single map has phase `homomorphism`. A retraction checks `projection`,
then `inclusion` (each retained vertex goes back to itself in the
original), then `fixed_point` in retained vertex order (code `not_fixed`).
Both maps follow this order.

1. Check the mapping type, signatures, known arities by relation name, and
   optional sort declarations (`mapping`, `signature`, `arity`, `sort_signature`).
2. Read keys in mapping iteration order (`extra`, `invalid_key`). Use an
   ordered mapping for reproducible selection among malformed keys.
3. Visit source vertices in model order. At each vertex check for a
   `missing` assignment, an image `outside` the target, or a wrong `sort`.
   An unhashable image such as `memoryview(bytearray())` gives `outside`
   even if a later vertex lacks an assignment.
4. Check names in lexical order (`moved_name`), then facts by relation
   name and lexicographic tuples of source vertex indices (`lost_tuple`).
   Legacy single-sort models with non-string names use name insertion order.

Read `vertex` and `image` for assignments or `row` and `image` for facts.
`symbol` names the constant or relation. For `moved_name` and
`not_fixed`, `expected` gives the required vertex. For `sort` and
`arity`, `expected` and `actual` give source and target labels or arities.

Branch on `code` because `None`, the default for unused fields, can
itself be a vertex. If formatting fails, the message gives phase and
code while the fields retain the original objects, even a tuple with
an integer exceeding Python’s decimal conversion limit.

## Which symbol is missing?

An empty table for `E` declares a relation even when there are no vertices.
If the target omits `E`, the empty map fails before the verifier looks for
tuples to preserve.

```python
from casaubon.explore import Model
from casaubon.witness import WitnessError, verify_homomorphism

a = Model((), {"E": set()}, arities={"E": 2})
b = Model((), {})
try:
    verify_homomorphism(a, b, {})
except WitnessError as error:
    assert (error.phase, error.code) == ("homomorphism", "signature")
    assert (error.symbol_kind, error.symbol) == ("relation", "E")
    assert error.expected is True and error.actual is False
```

For `signature`, `expected` and `actual` record presence in source
and target. Reversing the models reverses the flags. A retraction
reports this during `projection`.

The verifier checks constants (`symbol_kind == "constant"`) before
relations (`"relation"`), choosing the lexically first unshared key
within each kind. If either model has non-string constant keys,
which may be incomparable, it checks unshared constants in insertion
order, source before target.

Only `signature` sets `symbol_kind`. Once the keys agree, the verifier
compares known arities (numbers of places in a row). A mismatch gives
`arity`, even for empty tables with explicit declarations. An undeclared
empty table leaves the arity unknown.

## Check sorts explicitly

Even a vertex that occurs in no fact can have a specified kind, or
**sort**. Here the proposed merge sends person 2 to text 1. Only
the sort rules it out. Both checks accept the same pair of vertex
dictionaries as [distinguish](../explore/README.md#specify-sorts).

```python
from casaubon.explore import Model
from casaubon.witness import WitnessError, verify_homomorphism

m = Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 0)}})
kinds = {0: "person", 1: "text", 2: "person"}
proposal = {0: 0, 1: 1, 2: 1}
verify_homomorphism(m, m, proposal)
try:
    verify_homomorphism(m, m, proposal, sorts=(kinds, kinds))
except WitnessError as error:
    assert (error.code, error.vertex, error.image) == ("sort", 2, 1)
    assert (error.expected, error.actual) == ("person", "text")
```

Each dictionary must cover exactly its model’s vertices with nonblank
string labels. Names must be nonblank strings with matching sorts.
Each relation position needs one sort across all rows on both sides.
Empty tables supply no argument sorts.
Invalid declarations give `sort_signature` before assignments are checked.
Inclusion reverses the dictionaries. Omitting `sorts` keeps the single-sort
check. Product and core search remain single-sort.

Run `python3.12 -B -m unittest tests.test_witness_explain tests.test_witness`
to check the examples and failure order.

## What passes

Use valid finite [models](../patterns/README.md) and a Python mapping.
Match the constant and relation keys and all arities known on both sides.

Every source vertex needs one hashable target vertex as its image. Extra
keys fail. Dictionary lookup enforces hashability even for an empty
signature. For example, if the sole vertex is `x = frozenset()`, then
`{x: x}` passes and `{x: set()}` fails. The mutable set compares equal to
the vertex but cannot serve as a dictionary key or in a set of facts.

Each named vertex must map to that name’s value in the target.
Apply the arrow test to every positive fact, replacing each entry
in order and looking up the resulting tuple in the same relation.
Even a true nullary relation (no arguments) requires its row `()`
in the target. Vertices may merge. For a retraction, identity inclusion
must also preserve names and facts. Fixing every retained vertex
ensures that the projection reaches them all, giving the exact image.

Name and fixed-point checks recognize object identity before equality.
If the model admits `x = float("nan")`, use that same object in the
singleton universe, unary row `(x,)`, name, and map `{x: x}`. A fresh NaN
lies outside this singleton. This example concerns direct verification only.

## Read the certificates

The five [examples](../patterns/README.md) retain 2, 4, 9, 3, and 9 vertices
in order. Each product pairs a fork with a chain except for the inward
fork control. Binary `E` records immediate arrows or positive-length paths
in each factor. Where present, positive `Apart` requires differences in
both coordinates. An alignment word lists the chain positions paired
with fork names a, b, and c. The table gives the number of vertices
retained under each alignment. Reading down a column keeps the names
fixed while allowing paths to count as arrows.

| Alignment | abc | acb | bac | bca | cab | cba |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Immediate | 4 | 4 | 3 | 3 | 4 | 4 |
| Reachability | 3 | 3 | 3 | 3 | 4 | 4 |

In the immediate abc alignment, a points to c in the fork and b
points to c in the chain. Only (a,b) points to the fixed (c,c),
so the fold must keep this fourth vertex alongside the three names.
With reachability, the chain’s path a → b → c lets the named (a,a)
serve as predecessor too. Three vertices now suffice.

Projection and inclusion carry solutions to lists of positive facts
and equalities both ways. The retained diagram thus tells us whether
both inputs have a solution. For example, in `Immediate, named`
we still know that a points somewhere. Suppose we also want
to recover a reader’s choice of a → c in the fork and a → b in
the chain. The two possible recipients of arrows from (a,a),
(c,b) and (b,b), both fold to (b,b). Reading back the first coordinate
now gives the Son where the reader chose the Spirit.

In the full product each prescribed pair of solutions determines
exactly one joint solution. With the same coordinate projections,
the retained diagram has **no** solution for that particular pair,
since it lacks (c,b). For any pair that survives, the two coordinates
still determine the joint solution uniquely.
See [Patterns.agda](../../agda/Patterns.agda).

## Minimality is a separate test

Leaving all three vertices of the opening fork in place also passes.
This identity map shows why the command leaves minimality unchecked.

Run `python3 -B -m unittest -v tests.test_witness` for an independent
check on all 17 retained binary graphs. For each graph the test tries
every assignment back into that graph with names fixed, pruning only
when a fully assigned fact fails. Before pruning the largest bound
is 9⁹ maps per graph. Every surviving map (endomorphism) reaches every
vertex. A smaller retract would contradict this result, since folding
onto it and including it back would miss the vertices dropped by the fold.
