# Casaubon’s fourth witness

The creed of 381 names the Father twice in a few words about the Spirit.
The second time it names the Son alongside him. If we were making an
index of the Spirit’s origins, should we enter both names?

The creed names the Father as the one from whom the Spirit proceeds.
It names Father and Son together in speaking of worship. Yet even
an accurate index of names can hide a parallel. If we list Father,
Son, and Spirit in that order, the last takes its origin from the
first. In an imaginary triad the last might take its origin from
the middle one.

Both accounts give the last member an immediate source. How can
we record that parallel without losing the difference between them?
We’ll see why we need a fourth place for the pair of answers if
we keep the three names fixed. Then we’ll ask how far we can
shorten the record and still find our way back to the clause a
reader marked.

[Studies and tools](../studies/README.md) · [Reproduction](#reproduce-the-fourth-witness) · [Verification and scope](#verification-and-scope)

## From a clause to an arrow

Whom does the creed of 381 name as the source of the Spirit’s
procession? The local catalog attributes the passage to the creed
of Constantinople I
(`381`, [constantinople-spirit](../../sources/catalog.json#L79-L94), 381 column, Spirit clause).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The catalog’s editorial gloss reads “Who proceeds from the Father, who is worshipped
together with Father and Son.” For procession we enter the Father,
following the [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18),
which grants `proceeds(spirit,father)`.

Does a single entry imply a sole source? Reading “from the Father” as
“from the Father alone” would add `soleorigin(spirit,father)` and
[rule out procession from the Son](../../casaubon/corpus.py#L84-L89).
With `381` alone, exclusivity remains `OPEN`. Neither it nor its denial
follows from the selected clauses and rules.

The Son enters the index under his own origin. The mapping of the
Son clause gives us `begotten(word,father)`, where `word` names the
Son. Both entries put the recipient first, as in the
[Nicene dialogue](../../sources/01-nicaea/README.md). We draw arrows
from source to recipient. Counting generation and procession alike
as immediate links of origin gives us a **fork** from the Father
to the Son and the Spirit.

Our imaginary **chain** runs from source through articulation to
enactment. We pair enactment with the Spirit to compare their
immediate sources. Each letter below names a pair of positions.
The alignment, like the decision to use one kind of arrow for
both links in the creed, is ours.

| Comparison name | Fork | Chain |
| --- | --- | --- |
| $a$ | Father | Source |
| $b$ | Son | Articulation |
| $c$ | Spirit | Enactment |
| Arrows | $a\to b,\ a\to c$ | $a\to b,\ b\to c$ |

## Who can fill the blank?

In our comparison of the creed of 381 with an imaginary chain,
$c$ names the last member of each triad, the Spirit in the fork
and enactment in the chain. What is the immediate source of $c$?

We write $E(x,c)$ for “___ points directly to $c$.” A **witness**
is a value of $x$ that fills the blank truthfully. The fork offers
$a$ (the Father), the chain $b$ (articulation). The only named arrow
they share is $a\to b$, from Father to Son in the fork and from
source to articulation in the chain. Keeping only that arrow loses
the fact that each diagram gives $c$ a source. Pooling the arrows
gives $c$ two named sources. Neither diagram does that. The absence
of an arrow from the Son to the Spirit in our fork gives us no
grounds to say that the creed denies procession from the Son.

We can keep both answers by pairing each vertex of the fork with
each vertex of the chain, in that order. In this **product** each
name $i$ stands for $(i,i)$. An arrow between pairs must work in
both coordinates, so only $w=(a,b)$ points to $(c,c)$. This fourth
vertex alongside the three named pairs records both answers without
adding a person to the creed.

Now suppose a reader marks the Spirit’s procession as a parallel to
the chain’s **first** step. Can we shorten the index and still tell
which clause to cite? This time we know the source and want the
recipient. To ask “Where does $a$ point?” we leave $y$ blank in $E(a,y)$.
In the chain the only answer is articulation. In the creed we
could cite either the generation of the Son or the procession of the Spirit.

To shorten the index we use a **retraction**. It folds vertices
together, sending arrows to arrows while fixing the names and every
vertex we keep. A smallest substructure we can obtain this way from
a finite model is a **core**. The table counts the ways to fill each
blank, allowing named values.

| Required fact | Fork | Chain | Product | Core |
| --- | --- | --- | --- | --- |
| `E(x,c)` | 1 | 1 | 1 | 1 |
| `E(a,y)` | 2 | 1 | 2 | 1 |

Only the count of recipients falls when we pass from the product
to the core. The two targets of $(a,a)$ in the product are $(b,b)$
for generation and $(c,b)$ for procession. Our reader marked $(c,b)$.
Why doesn’t keeping the Spirit’s name protect that choice?

The name $c$ fixes $(c,c)$, the Spirit paired with enactment.
The only arrow involving $(c,b)$ comes from $(a,a)$, which already
points to $(b,b)$. We can therefore fold $(c,b)$ onto $(b,b)$.
**A recipient survives, but the reader’s choice can disappear.**
Following the mark through the fold would send us to the Son clause
even though the reader marked the Spirit clause. The product keeps
the alternatives distinct. To tell which one the reader chose, we
need the original mark as well.

[Named.four and unnamed](../../agda/Comparisons.agda#L145-L163)
certify the core and exclude every named predecessor of $c$ in it.
Starting in the core, we can include an answer in the product and
fold back to the same answer. This is
[CoreOf.compress-expand](../../agda/Patterns.agda#L113-L124).
The proof essay shows [why folding first can change an assignment](../laws/Patterns.md#why-the-other-direction-fails)
even for the identity map on the product.

## Reproduce the fourth witness

The first two queries check what follows from the creed of
Constantinople I (`381`) alone. Does the clause on the Spirit’s
procession name the Father as its sole source?

Run the examples from the [repository root](../../README.md) with
Python 3.10 or newer and the standard library. Replace `python3.12`
or `python3` with the name of your interpreter as needed.

```sh
python3.12 -B -m casaubon source 381 'proceeds(spirit,father)'
python3.12 -B -m casaubon source 381 'soleorigin(spirit,father)'
```

The first query prints `SUPPORTED` and credits the Spirit clause.
The second prints `OPEN`. Its `BLOCKED` line explains that `jointnotsole`
could establish a denial of exclusivity given a premise of joint origin,
which the clause lacks.

To compare origins we draw a fork from the Father to the Son and
the Spirit ($a\to b,a\to c$) and an imaginary chain from source
through articulation to enactment ($a\to b\to c$). We pair each
fork position with each chain position and draw an arrow between
pairs exactly when both coordinates have one.

How many of the nine pairs must we keep? For each of five comparisons,
the command `explore` finds a smallest diagram we can fold onto
while preserving the required relations and names (a core). The
program defines the diagrams independently of the source queries.

```sh
python3 -m casaubon explore
```

Look for `Immediate, named` among the five cores. This run counts
only direct arrows and fixes the three pairs $(a,a)$, $(b,b)$, and
$(c,c)$ named $a$, $b$, and $c$. The `V` line also lists a fourth
vertex $w=(a,b)$. On the `E` line, read `(a,b)→(c,c)`
one coordinate at a time. The first entries give `a→c`, from the
Father to the Spirit. The second give `b→c`, from articulation to
enactment.

The first two runs differ only in whether the names must stay fixed.
The last three leave the names free but require pairs that differ
in both positions to stay apart. In the last run an inward fork
$a\to c\leftarrow b$ replaces the chain.

| Arrow relation | Fixed names | Explicit apartness | Core size | Remaining pattern |
| --- | --- | --- | --- | --- |
| Immediate | None | No | 2 | One arrow |
| Immediate | All three | No | 4 | Two disjoint arrows |
| Immediate | None | Yes | 9 | Full product |
| Nonempty path | None | Yes | 3 | Outward fork |
| Nonempty path, inward fork control | None | Yes | 9 | Full product |

Suppose a reader marks the Spirit’s procession as a parallel to
the first step of the chain. The marked arrow ends at $(c,b)$.
To see where that pair went, we need the map `retract` returned
by `core(p)`. The example reproduces the [counts of sources and recipients](#who-can-fill-the-blank)
by counting arrows into $c$ and out of $a$ with names fixed. The
final assertion checks that the fold sent $(c,b)$ to $(b,b)$.

```python
from casaubon.explore import CHAIN, FORK, core, graph, product

fork = graph(FORK, named=True)
chain = graph(CHAIN, named=True)
p = product(fork, chain)
k, retract = core(p)
a, b, c = (k.names[i] for i in "abc")
w = ("a", "b")

assert set(k.vertices) == {a, b, c, w}
assert k.relations["E"] == {(a, b), (w, c)}
assert all(retract[x] == x for x in k.vertices)
print(sorted(k.relations["E"]))

for m in (fork, chain, p, k):
    edges = m.relations["E"]
    print(sum(t == m.names["c"] for _, t in edges),
          sum(s == m.names["a"] for s, _ in edges))
assert retract[("c", "b")] == b
```

The last four lines give the counts for the fork, chain, product,
and core in turn, with sources first and recipients second.
They read `1 2`, `1 1`, `1 2`, and `1 1`.

**Why four suffice.** Pairing three positions with three gives nine
vertices. Pairing two arrows with two gives the four arrows below.
Each row shows how to keep one recipient for its source.

| Source | Targets | Fold |
| --- | --- | --- |
| $(a,a)$ | $(b,b)$ and $(c,b)$ | $(c,b)\mapsto(b,b)$ |
| $(a,b)$ | $(b,c)$ and $(c,c)$ | $(b,c)\mapsto(c,c)$ |

The other endpoints stay fixed. The three unused vertices can go
to any retained vertex. This gives a retraction onto $a\to b$ and
$w\to c$.

**Why four are necessary.** Merging two names would add an equality
absent from both inputs. Yet with $E$ denoting a direct arrow,
$\exists x\,E(x,c)$ (“someone points to
$c$”) must hold, and each named answer adds an arrow missing from
at least one input. To record exactly the shared patterns we need
a fourth vertex.

Any map of this core to itself preserving names and arrows must
fix $c$ and hence $w$, its only predecessor. Projecting $w$ back
to the diagrams gives $a$ in the fork and $b$ in the chain.

## Which logic does the comparison preserve?

Does the same source point to both $b$ and $c$? In the fork it
does, while in the chain the two arrows start at different vertices.
When we ask for several arrows at once, can we trust the core of
the product to tell us whether both diagrams have an answer?

A finite **pattern** $Q$ asks us to satisfy a list of facts and
equalities, giving the same answer wherever a blank recurs. Asking
whether a solution exists gives a **primitive positive** sentence,
built from atomic formulas and equality by conjunction and existential
quantification (“and” and “there exists”).

The two diagrams share a **signature** of one sort of value (vertices),
three names, and one binary relation $E$. In general a signature gives
sorts, constants, and relations with a sort for each argument. A solution
is a **homomorphism**, a map assigning values to the elements of $Q$
while respecting sorts, names, and facts.

### The product remembers assignments

Can we recover the values chosen for every blank in a pattern $Q$?
Suppose $f$ and $g$ are two assignments satisfying all its facts and
equalities, one in each of two models $A$ and $B$ with the same
signature. The product $A\times B$ pairs values of like sort and
corresponding constants. A fact holds exactly when both entries
give facts, so $x\mapsto(f(x),g(x))$ solves $Q$ in the product.
Writing $\operatorname{Hom}(Q,A)$ for all solutions in $A$, we get

$$
\operatorname{Hom}(Q,A\times B)
\cong \operatorname{Hom}(Q,A)\times\operatorname{Hom}(Q,B).
$$

Reading off the two entries recovers the chosen solutions. Pairing
them again restores every value of the original assignment. This
is the product’s universal mapping property.
[Patterns.agda](../../agda/Patterns.agda) proves the
[projection laws and uniqueness](../../agda/Patterns.agda#L80-L93)
by comparing values at each element, regardless of how preservation
of facts was proved.

### The core remembers existence

Folding the finite product $A\times B$ onto its core $K$ can change
which values fill the blanks in a pattern $Q$. But if we apply the
same fold at every blank, repeated values stay equal and every fact
still holds. So a solution in the product gives a solution in $K$.
Conversely, every solution in $K$ already works in the product.
Reading $Q\to K$ as “there is a solution in $K$,” we get

$$
Q\to K \quad\Longleftrightarrow\quad (Q\to A)\ \land\ (Q\to B),
$$

so the core answers the question of existence for the whole list.
To recover the individual solutions and their multiplicities, we
need the product.

How does the program know when to stop folding?
[explore.py](../../casaubon/explore.py) looks for maps of the model
to itself that preserve its structure, merge vertices, and have
no further effect when repeated (proper idempotent endomorphisms).
It fixes names, prunes partial assignments that lose a fact, and
composes successive folds. This single-sort core search can take
exponential time. The Agda product allows many sorts.

Why look only for idempotent maps? Once an endomorphism merges
two vertices, every positive power merges them too. On a finite
model every vertex eventually reaches a cycle. A sufficiently large
common multiple of the cycle lengths sends every vertex onto a cycle
and fixes every cycle point, giving a proper retraction.

Thus every endomorphism of a finite core is injective and hence
a permutation. Its inverse is a power of the same map, so it too
preserves the structure. Between two such cores with maps both
ways, both composites are therefore reversible (automorphisms).
For maps $f$ and $g$ in opposite directions, $(gf)^{-1}g$ is a
left inverse of $f$ and $g(fg)^{-1}$ a right inverse. Thus $f$ is
an isomorphism, giving uniqueness up to isomorphism.

## Python reference

### Identify vertices

A fold fixes each vertex it keeps. How does Python recognize that
vertex when it occurs again in a name or an arrow?

Use distinct hashable vertices. As with Python dictionary keys, two
references denote the same vertex when `x is y or x == y`. This applies
to names, facts, path joins, and fixed points of a retraction. For
example, if `v = float("nan")`, reuse `v` wherever that vertex occurs.
A fresh `float("nan")` is a distinct vertex. The map sending `v` to
itself fixes it even though `v == v` is false.

### Declare the arity of an empty table

A relation’s **arity** is the number of places in each row. An arrow
takes two, but an empty table gives `Model(vertices, relations, names)`
no row to count. Use the optional `arities` dictionary to declare
any subset of the arities, including those of empty tables.

Give each relation a nonblank string name and a set of tuples of
model vertices. All rows must match the declared or inferred length.
Declared arities must be nonnegative integers (booleans are rejected).
The optional `names` dictionary maps constants to vertices.

A zero-place relation like `Ready` has just one possible row, the
empty tuple `()`. In the example below, `E` has no arrows in `a`,
while `Ready` has no rows in `b`. The assertions check that the
product and its core still distinguish a two-place relation from a
zero-place one even when both tables are empty.

```python
from casaubon.explore import Model, core, product

a = Model((0, 1), {"E": set(), "Ready": {()}}, arities={"E": 2})
b = Model((0,), {"E": {(0, 0)}, "Ready": set()}, arities={"Ready": 0})
p = product(a, b)
k, retract = core(p)
assert p.arities == k.arities == {"E": 2, "Ready": 0}
assert k.relations == {"E": set(), "Ready": set()}
```

The presence of `()` makes `Ready` true in `a`. The row is absent
in `b`, so `Ready` is false in the product. Its arity stays zero.

An undeclared empty table has **unknown** arity and its key is
absent from `model.arities`. Products require matching relation and
constant names. They retain the known arity from either factor and
raise `ValueError` if two known arities disagree, even on empty
tables. Two unknowns stay unknown. Declare every empty table when
you need a fully specified signature.

## A disjunction breaks the construction

In the fork, $a$ points to $c$. In the chain, $b$ points to $c$.
Pairing the two answers lets us say that $c$ has a source without
naming one. Could our index also say that the source of $c$ is
**either** $a$ **or** $b$? Writing $E$ for a direct arrow, we see
that both diagrams satisfy $E(a,c)\lor E(b,c)$.
But any ordinary model that says yes must include at least one of
the two named arrows. Whichever it includes, it gains a fact missing
from one diagram. Even for the two individual claims and their
disjunction, no such model records exactly the common truths.

We can still track who says what. The **support** of $\varphi$ is
the set of inputs where it holds. “And” intersects supports, while
“or” takes their union. Here each arrow has one supporter and together
they cover both diagrams. We can see where the witness changes
without assuming a rule for gluing local observations.

## Change one assumption at a time

How much does fixing names cost us? We pair each vertex of the
outward fork $a\to b,a\to c$ with each vertex of the chain
$a\to b\to c$. In this product one pair points to another exactly
when the first entries follow an arrow in the fork and the second
entries follow an arrow in the chain.

A fold sends arrows to arrows and fixes every vertex we keep.
When the names require us to keep $(a,a)$, $(b,b)$, and $(c,c)$,
the smallest diagram we can fold onto, the core, has four vertices.

If we drop the names and require no vertices to stay apart, we
can keep just the first entry of each pair. This projection
preserves arrows and leaves us with the fork. Folding its two
leaves together gives a single arrow, which embeds back
into the product as $(a,a)\to(b,b)$. It cannot shrink further
since neither input has a loop.

We can also keep all three names and vary which positions they
pair. The six alignments at the end of `explore` use `named=True`.
Each string lists the chain positions matched to fork positions
$a$, $b$, and $c$, in order. Matching the fork’s root to the start,
middle, or end of the chain (`abc`, `bac`, `cab`) gives sizes four,
three, and four respectively. Exchanging the leaves repeats each
result.

The two fours hide a difference. Matching the root to the start
requires two arrows. In `abc`, $(a,a)$ points to $(b,b)$, but
only $(a,b)$ points to the named pair $(c,c)$. Matching the
root to the end isolates $(a,c)$, since the root has no incoming
arrow and the end has no outgoing arrow.
Pairing a leaf with the start reverses the difficulty. The leaf
has no outgoing arrow and the start has no incoming arrow. We must
keep both isolated names alongside one arrow. In the middle
alignment only the leaf paired with the start is isolated.

Instead of fixing names, we might want to keep two positions
distinct whenever both diagrams distinguish them. With `apart=True`,
each input carries the positive relation $\operatorname{Apart}(x,y)$
for distinct $x,y$. Two pairs in the product are apart exactly when
they differ in **both** coordinates. For example, $(a,a)$ and $(a,b)$
are distinct pairs, but their first projections agree. That projection
would fail to preserve ordinary inequality of pairs.

With apartness fixed and names free, we can compare immediate
arrows with reachability by nonempty paths. Does allowing paths
always shrink the core? The control replaces the chain with the
inward fork $a\to c\leftarrow b$. The last two assertions test
whether it matters when we count paths.

```python
from casaubon.explore import CHAIN, FORK, INWARD, closure, core, graph, product

def compare(other, reach):
    a = graph(FORK, apart=True, reach=reach)
    b = graph(other, apart=True, reach=reach)
    return product(a, b)

direct = compare(CHAIN, False)
paths = compare(CHAIN, True)
control = compare(INWARD, True)
assert [len(core(p)[0].vertices) for p in (direct, paths, control)] == [9, 3, 9]

edge = (("a", "a"), ("c", "c"))
assert edge in paths.relations["E"]
assert edge not in closure(direct.relations["E"])
```

The first assertion checks the last three core sizes in `explore`.
Allowing paths reduces nine vertices to three for the chain, but
leaves all nine in the comparison with the inward fork.

The next two assertions show why **order matters**. With `reach=True` we count
nonempty paths before pairing arrows, so the fork’s one step from
$a$ to $c$ can match two in the chain. In the product each step
uses one arrow from each diagram. Closing the product afterwards
therefore requires walks of equal length, and the fork has no
two-step walk.

### Why nine becomes three

The product of the fork $a\to b,a\to c$ and the chain
$a\to b\to c$ has nine vertices, one for each pair of positions.
One pair points to another exactly when both coordinates follow arrows.
We fix no names, but require pairs that differ in both coordinates
to stay apart. Why does counting the path from $a$ to $c$ in the
chain as an arrow let us fold the product onto just three vertices?

**Proposition.** Let $A,B$ be directed graphs with $n\ge 2$ vertices
each, at least one edge each, no constants, and full apartness
(every two distinct vertices in each graph are apart). The smallest
retract of their product, its core, has size $n$ if a bijective
edge-preserving map exists in either direction. Otherwise it has size $n^2$.

**Proof.** We arrange the pairs on an $n\times n$ board with a row
for each vertex of $A$ and a column for each vertex of $B$. We’ll
use apartness to determine how a map can move the cells, then use
the edges to decide whether it can merge any of them.

Consider an endomorphism, a map of the product to itself preserving
edges and apartness. Each output coordinate colors the board with
$n$ available colors. Cells in different rows and different columns
are apart, so they must have different colors. A color class lies in
a single row or column. Indeed, if two cells of a color occupy
different columns, they share a row, and every other cell of that
color must lie in that row. Each class has at most $n$ cells. To
cover $n^2$ cells we need $n$ full lines. They must be parallel
because a row and a column intersect.

Each output coordinate is therefore a permuted projection. When
the coordinates use different axes, the endomorphism is bijective.
When both use the row, the second coordinate gives a bijection
from $A$ to $B$. Pairing any edge of $A$ with a fixed edge of $B$
gives a product edge, so its image in the second coordinate is an
edge of $B$. When both use the column, the same argument gives an
edge-preserving bijection from $B$ to $A$. Without either bijection
no fold can shrink the board.

Conversely, given such a map $f\colon A\to B$, we can retract the
product onto the graph of $f$ by $(x,y)\mapsto(x,f(x))$. This fixes
each pair on the graph and preserves edges because $f$ does. Apart
pairs have different first entries, so injectivity of $f$ keeps
their images apart. All distinct vertices of the graph are apart,
so none of its $n$ vertices can merge. The other direction is
symmetric. $\square$

The fork and chain each have three vertices, two immediate arrows,
full apartness, and no fixed names. The chain has no branching
vertex and the fork has no two-step walk, ruling out both bijections.
So we need all nine pairs. After path closure the chain gains
$a\to c$, so matching like letters carries both fork arrows into
the chain. The core now has three vertices.

Replacing the chain with the inward fork $a\to c\leftarrow b$
keeps the same hypotheses. Neither fork gains arrows from paths.
The inward fork has no branching source, and the outward fork has
no recipient with two sources. This explains why the control stays
at nine.

## What did we forget about the source?

The fourth vertex pairs the Father in the creed with articulation
in the imaginary chain. Each gives the last member of its triad
an origin. Our arrows say nothing about essence. What would rule
out a fourth **person** sharing the divine essence?

In [Trinity.agda](../../agda/Trinity.agda) a weak system assigns
each person in $P$ a divine essence in $O$ by a map
$\epsilon\colon P\to O$. The *fibre* over $o$ collects each
person together with evidence that their essence is $o$. This
pairing is called a dependent sum.

$$
\operatorname{Person}(o)=\sum_{p:P}(\epsilon(p)=o).
$$

Naming three members of one fibre leaves room for a fourth. A closed
profile requires every essence to equal the Father’s ($O$ is contractible)
and gives inverse maps between $P$ and the three positions Father,
Son, and Spirit. Going from a person to a position and back shows
that the names cover everyone. Going the other way shows that the
names are distinct. A separate predicate requires each person to
be eternal.

Without the distinctness condition a weak system can even identify
Father and Son. Any name-preserving map would carry that equality
into its target, so this system admits no such map to a profile
that separates them. This is the obstruction `noUnit`. It rules out
a left adjoint to the inclusion of separated profiles in this weak
category, since its unit would supply precisely that map.

### A source can have two participant positions

How many persons can take part in a single principle of the Spirit’s
procession? In *Laetentur caeli* (1439), the Council of Florence
speaks of Father and Son together as one principle. We can record
both participants while counting the source once.

Let $P$ consist of the Father ($F$), the Son ($S$), and the Spirit
($H$). We write $s(x)$ for a single source and $j(x,y)$ for a joint
source, one expression with two ordered places. The set of possible
sources is thus $D(P)=P+(P\times P)$.

We distinguish generation, procession, and making. In the table
we put the source first and the recipient second. Each profile is
closed in the sense that it admits exactly the facts of origin in
its row.

| Profile | Generation | Procession |
| --- | --- | --- |
| `sole` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(s(F),H)$ |
| `jointPrinciple` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(j(F,S),H)$ |

Both profiles exclude making the Son. Only the source of procession
changes. Treating either row as exhaustive goes beyond the reading
of the creed of 381 (`381`) in the [Florence dialogue](../../sources/09-florence/README.md),
where exclusivity remains open.

#### Reproduce the profile check

The `sole` profile gives the Father alone as the source of the
Spirit’s procession. Will Agda accept the same proof if we change
only the model to one with a joint source? First check the `sole`
row against its own model. Put this in a fresh
`agda/Trial.agda` and run `(cd agda && agda --no-libraries Trial.agda)`
from the repository root.

```agda
{-# OPTIONS --safe --without-K #-}
module Trial where

open import Trinity

example : Profile sole (standard sole)
example = checked sole
```

The check should succeed. Now change `standard sole` to `standard jointPrinciple`
in the type and run the command again, keeping the proof fixed.
It fails because the proof supplies a single source where the new
model uses a joint one.

#### A mixed witness

One profile gives the Father alone, $s(F)$, as the source of the
Spirit’s procession. The other gives Father and Son jointly,
$j(F,S)$. How can we record their agreement that the Spirit has
**some** source? To pair the answers we give persons and sources
separate sorts and use relations to record how each source is
constructed. For a set of persons $P$, let $D(P)$ be the set of
source expressions formed from them. Each profile supplies just
one source for the Spirit, so the product gives us exactly one pair.

$$
u=(s(F),j(F,S))\in D(P)\times D(P).
$$

Could we first pair the people and then construct a source? A single
source would project to two single sources and a joint one to two
joint sources. Since $u$ has one of each, it lies outside the image of
$D(P\times P)\to D(P)\times D(P)$. Even adding people in a third system
cannot yield one expression mapping to both tables by maps that
preserve constructors. The relational comparison allows the mixed
witness because it need not classify every pair as single or joint.
The proofs are `common`, `noUniform`, and `noCommonSource` in
[Origins.agda](../../agda/Origins.agda).

### What belongs over the Son

In the procession tables we distinguished the number of sources
from the number of participants. When we turn to the Son’s will,
we need to say whether we are counting faculties by nature or
attributing a will to the person who acts.

The incarnational record fixes the Son as the one subject. It tags
each will and operation with its nature, divine $d$ or human $h$.
For example, a divine will $u$ and a human will $v$ give us
$(d,u)$ and $(h,v)$. The tags distinguish the two occurrences
even before we compare the wills. For each kind of faculty
we can map this dependent sum to a set of bearers. The identity keeps the
two occurrences distinct, while a constant map to a singleton
merges them. [Independence.agda](../../agda/Independence.agda)
varies the maps for wills and operations independently.

Which counts do the sources warrant? The two readers in the
[dialogue on wills](../../sources/07-wills/README.md) begin with
the *Exposition of faith* of Constantinople III (680–681). The
council counts two natural wills in Christ. Under the rules of
the dialogue, the selected clauses leave the personal count open.
The second reader adds the Anglican–Oriental Orthodox Agreed
Statement on Christology (Cairo revision, 2014). Its §8 attributes
one personal will to Christ while retaining both natural wills.

## Does the fourth witness yield a fourfold?

When we pair the fork $a\to b,a\to c$ with the chain $a\to b\to c$,
we name each pair of like letters after the letter they share.
An arrow between pairs must follow an arrow in each diagram.
Folding the product as far as these names allow leaves four vertices.
Alongside $a$, $b$, and $c$, this core keeps $w=(a,b)$, the pair of
sources for $c$. Do these vertices play four different roles?

We apply the two tests from §7 of *Constructed Theophany*. Does
the vertex produce (an outgoing arrow) and does it receive (an
incoming arrow)? The two digits in a role’s subscript record the
answers in that order, with 1 for yes and 0 for no. With all
vertices in view, the arrows $a\to b$ and $w\to c$ give us only
two roles, producers $Q_{10}=\{a,w\}$ and recipients $Q_{01}=\{b,c\}$.

Could the fold have hidden someone who does both? Such a vertex
would sit in the middle of a two-step walk. Projecting the product
onto the outward fork would carry that walk into the fork, which
has none. Restricting which neighbors count (the boundary) can
only remove witnesses, so it cannot supply the missing $Q_{11}$ role.

When can we apply the tests separately in the two diagrams and
combine the answers? For a boundary $B$, let $c_B(x)$ record an
edge from $x$ into $B$ and $k_B(x)$ an edge from $B$ into $x$.
If we choose boundaries $B$ and $C$ independently, they give a
rectangular boundary $B\times C$ in the product.

$$
\begin{aligned}
c_{B\times C}(x,y)&=c_B(x)\land c_C(y),\\
k_{B\times C}(x,y)&=k_B(x)\land k_C(y).
\end{aligned}
$$

A rectangular boundary allows every pairing of the two sets of
neighbors. We can therefore read off the witnesses in each diagram
or pair them to go back. A correlated boundary can exclude the very
pair we need. A fold can also discard isolated vertices, so tests
that depend on their presence require the full structure. The
results `Bits` and `obstruction` in [Fourfold.agda](../../agda/Fourfold.agda)
cover the rectangular boundary and the missing middle role.

## A different universal question

An index of the creed of 381 can tell us that someone takes their
origin from the Father even after we lose the reader’s choice
between the Son and the Spirit. Suppose instead that we want to
reproduce **every response** of one system. If the response depends
on both an origin and a context, which origins can we afford to
treat as the same?

In the $\Lambda$-system of §8 of *Constructed Theophany*, fixing the
ground fixes the sets of origins $O$, contexts $C$, and response
states $R$. The manifestation map $\mu\colon O\times C\to R$ gives
the response to each origin in each context. For each origin
$o$ we can collect its responses in all contexts into a single
function $\ell(o)$ in the set $R^C$ of functions from $C$ to $R$.
Evaluating that function at a context $c$ gives the response there.
These two steps form a processional chain.

$$
O\xrightarrow{\ell}R^C\xrightarrow{\operatorname{ev}_c}R,
\qquad \ell(o)(c)=\mu(o,c).
$$

The intermediate role is the response law $\ell(o)$, obtained by
currying $\mu$. A response state can in turn supply a list of
vessels via $\sigma\colon R\to V^\ast$, where $V$ is the set of
vessels. Interpretation $\iota\colon R\times V^\ast\to R$ takes a
state and such a list to a state. Neither map updates the origin.
In a stochastic model
a law can return distributions, with sampling data needed to
obtain a trajectory.

How much can we learn about an origin from its responses alone?
Suppose $O=\{0,1\}^2$, $C=R=\{0,1\}$, and
$\mu((x,y),c)=xc$. The response at $c=1$ reveals $x$, while
$c=0$ always gives zero. Even the entire law hides $y$. An
observer with access to the origin can inspect both coordinates.

An exact record can forget $y$ because varying it never changes
a response. In general we put $o\sim o'$ exactly when
$\mu(o,c)=\mu(o',c)$ for all $c$. In sets, $O/{\sim}$ identifies
with the image of $\ell$, since each class corresponds to one
response law and every law in the image comes from an origin.

Suppose we encode each origin by $e(o)$ and use a decoder $d$ to
recover its response in any context. Can two origins with different
response laws share a code? Every exact factorization
$\mu(o,c)=d(e(o),c)$ gives a unique surjection satisfying

$$
e(O)\longrightarrow O/{\sim},\qquad e(o)\longmapsto [o].
$$

If $e(o)=e(o')$, the decoder receives identical inputs for every
$c$, so the two origins have the same response law. This makes
the map well defined. Every class has a representative, and the
formula fixes every value on the reachable image $e(O)$.

[Manifestation.agda](../../agda/Manifestation.agda) proves this
inclusion of kernels, uniqueness of the response decoder on the
reachable image, and the impossibility of recovering both
indistinguishable origins by an extensional decoder. In the
example, a decoder that gives the same answer for equal laws
cannot recover two different values of $y$.

## Verification and scope

Which parts of the comparison can we check by machine? Python
searches for folds of the paired diagrams. Agda independently
checks the proposed maps and proofs for the models we supplied.
To check the formal proofs together, run the following from the
repository root with Agda 2.6.4.3 and its built-ins.

```sh
(cd agda && agda --no-libraries All.agda)
```

For the outward fork $a\to b,a\to c$ paired with the chain
$a\to b\to c$, [Comparisons.agda](../../agda/Comparisons.agda)
certifies the four core sizes under different requirements on
names, apartness, and paths. It supplies `Plain.two`,
`Named.four`, `Separated.nine`, and `Reachable.three` along with the
disjunction and path-order counterexamples.
[Nine.agda](../../agda/Nine.agda) proves injectivity in the nine-cell
example. [Patterns.agda](../../agda/Patterns.agda) supplies
`CoreOf.bound`, showing that every homomorphically equivalent model
has room for the certified core on each sort.

The general square-or-diagonal argument, disjunctions by supports,
and the quotient in sets are paper proofs.

When pairs differing in both coordinates must stay apart and names
are free, counting paths in place of immediate arrows lets us reduce
the comparison with the chain from nine vertices to three. Replacing
the chain with the inward fork $a\to c\leftarrow b$ still requires
nine. And if a middle role requires both an incoming and an outgoing
arrow, the outward fork rules it out even before we fold the product.
To test a proposed common Form we therefore have to say which
relations count and which interpretations we allow. The tests leave
metaphysical priority undecided.

In the creed of 381, the Son’s place beside the Father still belongs
to worship. A pair of answers can preserve a link of origin across
diagrams. It cannot move the Son’s name into the preceding clause
about the Spirit’s procession.

## Further reading

No external edition was consulted for this comparison.

- B. ten Cate, V. Dalmau, M. Funk, and C. Lutz, [*Extremal Fitting Problems for Conjunctive Queries*](https://doi.org/10.1145/3584372.3588655), PODS 2023, §3. The direct product encodes common conjunctive patterns.
- A. Kazda and M. Máróti, [*Constraint Satisfaction Problem*, chapter 2](https://www2.karlin.mff.cuni.cz/~barto/student/csp-notesold.pdf), Definition 2.13 and Theorem 2.14. These give the finite core criterion and uniqueness up to isomorphism.
- [*Catechism of the Catholic Church*, §§245–248](https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_one/article_1/paragraph_2_the_father.html). The discussion of procession motivates the joint expression in the closed model.
