# When can two models share a pattern without sharing a named witness?

The creed of 381 says that the Spirit proceeds from the Father.
Suppose we are looking for parallels in other accounts of origin.
If we require a direct link from the first member of a triad to
the last, we will miss a chain in which the last step comes from
an intermediary. On what grounds could we cite the two accounts
together?

In the table we put the Spirit and the last member of an imagined
chain in the same position, `c`. Each arrow marks an immediate link.
A **witness** for `E(x,c)` is a value of `x` that answers the question
**Who points to `c`?**

| Model | Immediate arrows | Witness for `E(x,c)` |
| --- | --- | --- |
| Fork | `a → b`, `a → c` | `a` |
| Chain | `a → b`, `b → c` | `b` |

Both rows answer yes to “Does anyone point to `c`?” Keeping only
the common arrow `a → b` loses that answer. Pooling the arrows gives
`c` two predecessors where each row has just one. The
[fork and chain comparison](../patterns/README.md#who-can-fill-the-blank)
keeps the answers in order, fork first. The pair `(a,b)` records a source
for `c` without identifying `a` with `b`.

To see how far the parallel extends, we first trace the fork back
to two clauses of the creed. Then we ask how much of the comparison
we can keep in a smaller diagram. By setting the names aside we
can also see whether the arrows alone reveal which diagram has
an intermediary.

## Where do the arrows come from?

The [local catalog](../../sources/catalog.json#L79-L94) gives these words
for the Spirit clause in the 381 column of the parallel creeds
(`381`, creed attributed to Constantinople I).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The editorial gloss is “Who proceeds from the Father, who is worshipped
together with Father and Son.” The Son appears here in the clause
about worship. In the [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
the passage on the Son grants the first claim below and the Spirit
clause grants the second. The reader A asks all three questions
of `381` alone.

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

The two supported claims put the recipient first. We reverse that
order to draw arrows from the Father (`a`) to the Son (`word`, here
`b`) and the Spirit (`c`). To obtain the fork we treat generation
and procession as instances of one relation `E`. In the imagined
chain the same letters stand for source, articulation, and enactment.
Both the choice of relation and the alignment belong to the experiment.
The searches use these two diagrams as given. A missing arrow
supplies no signed denial or dialogue verdict.

## What survives the fold?

The **product** pairs each vertex of the fork with each vertex
of the chain. An arrow must work in both coordinates. Each fixed
name denotes a pair of like letters, so we look for an arrow
into `(c,c)`. Reading `(a,b) → (c,c)` one
coordinate at a time gives us `a → c` in the fork and `b → c` in
the chain. These are the only arrows into `c` on their respective
sides. Of the nine pairs, then, only `(a,b)` points to `(c,c)`,
and none of the three names denotes that pair.

A map assigns each vertex an image, preserving names, sorts
(kinds of vertices), and facts.
Here we have one sort and one binary relation `E`. A **retraction**
folds a model onto part of itself, fixing every vertex it keeps.
Preserving the arrow into `(c,c)` forces it to keep `(a,b)` alongside
the three names. A smallest retract, or **core**, has just
`(a,a) → (b,b)` and `(a,b) → (c,c)`.

For “Where does `a` point?”, the fork offers `b` or `c` and the
chain only `b`. By the [product law](../patterns/README.md#the-product-remembers-assignments),
each pair of solutions to a pattern gives exactly one joint solution
from which we can read back both answers. Here the fold sends
`(b,b)` and `(c,b)` to `(b,b)`. It loses the choice of `c` in the
fork and with it the product’s universal mapping property.

The core still tells us exactly which lists of facts and equalities
have solutions in both diagrams. Joint solutions fold into the core
and solutions there already work in the product. In these existential
conjunctions different blanks may take the same value.

[Patterns.agda](../../agda/Patterns.agda) proves the product laws for
sorted maps. [Named.four and unnamed](../../agda/Comparisons.agda#L153-L163)
certify this core and exclude each named predecessor of `c`. The Python
searches below run independently and have no Agda certificate.

## Find a smallest distinguishing question

In `E(x,c)` we fixed the destination `c` and let each diagram
supply its own source. In the chain that source has a source of
its own. In the fork nothing points to `a`. Could we still detect
the intermediary if we had no grounds for matching even the last
member of one triad with the last member of the other?

Without fixed names we can ask for an arrow `E(x,y)` anywhere in
the diagram. Either diagram supplies one. Even the two arrows of
the fork, `E(x,y)` and `E(x,z)`, can be matched in the chain.
We can use `a → b` twice by giving `y` and `z` the same value `b`.
But in `E(x,y)` and `E(y,z)` the same vertex `y` must receive
one arrow and send out the other.

The examples run offline from the repository root with Python 3.10
or later and the standard library. `python3 -m casaubon explore`
prints the five example cores and all six name alignments. In the
`Immediate, named` example, the `E` line includes `(a,b)→(c,c)`,
which tells us that both diagrams give `c` a source. In `Immediate`
only one arrow survives. Once we release the names, that single
arrow can serve twice, just as `a → b` did in the chain.

To find where the diagrams differ, `distinguish` compares the
original graphs directly. It looks for a question with the fewest
requirements (atoms) that has a solution on just one side. By
default `graph` keeps the letters as labels for reporting answers
but leaves them out of the questions.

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

In the fork no vertex can do both. The search tries all three
choices for each blank, including assignments that merge variables.
That accounts for the 27 failures in `r.failed_maps`. The 46 steps
also include the earlier questions and the cost of proposing each
candidate. At step 45 one assignment remains untried. The separate
run with `max_atoms=1` returns `exhausted`, so no single atom can
make this distinction without names.

With `named=True` we can ask about particular endpoints again.
Even with no blanks allowed (`max_variables=0`), `E(a,c)` picks out
the fork (`left`), while `E(b,c)` picks out the chain. Each question
has just one assignment to check, the empty one. The diagrams agree
that `c` has a source. Specifying the source is enough to tell them
apart.

### Specify sorts

For the fold itself, skip ahead to **Can the model fold even once?**
To see how the search handles different kinds of answers, try two
sorts. A person stands in relation `R` to a text. Does `S` lead back
to that same person?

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

Only the left model returns to person 0. On the right, person 0
can start the trip and person 2 can finish it. With just one text,
those two choices of person account for both failed assignments.

For `distinguish` and `enumerate_homomorphisms`, give each side
a dictionary covering exactly its vertices. Omitting `sorts` assigns
all vertices the sort `vertex`. Sort labels and constant names must
be nonblank strings. Both models must agree on names, their sorts,
relation keys and known arities (numbers of arguments). Each argument
position has one sort across all rows on both sides. Two empty tables
supply no argument sorts or true atoms. Invalid signatures and bounds
raise `ValueError`. Python product and core remain single-sort operations.

An undeclared empty table leaves the arity unknown. Adding `()`
asserts a fact with **zero** arguments. Can the search distinguish
the models even when there are no vertices to assign?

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
reading. With no vertices, testing the empty map costs one step in
each direction. Only the forward map loses `R()`. At `limit=0` both
enumerations would report truncation. The product takes arity zero
from `ready` but leaves the table empty because only one side has
the fact.

`distinguish`, `enumerate_homomorphisms` and `product` recheck current
rows against recorded arities before comparing signatures, leaving
both inputs unchanged. Both searches validate before charging steps,
even at `limit=0`. Declaring `arities={"R": 1}` on `empty` would make
all three raise `ValueError` with `different arities for R`. A row
inconsistent with its own table fails earlier. Adding `("father",)`
to a binary `E` gives `mixed arities in E`.

### Read the result and bounds

* `found` minimizes **atom count** across both directions within the
  bounds. Ties need not minimize variables. `failed_maps` counts complete
  rejected assignments for this question alone.
* `exhausted` rules out a separator within the bounds. `truncated`
  means the next step would exceed the limit, possibly mid-question. Both leave
  `side` unset. Neither establishes general equivalence.

Each atom pairs a relation key with terms. Strings refer to `Model.names`
and integers index the `witness` and `variable_sorts` tuples. A key of
`None` tests equality of names. Even without atoms, asking for one
value of a sort missing on the other side separates the models with
zero target maps.

The bounds default to `max_atoms=3`, `max_variables=3`, `limit=100_000`.
Use nonnegative integers excluding booleans. Constants are free.
The cumulative count `steps` charges one per candidate, even over
the variable bound, and one per target assignment tried. Validation,
indexing, sorting and tuple reads cost no steps. Fact subsets grow
combinatorially and assignments can grow exponentially in the variable bound.

### Why subsets suffice

Take a successful assignment on one side and keep just the facts it
uses. Drop duplicates, give blanks with the same value a single term
and use a name wherever possible. If the other side could match this
shorter list, each original blank could take its representative’s
value. This assumes that names for the same vertex still agree and
that isolated blanks have values of the right sort. Otherwise a name
equality or a zero-atom question already separates the models. Thus
every separator has a counterpart among the candidates with no more
atoms or variables.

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

To see why the fourth vertex survives, try folding two unnamed
vertices into one. With no relations, either constant map works.
Add `0 → 1` and both would require a missing loop.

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
It visits the root, fixes 0, then sends 1 to 0. On the bare pair
that third visit gives `found`, while `search_core` still needs
another round to check minimality. On the edge the third visit loses
the arrow, so the search discards that branch (one prune). The fourth
reaches the identity. The fifth rules out the other constant map.

Both `truncated` and `exhausted` leave `witness` as `None`. The former
needs another visit. The latter rules out every proper retraction,
which by the [finite powers criterion](../laws/Patterns.md#when-has-the-last-fold-been-found)
makes this finite model a core.

## Limit a core search

Back in the named product, the first fold leaves five vertices
after 13 visits. The second leaves four. Compare the reports from
the repository root to see what remains to check.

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

In Python the completed search also returns the projection from
the original nine vertices.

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

Both searches start fresh. Omitting `limit` or passing `None` makes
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

Use small single-sort models. Search can take exponential time and
recursion depth depends on vertex count. The limit excludes tuple
checks, map copies and induced model construction.
`python3.12 -B -m unittest tests.test_pattern_search` checks the boundaries.

The witness guide (`docs/witness/README.md`) shows how to check
a proposed projection independently. Even the first fold onto five
vertices passes that check. The last round explains why we cannot
fold away the fourth vertex. We need it to record that `c` has a
source, even though the two diagrams name different sources. That
agreement gives us no grounds for reading “from the Father” as
“from the Father alone.”
