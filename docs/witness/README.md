# Check a proposed finite map

Run `python3 -B -m casaubon.witness` from the repository root. Each block
lists the fixed vertices, any names and all nine assignments from the
original product. [The search](../../casaubon/explore.py) proposes a
retraction. The [verifier](../../casaubon/witness.py) checks it independently.
Use the two functions directly to check your own proposal without a search.
Each returns `None` on success or raises `ValueError` identifying a failed
obligation.

```python
from casaubon.explore import Model
from casaubon.witness import verify_homomorphism, verify_retraction

p = Model((0, 1, 2), {"E": {(0, 1), (0, 2)}}, {"root": 0})
k = Model((0, 1), {"E": {(0, 1)}}, {"root": 0})
fold = {0: 0, 1: 1, 2: 1}
verify_homomorphism(p, k, fold)
verify_retraction(p, k, fold)
```

## What passes

Use valid single-sort [models](../patterns/README.md) and a Python mapping.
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
