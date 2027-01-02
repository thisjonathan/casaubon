# When can two models share a pattern without sharing a named witness?

In the creed of 381 the Son is begotten of the Father and the
Spirit proceeds from the Father. If we draw an arrow from the
Father to each of them, the arrows form a fork.

In an imagined triad the first member gives rise to the second
and the second to the third. The arrows now form a chain. A reader
looking for a parallel to the Spirit’s procession might notice that
the last member of each triad has an immediate source. How can we
record that parallel when the sources occupy different positions?

We begin with a match we can later withdraw. Let `a`, `b`, and `c`
name the three positions in order, so `c` stands for the Spirit in
the fork and the last member of the chain. We write `E(x,c)` for
an immediate arrow from `x` to `c`. A **witness** is a value of `x`
that answers the question **Who points to `c`?**

| Model | Immediate arrows | Witness for `E(x,c)` |
| --- | --- | --- |
| Fork | `a → b`, `a → c` | `a` |
| Chain | `a → b`, `b → c` | `b` |

Both rows answer yes to “Does anyone point to `c`?” Keeping only
the common arrow `a → b` loses that answer. Pooling the arrows gives
`c` two predecessors where each row has just one. The
[guide to pairing witnesses](../patterns/README.md#who-can-fill-the-blank)
shows how the pair `(a,b)` records both answers, fork first, without
identifying `a` with `b`.

We’ll trace the fork back to the creed to see where the text
leaves off and our comparison begins. Keeping the three names
fixed forces us to reserve a place for `(a,b)`. Once we withdraw
the match, we can look for the shortest question that still
reveals the intermediary in the chain.

## Where do the arrows come from?

The Father and the Son both appear in the creed’s account of the
Spirit. What does the passage say about each of them? The
[local catalog](../../sources/catalog.json#L79-L94) gives these words
for the Spirit clause in the 381 column of the parallel creeds
(`381`, creed attributed to Constantinople I).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The editorial gloss is “Who proceeds from the Father, who is worshipped
together with Father and Son.” The Son appears alongside the Father
in the account of worship. Only the Father is named as a source of
procession. Does that make him the sole source?

The [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
grants the Son’s generation from the Father on the evidence of
a separate passage about the Son. It grants the Spirit’s procession
from the Father on the evidence of the clause above. To see whether
the same evidence establishes exclusivity, the reader A asks all
three questions of `381` alone.

```text
use 381
A ? begotten(word,father)       # SUPPORTED
A ? proceeds(spirit,father)     # SUPPORTED
A ? soleorigin(spirit,father)   # OPEN
```

`OPEN` means that neither exclusivity nor its denial follows from
these grants and rules. Reading “from the Father” as “from the Father alone”
would add the third claim as a premise. The
[exclusivity rule](../../casaubon/corpus.py#L84-L89) would then yield
the signed denial `!proceeds(spirit,word)`.

Both grants put the recipient first. We reverse that order to draw
the arrows from the Father (`a`) to the Son (`word`, here `b`) and
the Spirit (`c`). We count generation and procession as instances
of one relation `E` and align `a`, `b`, and `c` with source, articulation,
and enactment in the imagined chain.

Those choices are ours. The searches take the diagrams as given.
For instance, the fork has no arrow from the Son to the Spirit.
That omission supplies no signed denial or dialogue verdict.

## What survives the fold?

With all three names fixed, can we dispense with the pair `(a,b)`?
We start with all nine ways to pair a fork vertex with a chain
vertex. In this **product** each name denotes a pair of like
letters. An arrow must work in both coordinates, so the witness
column of the table gives the only possible starting point for
an arrow into `(c,c)`. It is `(a,b)`, which none of the names denotes.

A map assigns each vertex an image, preserving names, sorts
(kinds of vertices), and facts. Here we have one sort and one
binary relation `E`. A **retraction** folds a model onto part of
itself, fixing every vertex it keeps. Since the fold fixes `(c,c)`,
it must send `(a,b)` to a vertex that still points to `(c,c)`.
Only `(a,b)` will do. We need at least four vertices.

Four also suffice. The arrows out of `(a,a)` go to `(b,b)` and
`(c,b)`, so we can fold the latter onto `(b,b)`. The arrows out
of `(a,b)` go to `(b,c)` and `(c,c)`, so we can fold `(b,c)` onto
`(c,c)`. No arrow touches the three remaining unnamed vertices,
which can go to any vertex we keep. This smallest retract, or
**core**, has just `(a,a) → (b,b)` and `(a,b) → (c,c)`.

The cost of that fold becomes apparent when we ask “Where does `a` point?”
The fork offers `b` or `c` and the chain only `b`. By the
[product law](../patterns/README.md#the-product-remembers-assignments),
each pair of solutions to a pattern gives exactly one joint solution
from which we can read back both answers. In the core only `(b,b)`
remains as an answer. We can no longer recover the choice of `c`
in the fork, so the core lacks the product’s universal mapping
property.

If we ask only whether a solution exists, the core still tells us
exactly which lists of facts and equalities have solutions in both
diagrams. We can pair the two solutions and fold the result into
the core. Conversely, a solution in the core already works in the
product, so each coordinate gives a solution in its own diagram.
In these existential conjunctions a repeated blank must take the
same value throughout, and different blanks may share a value.

[Patterns.agda](../../agda/Patterns.agda) proves the product laws for
sorted maps. [Named.four and unnamed](../../agda/Comparisons.agda#L153-L163)
certify this core and exclude each named predecessor of `c`. The Python
searches below run independently and have no Agda certificate.

## Find a smallest distinguishing question

Without names, can we still tell which diagram has an intermediary?
The core records only what the diagrams share. To see how much
of that record depends on the names, we can hold the immediate
arrows fixed and compare the two cores.

The examples run offline from the repository root with Python 3.10
or later and the standard library. `python3 -m casaubon explore`
prints the five example cores and all six name alignments. Compare
the `E` lines for `Immediate, named` and `Immediate`. In the first
we can still find `(a,b)→(c,c)`. In the second only one arrow survives.

Even the two arrows of the fork, `E(x,y)` and `E(x,z)`, fit that
single arrow. Either diagram can supply `E(x,y)`, and we can use
`a → b` twice by giving `y` and `z` the same value `b`. To ask for an
intermediary we repeat a blank in a different position. In `E(x,y)`
and `E(y,z)`, the vertex `y` must receive one arrow and send out
the other.

To see whether two requirements (atoms) are necessary, `distinguish`
compares the **original graphs**. It looks for a question with the
fewest atoms that has a solution on just one side. By default
`graph` keeps the letters as labels for reporting answers but leaves
them out of the questions. The last search restores the names and
allows no blanks.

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

`right` tells us that the chain, the second argument, supplies
the witness. In `r.atoms` the repeated index `1` marks the middle
blank `y`. Reading positions `0, 1, 2` of `r.witness` gives `a, b, c`,
so `b` receives the first arrow and sends out the second.

In the fork only `a` sends out arrows, and neither arrow ends
there. The search tries all three choices for each blank, including
assignments that merge variables. That accounts for the 27 failures
in `r.failed_maps`. The 46 steps also include the earlier questions
and the cost of proposing each candidate. At step 45 one assignment
remains untried, so the search reports `truncated`.

The separate run with `max_atoms=1` returns `exhausted`. Without
names, we need both atoms to pick out the chain. One asks for
an arrow into `y`, the other for an arrow out of it.

With `named=True` we can ask about particular endpoints again.
Even with no blanks allowed (`max_variables=0`), `E(a,c)` picks out
the fork (`left`), while `E(b,c)` picks out the chain. Each question
has just one assignment to check, the empty one.

### Specify sorts

For the fold itself, skip ahead to **Can the model fold even once?**

In the chain we repeated a blank to ask whether two arrows meet.
We can also repeat a blank to ask whether two arrows lead back to
the starting point. This time the vertices come in two sorts,
people and texts. In both models person 0 stands in relation `R`
to text 1. In the first, `S` leads from the text back to person 0.
In the second, it leads to person 2. Can we detect the difference
using just one blank for a person and one for a text?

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

The index `0` in both atoms requires the same person at the start
and finish. Only the left model returns to person 0. On the right,
person 0 can start the trip and person 2 can finish it. With just
one text, those two choices of person account for both failed
assignments.

For `distinguish` and `enumerate_homomorphisms`, give each side
a dictionary covering exactly its vertices. Omitting `sorts` assigns
all vertices the sort `vertex`. Sort labels and constant names must
be nonblank strings. Both models must agree on names, their sorts,
relation keys, and known arities (numbers of arguments). Each argument
position has one sort across all rows on both sides. Two empty tables
supply no argument sorts or true atoms. Invalid signatures and bounds
raise `ValueError`. Python product and core remain single-sort operations.

An empty table with no declared arity leaves the number of
arguments unknown. Adding the row `()` asserts a fact with **zero**
arguments. Can the search distinguish two models with no vertices
if only one of them asserts `R()`? We can also ask which way a map
preserves that fact and whether it survives in the product.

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

The undeclared table in `empty` permits the zero-argument (nullary)
reading. The search spends one step proposing `R()` and one checking
the empty assignment. Only `ready` has the fact.

With no vertices, `enumerate_homomorphisms` has just the empty map
to try in each direction, at a cost of one step each. Going from
`ready` to `empty` loses `R()`. In the other direction there is no
fact to lose, so the empty map passes. At `limit=0` both enumerations
would report truncation. The product takes arity zero from `ready`
but leaves the table empty because only one side has the fact.

`distinguish`, `enumerate_homomorphisms`, and `product` recheck current
rows against recorded arities before comparing signatures, leaving
both inputs unchanged. Both searches validate before charging steps,
even at `limit=0`. Declaring `arities={"R": 1}` on `empty` would make
all three raise `ValueError` with `different arities for R`. A row
inconsistent with its own table fails earlier. Adding `("father",)`
to a binary `E` gives `mixed arities in E`.

### Read the result and bounds

The runs with `limit=45` and `max_atoms=1` both ended without a
witness. The status tells us which run ruled out a whole class
of questions.

* `found` gives a question with the fewest atoms across both
  directions within the bounds. Ties need not minimize variables.
  `failed_maps` counts complete rejected assignments for this
  question alone.
* `exhausted` rules out a distinguishing question within the bounds.
  `truncated` means the next step would exceed the limit, possibly
  mid-question. Both leave `side` unset. Neither establishes general
  equivalence.

Each atom pairs a relation key with terms. Strings refer to `Model.names`,
and integers index the `witness` and `variable_sorts` tuples. A key of
`None` tests equality of names. A question can even distinguish the
models without an atom. If only one side has a value of a given sort,
asking for a single value of that sort leaves the other side with
zero possible assignments.

The defaults are `max_atoms=3`, `max_variables=3`, and `limit=100_000`.
Use nonnegative integers excluding booleans. Constants do not count
toward the variable bound. The cumulative count `steps` charges one
per candidate, even over the variable bound, and one per target
assignment tried. Validation, indexing, sorting, and tuple reads
cost no steps. The number of fact subsets grows combinatorially,
and the number of assignments can grow exponentially in the variable
bound.

### Why subsets suffice

Why can the search use subsets of facts instead of trying every
way of writing a question? Suppose a question has a solution on
only one side. We can use that solution to pick out the facts
we need.

First we account for two ways the models might differ before we
compare any facts. If the other side lacks a sort needed for an
isolated blank, asking for one value of that sort already suffices.
If two names agree in the solution but refer to different vertices
on the other side, their equality alone distinguishes the models.

Otherwise we keep just the facts the solution uses, dropping
duplicates. We give blanks with the same value a single term and
use a name wherever possible. If the other side could match this
list, each original blank could take its representative’s value.
The names still agree wherever the solution requires it, and we
can fill any remaining isolated blanks by sort. That would give
a solution on both sides. So the subset still distinguishes the
models, with no more atoms or variables than the original question.

The search checks missing sorts in vertex order, then compares
each alias with the first name for its vertex in lexical order.
It then tries fact subsets by increasing size. Each stage or size
tries left before right. The search orders facts by relation name
and vertex indices and numbers variables at first occurrence.
This removes permutations of conjuncts and variable spellings.
Isomorphic subsets can still recur.

The search tries target assignments in vertex order with repetition.
There is no implicit inequality, negation, or disjunction. An
explicit positive relation such as `Apart` can require distinct images.

`python3.12 -B -m unittest tests.test_countermodels` checks the examples,
budget boundaries, and a brute-force comparison over all pairs of
two-vertex directed graphs with and without a fixed root.

## Can the model fold even once?

To find the smallest diagram of shared answers, we fold the
product until no further fold can shrink it. What can prevent
two vertices from merging?

With two unnamed vertices and no relations, either constant map
folds the pair into one. If we add `0 → 1`, both maps would require
a loop, an arrow from a vertex to itself. The example counts how
many partial or complete maps the search visits before it finds
a fold or rules out both possibilities.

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

`search_retraction` stops at the first fold that shrinks the model.
It starts with the empty map at the root, fixes 0, then sends 1
to 0. On the bare pair that third visit gives `found`, while
`search_core` still needs another round to check minimality.

On the edge the third visit would turn `0 → 1` into `0 → 0`, so
the search discards that branch (one prune). The fourth reaches
the identity, which keeps both vertices. The fifth rules out the
other constant map because `1 → 1` is missing too.

Both `truncated` and `exhausted` leave `witness` as `None`. With
`truncated` at least one visit remains. With `exhausted` the search
has ruled out every proper retraction. By the
[finite powers criterion](../laws/Patterns.md#when-has-the-last-fold-been-found),
any map of this finite model to itself that preserves its structure
and merges vertices has a power that is a proper retraction.
Since the search has excluded all such retractions, the model
is a core.

## Limit a core search

In the named product, the first fold leaves five vertices after
13 visits. The second leaves four. How much work remains once
the search has found those four vertices? The two runs below
differ by a single visit. Run them from the repository root to
see which visit settles minimality.

```sh
python3.12 -B -m casaubon.explore --limit 25
python3.12 -B -m casaubon.explore --limit 26
```

Both `Immediate, named` rows count two folds. At 25 visits the
search reports `truncated` because it has yet to try sending `(a,b)`
to `(c,c)`. The arrow `(a,b) → (c,c)` would then require a loop
at `(c,c)`. As in the two-vertex example, there is no such loop.
Visit 26 closes this last branch (the thirteenth prune), so the row
reads `complete` and reports four vertices.

Only the standalone command accepts `--limit N`, a nonnegative
integer per example or alignment. At zero all eleven rows truncate
without a visit. Without the option both `python3.12 -B -m casaubon.explore`
and `python3.12 -B -m casaubon explore` print the exhaustive report.

To see which witnesses survive, we need the projection from the
original nine vertices. The completed Python search returns that
map. The last assertions check that it fixes `(a,b)` but merges
the two targets of `(a,a)`.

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

Each call starts fresh. Omitting `limit` or passing `None` makes
`search_retraction` return the same witness as `proper_retraction(p)`
and `search_core(p)` the same result as `core(p)`. Otherwise use a
nonnegative integer excluding booleans. Zero stops before the root.

* `steps` counts partial and total maps in depth-first vertex order,
  including each round’s root fixing the names. Choosing an image
  fixes it in the same visit. Images already mapped elsewhere are
  skipped for free.
* `pruned` counts visits losing at least one fact. `retractions`
  counts proper folds. All rounds share the budget. Finishing exactly
  at the limit succeeds. Only a final round ruling out further folds
  yields the core and composed map.

Use small single-sort models. Search can take exponential time,
and recursion depth depends on vertex count. The limit excludes
tuple checks, map copies, and induced model construction.
`python3.12 -B -m unittest tests.test_pattern_search` checks the boundaries.

The witness guide (`docs/witness/README.md`) shows how to check
a proposed projection independently. Even the first fold onto
five vertices passes that check. It takes the last round of the
search to rule out a further fold of the four that remain.

With the names fixed, we need the fourth vertex to record that
`c` has a source even though the diagrams name different sources.
Without the names we can still tell the accounts apart by asking
whether anyone both receives and sends an arrow. Neither comparison
gives us grounds for reading “from the Father” as “from the Father
alone.”
