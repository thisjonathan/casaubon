# Casaubon’s fourth witness

The creed of 381 names the Father twice in a few words about the Spirit.
The second time it names the Son alongside him. If we were making an
index of the Spirit’s origins, should we enter both names?

What we enter will affect which parallels a reader can find.
Someone looking under the Father’s name could easily miss another
triad in which the last member takes its origin from the middle one.
How could an index bring the two accounts together without making
them agree about the source?

We begin by asking what the creed says the Father and Son have in
common. Then we compare the creed with an imaginary triad to see how
a pair of answers can preserve a relationship when the names change.
Shortening the index brings out a further risk. It can send a reader
back to the wrong clause.

[Studies and tools](../studies/README.md) · [Reproduction](#reproduce-the-fourth-witness) · [Verification and scope](#verification-and-scope)

## From a clause to an arrow

The local catalog attributes this passage to the creed of Constantinople I
(`381`, [constantinople-spirit](../../sources/catalog.json#L79-L94), 381 column, Spirit clause).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The catalog’s editorial gloss reads “Who proceeds from the Father, who is worshipped
together with Father and Son.” The Son appears alongside the Father in
the worship clause. For procession, then, we enter the Father.
The [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
grants `proceeds(spirit,father)` directly. Reading “from the Father” as
“from the Father alone” would add `soleorigin(spirit,father)` and
[rule out procession from the Son](../../casaubon/corpus.py#L84-L89).
With `381` alone, exclusivity remains `OPEN`. Neither it nor its denial
follows from the selected clauses and rules.

If we extend the index to cover the Son’s own origin, he enters as
a recipient. The mapping gives us `begotten(word,father)`, where
`word` names the Son. Both entries put the recipient first, as in the
[Nicene dialogue](../../sources/01-nicaea/README.md). We draw the
arrows the other way, from source to recipient. If we count generation
and procession alike as immediate links of origin, the two arrows
from the Father form a **fork**.

In the imagined triad a **chain** leads from source through articulation
to enactment. We put enactment in the same position as the Spirit so
that we can ask what leads directly to each. In the table each
letter names a pair of corresponding positions. The chain, the
alignment, and the use of a single arrow for two kinds of origin are
our choices, beyond what the Greek says.

| Comparison name | Fork | Chain |
| --- | --- | --- |
| $a$ | Father | Source |
| $b$ | Son | Articulation |
| $c$ | Spirit | Enactment |
| Arrows | $a\to b,\ a\to c$ | $a\to b,\ b\to c$ |

## Who can fill the blank?

Read $E(x,c)$ as “___ points directly to $c$.” A **witness** is a value
that fills the blank truthfully. The fork offers $a$ (the Father), the
chain $b$ (articulation). Keeping only shared named arrows leaves
$a\to b$ and loses the fact that each diagram gives $c$ a source.
Pooling the arrows gives $c$ two named sources. Neither diagram does that.

We can keep both answers by pairing each vertex of the fork with
each vertex of the chain, in that order. In this **product** each
name $i$ stands for $(i,i)$. In particular, $c$ stands for $(c,c)$,
the Spirit paired with enactment. An arrow must work in both
coordinates, so only $w=(a,b)$ points to $(c,c)$. This fourth vertex
alongside the three named pairs records both answers without adding
a person to the creed. A missing arrow in the fork carries no signed
denial in the dialogue.

How small can we make the index? A **retraction** folds vertices
together, sending arrows to arrows while fixing the names and every
vertex we keep. A smallest such substructure of a finite model is a
**core**. To see what a fold can cost, count the ways to fill each
blank, allowing a named value. The second row asks “Where does $a$ point?”

| Required fact | Fork | Chain | Product | Core |
| --- | --- | --- | --- | --- |
| `E(x,c)` | 1 | 1 | 1 | 1 |
| `E(a,y)` | 2 | 1 | 2 | 1 |

Both rows end in a single answer. Only the first had one all along.
In the second row the chain’s first step always leads to articulation.
A reader can match that step with either the generation of the Son
or the procession of the Spirit. The two arrows out of $(a,a)$ in
the product record the choice in their targets, $(b,b)$ for generation
and $(c,b)$ for procession.

Keeping the name $c$ protects the pair $(c,c)$. It leaves us free
to fold $(c,b)$ onto $(b,b)$, since $(a,a)$ already points there.
If we used the shorter index to find the clause the reader had in
mind, it would send us to the Son even if the reader chose the Spirit.
**A recipient survives, but the reader’s choice can disappear.**

[Named.four and unnamed](../../agda/Comparisons.agda#L145-L163)
certify the core and exclude every named predecessor of $c$ in it.
Starting in the core, we can include an answer in the product and
fold back to the same answer. This is
[CoreOf.compress-expand](../../agda/Patterns.agda#L113-L124).
The proof essay explains why the [reverse trip](../laws/Patterns.md#why-the-other-direction-fails)
can fail even for the identity map on the product.

## Reproduce the fourth witness

Run the examples from the [repository root](../../README.md) with
Python 3.10 or newer and the standard library. Replace `python3.12`
or `python3` with the name of your interpreter as needed. The first
query asks whether the Spirit proceeds from the Father. The second
asks whether the evidence from `381` also establishes that he is the
only source.

```sh
python3.12 -B -m casaubon source 381 'proceeds(spirit,father)'
python3.12 -B -m casaubon source 381 'soleorigin(spirit,father)'
```

The first query prints `SUPPORTED` and credits the Spirit clause.
The second prints `OPEN`. Its `BLOCKED` line explains that `jointnotsole`
could establish a denial of exclusivity given a premise of joint origin,
which the clause lacks.

To check the comparison, use `explore`. It starts with the fork and
chain defined in the program. Changing a source query leaves those
diagrams untouched.

```sh
python3 -m casaubon explore
```

Look for `Immediate, named` among the five cores. This run counts
only direct arrows and fixes all three names. Of the nine pairs,
four remain on the `V` line. On the `E` line, read `(a,b)→(c,c)`
one coordinate at a time. The first entries give `a→c`, from the
Father to the Spirit. The second give `b→c`, from articulation to
enactment. We can cite both diagrams for the existence of an
immediate source even though no single name works in both.

| Arrow relation | Fixed names | Explicit apartness | Core size | Remaining pattern |
| --- | --- | --- | --- | --- |
| Immediate | None | No | 2 | One arrow |
| Immediate | All three | No | 4 | Two disjoint arrows |
| Immediate | None | Yes | 9 | Full product |
| Nonempty path | None | Yes | 3 | Outward fork |
| Nonempty path, inward fork control | None | Yes | 9 | Full product |

The first two runs differ only in whether the names must stay fixed.
Releasing all three lets one arrow stand for both. The last three
runs instead require certain vertices to stay apart.

To reproduce the [assignment table](#who-can-fill-the-blank), count
arrows into $c$ and out of $a$. With names fixed this exhausts the
possible answers. The final assertion checks where the fold sent $(c,b)$.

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

The last four lines give the columns for the fork, chain, product,
and core in turn. They read `1 2`, `1 1`, `1 2`, `1 1`. The first
number counts sources of $c$ and the second counts recipients of $a$.
From product to core only the second count falls. To recover which
clause a reader matched with the first step of the chain, keep the
product.

**Why four suffice.** Pairing three positions with three gives nine
vertices. Pairing two arrows with two gives the four arrows below.
Each row shows how to keep one recipient for its source.

| Source | Targets | Fold |
| --- | --- | --- |
| $(a,a)$ | $(b,b)$ and $(c,b)$ | $(c,b)\mapsto(b,b)$ |
| $(a,b)$ | $(b,c)$ and $(c,c)$ | $(b,c)\mapsto(c,c)$ |

The other endpoints stay fixed. The three unused vertices can go to any retained vertex. This gives a retraction onto $a\to b$ and $w\to c$.

**Why four are necessary.** We want exactly the shared patterns.
Merging two names would add an equality
absent from both inputs. Yet $\exists x\,E(x,c)$ (“someone points to
$c$”) must hold, and each named answer adds an arrow missing from
at least one input. The witness must therefore be a fourth vertex. Any map of
this core to itself preserving names and arrows must fix $w$, the
sole predecessor of $c$. Reading off its coordinates (projecting)
gives a different named vertex on each side.

## Which logic does the comparison preserve?

A finite **pattern** $Q$ asks us to satisfy a list of facts and
equalities, giving the same answer wherever a blank recurs. Asking
whether a solution exists gives a **primitive positive** sentence,
built from atomic formulas and equality by conjunction and existential
quantification (“and” and “there exists”).

The two diagrams share a **signature** of one sort of value (vertices),
three names and one binary relation $E$. In general a signature gives
sorts, constants and relations with a sort for each argument. A solution
is a **homomorphism**, a map assigning values to the elements of $Q$
while respecting sorts, names and facts.

### The product remembers assignments

Write $\operatorname{Hom}(Q,A)$ for all solutions in $A$. The product
$A\times B$ pairs values of like sort and corresponding constants.
A fact holds exactly when both entries give facts. Thus every prescribed
pair of solutions has exactly one joint assignment.

$$
\operatorname{Hom}(Q,A\times B)
\cong \operatorname{Hom}(Q,A)\times\operatorname{Hom}(Q,B).
$$

Read off the two entries to go from left to right. Going back, pair
the answers as $x\mapsto(f(x),g(x))$. This is the product’s universal
mapping property. [Patterns.agda](../../agda/Patterns.agda) proves the
[projection laws and uniqueness](../../agda/Patterns.agda#L80-L93)
by comparing values at each element, regardless of how preservation
of facts was proved.

### The core remembers existence

Folding a solution into the core $K$ of the finite product still
satisfies the list. Conversely, every solution in $K$ already works
in the product. Reading $Q\to K$ as “there is a solution in $K$,” we get

$$
Q\to K \quad\Longleftrightarrow\quad (Q\to A)\ \land\ (Q\to B),
$$

which tells us whether a solution exists. To recover the individual
solutions and their multiplicities, keep the product.

[explore.py](../../casaubon/explore.py) looks for folds that shrink
the model and have no further effect when repeated (proper idempotent
endomorphisms). It fixes names, prunes partial assignments that lose
a fact and composes successive folds. This single-sort core search
can take exponential time. The Agda product allows many sorts.

Why does that search suffice? On a finite model, repeating a
noninjective map to itself that preserves structure eventually puts
every vertex on a cycle. A sufficiently large common multiple of the cycle
lengths fixes every cycle point, giving a proper retraction. Thus
every endomorphism of a finite core is injective and hence reversible
(an automorphism). Between two such cores with maps both ways, both
composites are reversible, so the maps are isomorphisms. This gives
uniqueness up to isomorphism.

## Python reference

### Identify vertices

Use distinct hashable vertices. As with Python dictionary keys, two references
denote the same vertex when `x is y or x == y`. This applies to names, facts,
path joins and fixed points of a retraction. For example, if `v = float("nan")`,
reuse `v` wherever that vertex occurs. A fresh `float("nan")` is a distinct
vertex. The map sending `v` to itself fixes it even though `v == v` is false.

### Declare the arity of an empty table

A relation’s **arity** is the number of places in each row. An arrow
takes two, but an empty table gives `Model(vertices, relations, names)`
no row to count. Use the optional `arities` dictionary to declare
any subset of the arities, including those of empty tables.

Give each relation a nonblank string name and a set of tuples of
model vertices. All rows must match the declared or inferred length.
Declared arities must be nonnegative integers (booleans are rejected).
The optional `names` dictionary maps constants to vertices.

```python
from casaubon.explore import Model, core, product

a = Model((0, 1), {"E": set(), "Ready": {()}}, arities={"E": 2})
b = Model((0,), {"E": {(0, 0)}, "Ready": set()}, arities={"Ready": 0})
p = product(a, b)
k, retract = core(p)
assert p.arities == k.arities == {"E": 2, "Ready": 0}
assert k.relations == {"E": set(), "Ready": set()}
```

The nullary relation `Ready` is true in `a` and false in `b`, so it is false in the product. Its arity stays zero. An undeclared empty table has **unknown** arity and its key is absent from `model.arities`. Products require matching relation and constant names. They retain the known arity from either factor and raise `ValueError` if two known arities disagree, even on empty tables. Two unknowns stay unknown. Declare every empty table when you need a fully specified signature.

## A disjunction breaks the construction

Could our index say that the source of $c$ is **either** $a$ **or**
$b$? Both diagrams satisfy $E(a,c)\lor E(b,c)$. But any ordinary model
that says yes must pick at least one of the two named arrows. Whichever
it includes, it gains a fact missing from one diagram. Even for these
three sentences no such model records exactly the common truths.

We can still track who says what. The **support** of $\varphi$ is
the set of inputs where it holds. “And” intersects supports, while
“or” takes their union. Here each arrow has one supporter and together
they cover both diagrams. This records a change of standpoint without
assuming a rule for gluing local observations.

## Change one assumption at a time

Without names or apartness, read the fork coordinate and fold its
leaves together. The surviving arrow embeds back into the product
as $(a,a)\to(b,b)$. It cannot shrink further since neither input has a loop.

The six alignments at the end of `explore` use `named=True`.
Matching the fork’s root to the start, middle or end of the chain
(`abc`, `bac`, `cab`) gives sizes four, three and four respectively.
Exchanging the leaves repeats each result. The two fours hide a
difference. At the start we need two arrows, at the end one arrow
beside two isolated names. In the middle one named vertex is isolated.

With `apart=True`, each input carries the positive relation $\operatorname{Apart}(x,y)$ for distinct $x,y$. Two pairs in the product are apart exactly when they differ in **both** coordinates. For example, $(a,a)$ and $(a,b)$ are distinct pairs, but their first projections agree. Ordinary inequality of pairs would fail preservation by that projection.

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

The first assertion checks the last three sizes in the output.
The next two show why **order matters**. With `reach=True` we count
nonempty paths before pairing arrows, so the fork’s one step from
$a$ to $c$ can match two in the chain. Closing the product afterwards
requires walks of equal length, and the fork has no two-step walk.
The control replaces the chain with the inward fork $a\to c\leftarrow b$.

### Why nine becomes three

**Proposition.** Let $A,B$ be directed graphs with $n\ge 2$ vertices each, at least one edge each, no constants and full apartness. The product core has size $n$ if a bijective edge-preserving map exists in either direction. Otherwise it has size $n^2$.

**Proof.** Each output coordinate of an endomorphism colors the $n\times n$ board with $n$ available colors. Cells in different rows and different columns must have different colors. A color class lies in a single row or column. Indeed, if two cells of a color occupy different columns, they share a row, and every other cell of that color must lie in that row. Each class has at most $n$ cells. Counting forces all classes to be full lines, and disjointness forces the lines to be parallel.

Each output coordinate is therefore a permuted projection. When the coordinates use different axes, the endomorphism is bijective. When they use the same axis, one coordinate gives a bijective edge-preserving map between the factors. Preservation follows by pairing any edge of that axis with a fixed edge of the other graph.

Conversely, given such a map $f\colon A\to B$, a retraction onto its graph is given by $(x,y)\mapsto(x,f(x))$. All distinct vertices of this graph are apart, so it is already a core. The other direction is symmetric. $\square$

The immediate chain has no branching vertex and the fork has no
two-step walk, ruling out both bijections. After path closure the
chain gains $a\to c$, so matching like letters carries both fork
arrows into the chain. The inward fork still has no branching source,
and the outward fork has no recipient with two sources. This explains
why the control stays at nine.

## What did we forget about the source?

The fourth witness answered a question about arrows. Could a fourth
person enter the account as easily? In [Trinity.agda](../../agda/Trinity.agda)
a weak system assigns each person in $P$ a divine essence in $O$
by a map $\epsilon\colon P\to O$. The *fibre* over $o$ collects each
person together with evidence that their essence is $o$. This pairing
is called a dependent sum.

$$
\operatorname{Person}(o)=\sum_{p:P}(\epsilon(p)=o).
$$

Naming three members of one fibre leaves room for a fourth. A closed
profile requires every essence to equal the Father’s ($O$ is contractible)
and gives inverse maps between $P$ and the three positions Father, Son
and Spirit. Going from a person to a position and back shows that the
names cover everyone. Going the other way shows that the names are
distinct. A separate predicate requires each person to be eternal.

A weak system can even identify Father and Son. Any name-preserving
map would carry that equality into its target, so there is no such
map to a profile that separates them. This is the obstruction `noUnit`.
It rules out a left adjoint to the inclusion of separated profiles
in this weak category, since its unit would supply precisely that map.

### A source can have two participant positions

The closed profiles distinguish generation, procession and making.
For persons $F,S,H$ (Father, Son, Spirit), a source in
$D(P)=P+(P\times P)$ can be single $s(x)$ or joint $j(x,y)$.
The latter is one expression with two ordered places. Each profile
admits exactly the facts in its row.

| Profile | Generation | Procession |
| --- | --- | --- |
| `sole` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(s(F),H)$ |
| `jointPrinciple` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(j(F,S),H)$ |

Both profiles exclude making the Son. Only the source of procession
changes. The joint expression draws on Florence’s language of a single
principle. Closing the tables goes beyond the reading of `381` in the
[Florence dialogue](../../sources/09-florence/README.md), where exclusivity
remains open.

#### Reproduce the profile check

Agda checks whether a proof fits the claim written above it. To check
the `sole` row against its own model, put this in a fresh `agda/Trial.agda`
and run `(cd agda && agda --no-libraries Trial.agda)` from the repository root.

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

We can still ask whether **some** source fills the blank in both
procession tables. Give persons and sources separate sorts and use
relations to record how each source is constructed. As with the fork
and chain, we get exactly one pair of answers.

$$
u=(s(F),j(F,S))\in D(P)\times D(P).
$$

Could we first pair the people and then construct a source? A single
source would project to two single sources, a joint one to two joint
sources. Since $u$ has one of each, it lies outside the image of
$D(P\times P)\to D(P)\times D(P)$. Even adding people in a third system
cannot yield one expression mapping to both tables by maps that
preserve constructors. The relational comparison allows the mixed
witness. The proofs are `common`, `noUniform` and `noCommonSource` in
[Origins.agda](../../agda/Origins.agda).

### What belongs over the Son

The incarnational record fixes one subject and tags wills and operations
by nature. For distinct natures $d,h$, the first entries distinguish
$(d,u)$ from $(h,v)$. A map from this dependent sum to the bearers can
keep them distinct (the identity) or merge them (a constant map to a
singleton). [Independence.agda](../../agda/Independence.agda) varies
the two maps independently. The [dialogue on wills](../../sources/07-wills/README.md)
shows why a count of natural faculties can leave the personal count open.

## Does the fourth witness yield a fourfold?

Four vertices might suggest four roles. To try the two tests from
§7 of *Constructed Theophany*, count an outgoing arrow as producing
and an incoming one as receiving. With all vertices in view, the core
has producers $Q_{10}=\{a,w\}$ and recipients $Q_{01}=\{b,c\}$.
Nobody does both. Anyone who did would sit in the middle of a two-step
walk. A homomorphism to the outward fork would carry that walk into
the fork, which has none. Restricting which neighbors count (the
boundary) cannot supply the missing $Q_{11}$ role.

For a boundary $B$, let $c_B(x)$ record an edge from $x$ into $B$ and $k_B(x)$ an edge from $B$ into $x$. On a rectangular boundary in the product,

$$
\begin{aligned}
c_{B\times C}(x,y)&=c_B(x)\land c_C(y),\\
k_{B\times C}(x,y)&=k_B(x)\land k_C(y).
\end{aligned}
$$

A rectangular boundary allows every pairing of the two sets of
neighbors. We can therefore read off the witnesses in each diagram
or pair them to go back. A correlated boundary can exclude the very
pair we need. And since a fold can discard isolated vertices, tests
that depend on their presence require the full structure. See `Bits`
and `obstruction` in [Fourfold.agda](../../agda/Fourfold.agda).

## A different universal question

We lost a reader’s choice while keeping a correct answer. How much
can we forget about **one** system and still reproduce every response?
In the $\Lambda$-system of §8, fixing the ground gives the manifestation
map $\mu\colon O\times C\to R$. It takes an origin and a context to a
response state. Write down the responses for one origin in every
context, then look up the entry for $c$. This gives a processional chain

$$
O\xrightarrow{\ell}R^C\xrightarrow{\operatorname{ev}_c}R,
\qquad \ell(o)(c)=\mu(o,c).
$$

The intermediate role is the response law $\ell(o)$, obtained by currying $\mu$. A vessel enters at $\sigma\colon R\to V^\ast$, with interpretation $\iota\colon R\times V^\ast\to R$. Neither map updates the origin. In a stochastic model a law can return distributions, with sampling data needed to obtain a trajectory.

Two origins satisfy $o\sim o'$ exactly when $\mu(o,c)=\mu(o',c)$ for all $c$. In sets, $O/{\sim}$ identifies with the image of $\ell$. Any exact factorization $\mu(o,c)=d(e(o),c)$ supplies a unique surjection

$$
e(O)\longrightarrow O/{\sim},\qquad e(o)\longmapsto [o].
$$

Equality of encodings forces equality of response laws, so the map is well defined. Every class has a representative, and the formula fixes every value on the reachable image.

For example, suppose $O=\{0,1\}^2$, $C=R=\{0,1\}$ and $\mu((x,y),c)=xc$. The response at $c=1$ reveals $x$. Even the entire law hides $y$. An observer with access to the origin can inspect both coordinates. [Manifestation.agda](../../agda/Manifestation.agda) proves the kernel inclusion, uniqueness of the decoder on the reachable image and the impossibility of recovering both indistinguishable origins by an extensional decoder.

## Verification and scope

To check the formal proofs together, run the following from the
repository root with Agda 2.6.4.3 and its built-ins.

```sh
(cd agda && agda --no-libraries All.agda)
```

[Comparisons.agda](../../agda/Comparisons.agda) supplies `Plain.two`, `Named.four`, `Separated.nine` and `Reachable.three` along with the disjunction and path-order counterexamples. [Nine.agda](../../agda/Nine.agda) proves injectivity in the nine-cell example. [Patterns.agda](../../agda/Patterns.agda) supplies `CoreOf.bound`, showing that every homomorphically equivalent model has room for the certified core on each sort.

The general square-or-diagonal argument, disjunctions by supports
and the quotient in sets are paper proofs. Python searches independently
of Agda. The inward fork and the missing middle role show why testing
a proposed common Form requires choosing relations and allowable
interpretations in advance. The tests leave metaphysical priority
undecided.

Back in the creed, the Son’s place beside the Father still belongs
to worship. A pair of answers can preserve a link of origin across
diagrams. It cannot move the Son’s name into the preceding clause.

## Further reading

No external edition was consulted for this comparison.

- B. ten Cate, V. Dalmau, M. Funk and C. Lutz, [*Extremal Fitting Problems for Conjunctive Queries*](https://doi.org/10.1145/3584372.3588655), PODS 2023, §3. The direct product encodes common conjunctive patterns.
- A. Kazda and M. Máróti, [*Constraint Satisfaction Problem*, chapter 2](https://www2.karlin.mff.cuni.cz/~barto/student/csp-notesold.pdf), Definition 2.13 and Theorem 2.14. These give the finite core criterion and uniqueness up to isomorphism.
- [*Catechism of the Catholic Church*, §§245–248](https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_one/article_1/paragraph_2_the_father.html). The discussion of procession motivates the joint expression in the closed model.
