# When can two models share a pattern without sharing a named witness?

**Who points to `c`?** In the fork the answer is `a`. In the chain it is
`b`. Both models therefore answer yes to “Does anyone point to `c`?”
Yet no single name answers the first question in both models.

| Model | Immediate arrows | Witness for `E(x,c)` |
| --- | --- | --- |
| Fork | `a → b`, `a → c` | `a` |
| Chain | `a → b`, `b → c` | `b` |

Keeping only the named arrows common to both leaves just `a → b`.
Pooling the arrows gives `c` two named predecessors. The
[fork and chain comparison](../patterns/README.md#who-can-fill-the-blank)
keeps the two answers together as **one unnamed witness**, the pair
`(a,b)`. With three names fixed, even the smallest model of the shared
patterns needs four vertices.

## Where do the arrows come from?

The [local catalog](../../sources/catalog.json#L79-L94) gives these words
for the Spirit clause in the 381 column of the parallel creeds
(`381`, creed attributed to Constantinople I).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The editorial gloss is “Who proceeds from the Father, who is worshipped
together with Father and Son.” The Son appears in the clause about
worship. The [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
grants the first claim below directly from the passage on the Son
and the second from the passage on the Spirit.

```text
use 381
A ? begotten(word,father)       # SUPPORTED
A ? proceeds(spirit,father)     # SUPPORTED
A ? soleorigin(spirit,father)   # OPEN
```

Reading “from the Father” as “from the Father alone” would make the third
claim a premise. The [exclusivity rule](../../casaubon/corpus.py#L84-L89) would
then yield the signed denial `!proceeds(spirit,word)`. In this fragment
neither sign of the exclusivity claim follows.

The hypothetical fork assigns `a`, `b` and `c` to Father, Son and Spirit.
The two predicates put the recipient first. Drawing each arrow from
source to recipient reverses that order and treats generation and
procession as instances of one relation `E`. The chain aligns the same
letters with source, articulation and enactment. Both the alignment
and the choice of a single relation belong to the experiment. A missing
arrow supplies no signed denial or dialogue verdict.

## What survives the fold?

There is one sort of vertex and one binary relation `E` for immediate
arrows. A map must preserve sorts, the interpretation of each fixed
name and every required arrow. Different variables may have the same
image. In the product each name denotes its diagonal pair, so the only
arrow into `(c,c)` comes from `(a,b)`. A retraction maps a model onto
a submodel and fixes every vertex it retains. Here it must fix that
predecessor as well as the three names.

The nine vertices record all pairs of choices. By the
[product law](../patterns/README.md#the-product-remembers-assignments),
each pair of maps from the same pattern into the two models determines
a unique map into the
product with those projections. For “Where does `a` point?”, the fork
offers `b` or `c` and the chain offers only `b`. The product records
both choices as `(b,b)` and `(c,b)`.

A core is a smallest retract. Here the retraction sends both targets
to `(b,b)`, leaving just `(a,a) → (b,b)` and `(a,b) → (c,c)`.
Retraction and inclusion carry solutions in both directions. Thus the
core preserves exactly the shared existential conjunctions of facts
and equalities. It loses the choice of `c` in the fork and with it the
product's universal mapping property.

[Patterns.agda](../../agda/Patterns.agda) proves the product laws for
sorted maps. [Named.four and unnamed](../../agda/Comparisons.agda#L153-L163)
certify this core and exclude each named predecessor of `c`. The Python
searches below run independently and have no Agda certificate.

## Find a smallest distinguishing question

Without fixed names, either graph can supply a single arrow. The
question that separates them asks for two successive arrows,
`E(x,y)` and `E(y,z)`. Sharing `y` forces the first arrow to end
where the second begins. Only the chain has such a middle vertex.

The examples run offline from the repository root with Python 3.10
or later and the standard library. `python3 -m casaubon explore`
prints the five example cores and all six alignments of the names.
The Python calls below compare the original graphs directly.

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

The chain uses `b` for variable 1. In the fork no vertex has both
an incoming and an outgoing edge. All 27 maps fail, including maps that
merge variables. Fixing the three names makes a single ground arrow
sufficient. The empty assignment is the only map to check in that case.
The opposite arrow choice `E(b,c)` also separates, in the other direction.

### Specify sorts

In a second trial, a person stands in relation `R` to a text. Does
`S` lead from that text back to the same person? Only the left model
allows the return.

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

The two sort dictionaries cover exactly the respective vertices.
Omitting `sorts` puts every vertex in sort `vertex`. Sort labels and
constant names are nonblank strings. Each name must have the same sort
on both sides. Relation and name keys must agree, as must known arities.
The search infers a single argument sort per position from all rows on
both sides. Two empty tables impose no port constraints and contribute
no true atoms. Invalid signatures and bounds raise `ValueError`. Sorts
apply to both `distinguish` and `enumerate_homomorphisms`. The Python
product and core remain single-sort operations.

An empty table can leave the number of arguments undecided. Adding
`()` to an undeclared empty table asserts that a relation with **zero**
arguments holds. An empty unary table cannot answer that same question.
`distinguish`, `enumerate_homomorphisms` and `product` check the current
rows against each model's recorded arities and compare the two signatures
without changing either input. Both searches do this before charging
any steps, even at `limit=0`.

```python
from casaubon.explore import Model, distinguish, enumerate_homomorphisms, product

ready = Model((), {"R": set()})
ready.relations["R"].add(())
empty = Model((), {"R": set()})
r = distinguish(ready, empty, max_atoms=1, max_variables=0, limit=2)
assert (r.atoms, r.side, r.steps) == ((("R", ()),), "left", 2)
forward = enumerate_homomorphisms(ready, empty, limit=1)
backward = enumerate_homomorphisms(empty, ready, limit=1)
assert forward.maps == () and backward.maps == ({},)
assert forward.steps == backward.steps == 1
joint = product(ready, empty)
assert joint.relations == {"R": set()} and joint.arities == {"R": 0}
assert ready.arities == empty.arities == {}
```

Here the undeclared empty table permits the nullary reading. With no
vertices, there is exactly one assignment in either direction, the empty
map. It costs one step to test. From `ready` to `empty` it loses the fact
`R()`, whereas in reverse there is no fact to lose. At zero steps both
enumerations would report truncation.

The product records zero argument positions because `ready` fixes the
arity. Its table stays empty because only one factor supplies the fact.
Declaring `arities={"R": 1}` on `empty` would instead make all three
operations raise `ValueError` with `different arities for R`. A row that
contradicts its own table's arity fails earlier. For instance, adding
`("father",)` to a binary `E` gives `mixed arities in E` during validation.

### Read the result and bounds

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
  are outside this count. Fact subsets grow combinatorially
  and maps can grow exponentially in the variable bound.

### Why subsets suffice

Each satisfying assignment on one side gives a diagram of the facts
it uses. Variables with the same image share a term, a representative
name stands for each named image and duplicate facts occur only once.
A target realization of this diagram would give a realization of
the original by assigning each variable the value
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
An explicit positive relation such as `Apart` can require distinct images.

`python3.12 -B -m unittest tests.test_countermodels` checks the examples,
budget boundaries and a brute-force comparison over all pairs of
two-vertex directed graphs with and without a fixed root.

## Can the model fold even once?

On two unnamed vertices with no relations, either constant map fixes
its image and preserves every fact. Adding just the arrow `0 → 1`
rules out both maps. Each would turn the arrow into a loop that the
model lacks.

```python
from casaubon.explore import Model, search_core, search_retraction

pair = Model((0, 1), {})
assert search_retraction(pair, limit=2).status == "truncated"
fold = search_retraction(pair, limit=3)
assert (fold.status, fold.steps, fold.pruned) == ("found", 3, 0)
assert fold.witness == {0: 0, 1: 0}
assert search_core(pair, limit=3).truncated

edge = Model((0, 1), {"E": {(0, 1)}})
assert search_retraction(edge, limit=4).status == "truncated"
last = search_retraction(edge, limit=5)
assert (last.status, last.steps, last.pruned) == ("exhausted", 5, 2)
assert last.witness is None
```

`search_retraction` runs one round. It visits the root, fixes 0 and
then sends 1 to 0. On the bare pair this gives the first proper
retraction in vertex order (`found`). The search stops before checking
whether the image can fold again. On the edge, the same third visit
loses a fact and counts as one prune. The fourth visit reaches the
identity, which keeps both vertices. Only the fifth rules out the
other constant map.

Both `truncated` and `exhausted` leave `witness` as `None`. With
`truncated`, another visit would exceed the limit. With `exhausted`,
no proper retraction exists, so the finite model is already a core by
the [finite powers criterion](../laws/Patterns.md#when-has-the-last-fold-been-found).
Omitting `limit` or passing `None` gives the same witness as
`proper_retraction`. A nonnegative integer limit (excluding booleans)
counts visits, including the root, under the same rules as `search_core`.

## Limit a core search

The named fork and chain show why the stopping point matters. The
first fold leaves five vertices after 13 visits. A second fold brings
the image down to four, including the unnamed predecessor of `c`.
Even after 25 visits, one branch remains to be checked before we know
that all four are needed.

The standalone command shows where each search stops. From the
repository root, compare the two reports with

```sh
python3.12 -B -m casaubon.explore --limit 25
python3.12 -B -m casaubon.explore --limit 26
```

The `Immediate, named` row changes from `truncated` to `complete`.
Both runs find two retractions, but only the second rules out another
fold. Its thirteenth prune closes the last branch, so the report can
give the core size of four vertices. A truncated row leaves the size
undecided, even when the search has already found a smaller image.

`--limit N` gives each of the five examples and six alignments a fresh
budget of N visits. The rounds within a row share that budget. N must
be a nonnegative integer. At zero all eleven rows report truncation
with zero visits. Without the option, both `python3.12 -B -m casaubon.explore`
and `python3.12 -B -m casaubon explore` print the exhaustive report.
Only the standalone command accepts the option.

The Python search exposes the same counts and, on completion, the
projection that shows which witnesses survive.

```python
from casaubon.explore import CHAIN, FORK, core, graph, product, search_core
from casaubon.explore import search_retraction

p = product(graph(FORK, named=True), graph(CHAIN, named=True))
first = search_retraction(p, limit=13)
assert first.status == "found" and len(set(first.witness.values())) == 5
trial = search_core(p, limit=25)
assert trial.truncated and trial.result is None
assert (trial.steps, trial.pruned, trial.retractions) == (25, 12, 2)

done = search_core(p, limit=26)
assert not done.truncated and done.result == core(p)
assert (done.steps, done.pruned, done.retractions) == (26, 13, 2)
k, projection = done.result
w = ("a", "b")
assert len(k.vertices) == 4 and projection[w] == w
assert (w, k.names["c"]) in k.relations["E"]
assert projection[("c", "b")] == projection[("b", "b")] == k.names["b"]
```

`search_core(p)` and `limit=None` run exhaustively, as do the unchanged
`core(p)` and `proper_retraction(p)` calls. A limit must otherwise be a
nonnegative integer excluding booleans. Zero stops before the first visit.
Each call starts fresh.

* `steps` counts visited partial and total maps in depth-first vertex
  order, including the root fixing the names in every round. Choosing an
  image also fixes it in the same step. Skipped images already mapped
  elsewhere cost no visit.
* `pruned` counts visits rejected for losing at least one fact.
  `retractions` counts completed proper folds. All rounds share the limit.
* `truncated` means another visit was required. Even after two folds at
  step 25, minimality is undecided. Only an exhaustive final round with
  no proper retraction returns a core and the composed map from the input.
  Finishing exactly at the limit succeeds.

The search is practical only for small single-sort models. It can take
exponential time. Recursion depth depends on the vertex count.
The limit bounds visits, leaving tuple checks,
map copies and induced model construction outside the count.
`python3.12 -B -m unittest tests.test_pattern_search` checks the boundaries.
