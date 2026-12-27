# Check a proposed finite map

Run `python3 -B -m casaubon.witness` from the repository root. Each block
lists the fixed vertices, any names and all nine assignments from the
original product. [The search](../../casaubon/explore.py) proposes a
retraction. The [verifier](../../casaubon/witness.py) checks it independently.
Use the two functions directly to check your own proposal without a search.
Each returns `None` on success or raises `WitnessError`, a subclass of
`ValueError`, for the first failed obligation.

```python
from casaubon.explore import Model
from casaubon.witness import verify_homomorphism, verify_retraction

p = Model((0, 1, 2), {"E": {(0, 1), (0, 2)}}, {"root": 0})
k = Model((0, 1), {"E": {(0, 1)}}, {"root": 0})
fold = {0: 0, 1: 1, 2: 1}
verify_homomorphism(p, k, fold)
verify_retraction(p, k, fold)
```

## Check a JSON file

Use `--check TITLE FILE` at most once per invocation. Repeating it, even
with the same title and file, exits with status 2 before opening any input.
Run the command separately for each proposal.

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
The isolated cell (a,c) goes to (c,c) here. The default sends it to (a,a).
Both preserve the four product arrows and fix all four retained cells.
Change only the image of (c,b) to (a,a) to see the absent loop described
below. Invalid input gives a diagnostic on stderr and exit status 2.

Each row is `[source, image]`. Each vertex is an ordered pair of strings
in fork then partner order. Supply all nine sources exactly once, including
fixed and isolated vertices, in any row order. Repeated images are allowed.
Use UTF-8 and at most 65,536 characters including whitespace. Longer inputs
fail even if the first part contains a complete witness.

```python
from pathlib import Path
from casaubon.witness import verify_json

verify_json("Immediate, named", Path("fold.json").read_text(encoding="utf-8"))
```

`verify_json(title, text)` takes JSON text with the same character limit.
It returns `None` on success. Catch `ValueError` for invalid titles or data.
It checks each row's shape and then its source in file order. Only after
all rows pass does it call `verify_retraction`.
Only the 17 bundled comparisons are available. Search determines the
retained model for the selected title. The file supplies only the map.
For a different retained set or signature use the model API above.

## Did the second row change the assignment?

Suppose the eighth row of `fold.json` sends (c,b) to (a,a). Appending
the correct assignment leaves two competing images for the same source.
Even if the two rows agree, the file still breaks the rule that each
source occurs once. At the first repeated source, `--check` exits with
status 2 and leaves stdout empty. The diagnostic on stderr identifies
both assignments. For the competing rows in the full file it ends with

```text
assignment 10: duplicate source ('c', 'b') with conflicting images (assignment 8: ('a', 'a'), assignment 10: ('b', 'b'))
```

If row 10 simply repeats row 8, the diagnostic instead says
`with the same image (assignments 8 and 10: ('a', 'a'))`. In either
case the checker stops before testing whether the images belong to
the target. The file stays unchanged.

In Python, `verify_json` exposes both proposals on `WitnessError`, a
subclass of `ValueError`. Here are just the competing rows, renumbered
from one.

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

The indices count assignments, regardless of line breaks. In the full
file they are 8 and 10. The images record what each row proposes, so
their order alone cannot settle which row to keep. Removing row 8
restores the verified map. Removing row 10 instead leaves a map that
would send an arrow to a missing loop, as the next example shows.

## Inspect the first failure

Try changing one assignment in the [named fork and chain](../patterns/README.md#reproduce-the-fourth-witness).
The changed map needs a loop in the target. Inspect the source edge and
its required image directly, without parsing the message.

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

The failed tuple shows which assignments participate. There may be several
ways to repair the map. The verifier checks one proposal and stops at the
first failure.

A single map has phase `homomorphism`. A retraction checks `projection`,
then `inclusion` from retained to original, then `fixed_point` in retained
vertex order (code `not_fixed`). Each map follows this order.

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

Read `vertex` and `image` for an assignment, `symbol` for a name or
relation, and `row` and `image` for a fact and its required target tuple.
For `moved_name` and `not_fixed`, `expected` gives the required vertex.
For `sort` and `arity`, `expected` and `actual` give the source and target
labels or arities. Unused fields default to `None`. Branch on `code` since
`None` can itself be a vertex.

If formatting fails, the message gives the phase and code. The fields
retain the original objects, even for a tuple containing an integer
that exceeds Python's decimal conversion limit.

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

For `signature`, the two booleans record presence in the source and target,
respectively. Reversing these models reverses the flags. A retraction
reports this difference during `projection`.

The verifier checks constants (`symbol_kind == "constant"`) before relations
(`"relation"`). Within each kind it selects the lexically first key present
on just one side. If either model has a non-string constant key, it checks
constants in source insertion order followed by target insertion order,
skipping shared keys. This allows incomparable keys in legacy models.
Once the keys agree, conflicting known arities give the separate `arity`
diagnostic. Only `signature` sets `symbol_kind`.

## Check sorts explicitly

Both checks accept the same pair of vertex dictionaries as
[distinguish](../explore/README.md#specify-sorts). In this trial,
vertex 2 occurs in no fact. Only its declared sort prevents the merge.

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

Supply a nonblank string for every vertex on each side. Names must be
nonblank strings with matching sorts. Each relation position must have
one sort across all observed rows. Empty tables supply no argument sorts.
Invalid declarations give `sort_signature` before assignments are checked.
Inclusion reverses the dictionaries. Omitting `sorts` keeps the single-sort
check. Product and core search remain single-sort.

Run `python3.12 -B -m unittest tests.test_witness_explain tests.test_witness`
to check the examples and failure order.

## What passes

Use valid finite [models](../patterns/README.md) and a Python mapping.
The relation and constant keys must match across models. Known arities must
agree, including explicit declarations on empty tables. An undeclared empty
table leaves the arity unknown.

Every source vertex needs one hashable target vertex as its image. Extra
keys fail. Dictionary lookup enforces hashability even for an empty
signature. For example, if the sole vertex is `x = frozenset()`, then
`{x: x}` passes and `{x: set()}` fails. The mutable set compares equal to
the vertex but cannot serve as a dictionary key or in a set of facts.

Each named vertex must map to the value of that name in the target.
Every positive tuple must map position by position into the corresponding
table, including `()` for a true nullary relation. Vertices may merge.
For a retraction, identity inclusion must also preserve names and facts,
and the projection must fix every retained vertex. Together these checks
establish the exact image.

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

In the immediate abc alignment, a points to c in the fork and b points
to c in the chain. The fixed vertex (a,b) witnesses their shared claim
that c has a predecessor. Changing the image of (c,b) from (b,b) to
(a,a) loses the edge from (a,a) to (c,b) because its image would be
an absent loop at (a,a).

Composing with projection and inclusion transfers solutions of positive
existential conjunctions both ways. A fold can merge solutions, so the
product's unique pairing property need no longer hold.
See [Patterns.agda](../../agda/Patterns.agda).

## Minimality is a separate test

Even the identity on the three-vertex fork above passes verification.
The command leaves minimality unchecked. Run
`python3 -B -m unittest -v tests.test_witness` for independent enumeration
on all 17 retained binary graphs. The test fixes names and tries every
assignment of the remaining vertices, pruning only after a fully assigned
fact fails. The largest unpruned bound is 9⁹ maps per graph. All surviving
endomorphisms have full image. A smaller retract would yield a smaller-image
endomorphism by composing projection with inclusion.
