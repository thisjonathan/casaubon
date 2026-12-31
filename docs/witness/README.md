# Check a proposed finite map

The creed attributed to Constantinople in 381 speaks of the Son begotten
of the Father and the Spirit proceeding from the Father. If we draw
both links of origin as arrows from the Father, can one arrow stand
for both?

In the fork `p`, call the Father 0, the Son 1 and the Spirit 2.
The map `fold` keeps 0 and 1 and sends 2 to 1. **Replace both ends of
each arrow and look up the result.** Both `0 → 1` and `0 → 2` become
`0 → 1`, an arrow in `k`. The only name, `root`, still picks out 0.
We can still tell that an arrow leaves the Father, though we can
no longer tell which recipient it led to.

```python
from casaubon.explore import Model
from casaubon.witness import verify_homomorphism, verify_retraction

p = Model((0, 1, 2), {"E": {(0, 1), (0, 2)}}, {"root": 0})
k = Model((0, 1), {"E": {(0, 1)}}, {"root": 0})
fold = {0: 0, 1: 1, 2: 1}
verify_homomorphism(p, k, fold)
verify_retraction(p, k, fold)
```

The first check asks whether the map preserves names and facts
(a **homomorphism**). Here the retained arrow already belongs to
`p` and both endpoints stay fixed, so the fold also passes the
second check (**retraction**). Neither function searches. Each returns
`None` on success or raises `WitnessError`, a subclass of `ValueError`, at the
first failure.

## Check a JSON file

Run `python3 -B -m casaubon.witness` from the repository root.
[The search](../../casaubon/explore.py) proposes a fold and the
[verifier](../../casaubon/witness.py) checks it independently.
Each block lists the fixed vertices, any names and all nine
assignments from the original product.

In `Immediate, named` the [fork and chain](../patterns/README.md#reproduce-the-fourth-witness)
use a, b, c for 0, 1, 2. Pair each fork arrow (a → b or a → c)
with each chain arrow (a → b or b → c). Each product arrow must work in both positions.
For instance, pairing a → c with a → b gives (a,a) → (c,b).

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
No arrow touches the unnamed cell (a,c), so sending it to (c,c)
instead of the default (a,a) preserves all four product arrows.
Both maps fix all four retained cells.

The file supplies only the map. Search determines which vertices
to keep for each of the 17 bundled titles. For another retained set
or signature use the Python functions above.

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

Change only row 8 of `fold.json` to send (c,b) to (a,a). Appending
the original row to correct it leaves two images for one source.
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

The first failed tuple (row of vertices) identifies the assignments
involved. Several repairs may be possible.

A single map has phase `homomorphism`. A retraction checks `projection`,
then `inclusion` (each retained vertex goes back to itself in the
original), then `fixed_point` in retained vertex order (code `not_fixed`).
Both maps follow this order.

1. Check the mapping type, signatures, known arities by relation name and
   optional sort declarations (`mapping`, `signature`, `arity`, `sort_signature`).
2. Read keys in mapping iteration order (`extra`, `invalid_key`). Use an
   ordered mapping for reproducible selection among malformed keys.
3. Visit source vertices in model order. At each vertex check for a
   `missing` assignment, an image `outside` the target or a wrong `sort`.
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
singleton universe, unary row `(x,)`, name and map `{x: x}`. A fresh NaN
lies outside this singleton. This example concerns direct verification only.

## Read the certificates

The five [examples](../patterns/README.md) retain 2, 4, 9, 3 and 9 vertices
in order. Each product pairs a fork with a chain except for the inward
fork control. Binary `E` records immediate arrows or positive-length paths
in each factor. Where present, positive `Apart` requires differences in
both coordinates. An alignment word lists the chain positions paired
with fork names a, b, c.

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
both inputs have a solution. Yet (c,b) and (b,b) both fold to (b,b)
in the immediate example. We lose the reader’s choice of recipient
in the fork and with it the product’s ability to represent each
prescribed pair of answers uniquely. See [Patterns.agda](../../agda/Patterns.agda).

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
