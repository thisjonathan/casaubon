# Find a smallest distinguishing question

Which existential conjunction holds on just one side of the
[fork and chain comparison](../patterns/README.md)? Run this from the
repository root with Python 3.10 or later.

```python
from casaubon.explore import CHAIN, FORK, distinguish, graph

fork, chain = graph(FORK), graph(CHAIN)
r = distinguish(fork, chain, max_atoms=2, max_variables=3, limit=100)
assert (r.status, r.side, r.steps) == ("found", "right", 46)
assert r.atoms == (("E", (0, 1)), ("E", (1, 2)))
assert r.witness == ("a", "b", "c") and r.failed_maps == 27
assert distinguish(fork, chain, max_atoms=1).status == "exhausted"
assert distinguish(fork, chain, limit=45).status == "truncated"

named = distinguish(graph(FORK, named=True), graph(CHAIN, named=True),
                    max_variables=0)
assert named.side == "left" and named.atoms == (("E", ("a", "c")),)
assert named.witness == () and named.failed_maps == 1
```

The first question asks for a path of length two. Variable 1 is shared.
The chain uses `b` as the middle vertex. In the fork no vertex has both
an incoming and an outgoing edge. All 27 maps fail, including maps that
merge variables. Fixing the three names makes a single ground arrow
sufficient. The empty assignment is the only map to check in that case.
The opposite arrow choice `E(b,c)` also separates, in the other direction.

This is a trial with schematic arrows. It compares two interpretations
without pooling their facts. A failed match says nothing about a signed
denial or a dialogue verdict. The product's universal mapping property
and the core's preservation of shared existential patterns are separate
questions. [Patterns.agda](../../agda/Patterns.agda) defines sorted maps
and proves the product laws. This Python search has no Agda certificate.

## Specify sorts

```python
from casaubon.explore import Model, distinguish

a = Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 0)}})
b = Model((0, 1, 2), {"R": {(0, 1)}, "S": {(1, 2)}})
kinds = {0: "person", 1: "text", 2: "person"}
r = distinguish(a, b, sorts=(kinds, kinds))
assert r.variable_sorts == ("person", "text")
assert r.atoms == (("R", (0, 1)), ("S", (1, 0)))
assert (r.side, r.witness, r.failed_maps) == ("left", (0, 1), 2)
```

Supply two dictionaries covering exactly the respective vertices.
Omitting `sorts` puts every vertex in sort `vertex`. Sort labels and
constant names are nonblank strings. Each name must have the same sort
on both sides. Relation and name keys must agree, as must known arities.
The search infers a single argument sort per position from all rows on
both sides. Two empty tables impose no port constraints and contribute
no true atoms. Invalid signatures and bounds raise `ValueError`. Sorts
apply only to this search. The existing Python product and core remain
single-sort operations.

## Read the result and bounds

* `found` gives a minimum **atom count** across both directions within
  the variable and atom bounds. Ties need not minimize variables.
  Each atom pairs a relation key with its terms. Strings refer to
  `Model.names`, integers index the existential `witness` and
  `variable_sorts` tuples. A key of `None` means equality of two names.
  A nullary fact has no arguments. With an empty conjunction a single
  quantified variable can detect a sort inhabited on only one side,
  in which case there are zero target maps. `failed_maps` counts complete
  rejected assignments for the returned question alone.
* `exhausted` means no separator within the bounds. `truncated` means
  the next step would exceed the work limit, possibly partway through
  checking a candidate. Both leave `side` unset. Neither asserts general
  equivalence.
* Defaults are `max_atoms=3`, `max_variables=3`, `limit=100_000`.
  All three take nonnegative integers, excluding booleans. Constants are
  free. Each candidate costs one step even if over the variable bound.
  Each target assignment tried costs one more. `steps` is cumulative.
  Validation, indexing, sorting and the cost of reading individual tuples
  are outside this count. Use tiny inputs. Fact subsets grow combinatorially
  and maps can grow exponentially in the variable bound.

## Why subsets suffice

Take a satisfying assignment on one side. Identify variables with the
same image and replace named images by a representative name. Discard
duplicate facts. A target realization of this smaller diagram would
give a realization of the original by assigning each variable the value
of its representative. This works because name equalities are checked
first and isolated variables can be assigned whenever their sorts are
inhabited. If either condition fails, a name equality or a zero-atom
question already separates within the relevant bounds. Thus a separator
has an image separator with no more atoms or variables.

The search checks missing sorts in vertex order, then aliases against
the first name in lexical order, then fact subsets by increasing size.
Each stage or size tries left before right. Facts use relation name and
vertex index order. Variables are numbered at first occurrence. This
removes permutations of conjuncts and variable spellings. Isomorphic
subsets can still recur. Target assignments run in vertex order with
repetition. There is no implicit inequality, negation or disjunction.
Use an explicit positive relation such as `Apart` when appropriate.

Run `python3.12 -B -m unittest tests.test_countermodels` for the examples,
budget boundaries and a brute-force comparison over all pairs of
two-vertex directed graphs with and without a fixed root.
