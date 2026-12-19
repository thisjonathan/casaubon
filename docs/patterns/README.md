# Casaubon’s fourth witness

**How much of an argument survives when the witnesses change?**
A fork and a chain agree that someone points to $c$. They disagree about
who it is. Keeping the three names and exactly the shared existential conjunctions
requires a fourth vertex. Even then, two answers to the question “Where
does $a$ point?” become one.

[Studies and tools](../studies/README.md) · [Reproduction](#reproduce-the-fourth-witness) · [Verification and scope](#verification-and-scope)

## From a clause to an arrow

The local catalog attributes this passage to the creed of Constantinople I
(`381`, [constantinople-spirit](../../sources/catalog.json#L79-L94), 381 column, Spirit clause).

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

The catalog’s editorial gloss reads “Who proceeds from the Father, who is worshipped
together with Father and Son.” The Son appears alongside the Father in
the worship clause. The [mapping of the Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
grants `proceeds(spirit,father)` directly. Reading “from the Father” as
“from the Father alone” would add `soleorigin(spirit,father)` and
[rule out procession from the Son](../../casaubon/corpus.py#L84-L89).
With `381` alone, `soleorigin(spirit,father)` remains `OPEN`. Neither sign follows in this fragment.

The same document grants `begotten(word,father)`, also recipient first,
as in the [Nicene dialogue](../../sources/01-nicaea/README.md). In the
following hypothetical comparison, a single arrow $E$ runs from source
to recipient for both generation and procession. This choice gives the
fork. The chain represents two stages of a processional triad. The
alignment is ours. Neither the chain nor the identification of the two
kinds of arrow comes from the Greek.

| Comparison name | Fork | Chain |
| --- | --- | --- |
| $a$ | Father | Source |
| $b$ | Son | Articulation |
| $c$ | Spirit | Enactment |
| Arrows | $a\to b,\ a\to c$ | $a\to b,\ b\to c$ |

## Who can fill the blank?

There is one sort of vertex, three fixed names and one binary relation
of immediate arrows. The only shared named arrow is $a\to b$.
Restricting agreement to named facts would therefore lose
$\exists x\,E(x,c)$. The fork supplies $a$ and the chain supplies $b$.
Pooling the arrows would instead give $c$ two named predecessors.

In the product each name $i$ denotes $(i,i)$. The sole predecessor of
$(c,c)$ is $w=(a,b)$, since each coordinate must supply its own arrow.
This fourth vertex records a pair of choices. It adds no person to either
input. Nor does the absence of another arrow in the fork supply a signed
denial in the dialogue.

A **core** is a smallest retract of a finite structure. A retraction maps
the structure onto a substructure and fixes every retained element.
Here are the counts of assignments with the names fixed. A variable
may take a named value.

| Required fact | Fork | Chain | Product | Core |
| --- | --- | --- | --- | --- |
| `E(x,c)` | 1 | 1 | 1 | 1 |
| `E(a,y)` | 2 | 1 | 2 | 1 |

The second row distinguishes two senses of uniqueness. Given a choice
of target in each input, exactly one ordered pair has those projections.
But the fork offers two choices. The product thus admits both $(b,b)$
and $(c,b)$ as targets of $(a,a)$. Retraction sends both to $(b,b)$.
After inclusion back into the product the fork’s choice of $c$ is lost.
No assignment in the core projects to that original pair of choices.

[Named.four and unnamed](../../agda/Comparisons.agda#L145-L163)
certify the core and exclude every named predecessor of $c$.
[CoreOf.compress-expand](../../agda/Patterns.agda#L113-L124) proves
the round trip that **starts in the core**. The [reverse trip](../laws/Patterns.md#why-the-other-direction-fails)
fails even for the identity on the product. These laws concern maps
of models. The historical interpretation and the Python enumeration
remain separate.

## Reproduce the fourth witness

The commands and Python examples run from the [repository root](../../README.md)
with Python 3.10 or newer and the standard library.

```sh
python3.12 -B -m casaubon source 381 'proceeds(spirit,father)'
python3.12 -B -m casaubon source 381 'soleorigin(spirit,father)'
```

The first query returns `SUPPORTED` by direct grant, the second `OPEN`.
The graph experiment runs separately.

```sh
python3 -m casaubon explore
```

The program prints five cores and tries all six alignments of the named vertices.

| Arrow relation | Fixed names | Explicit apartness | Core size | Remaining pattern |
| --- | --- | --- | --- | --- |
| Immediate | None | No | 2 | One arrow |
| Immediate | All three | No | 4 | Two disjoint arrows |
| Immediate | None | Yes | 9 | Full product |
| Nonempty path | None | Yes | 3 | Outward fork |
| Nonempty path, inward fork control | None | Yes | 9 | Full product |

In each row of the [assignment table](#who-can-fill-the-blank), the names fix three images. Scanning the outgoing
or incoming edges exhausts the remaining variable.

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

The last four lines give the table by columns, `1 2`, `1 1`, `1 2`, `1 1`.

**Why four suffice.** The full product has nine vertices and four arrows. The table gives all the folds involving an edge.

| Source | Targets | Fold |
| --- | --- | --- |
| $(a,a)$ | $(b,b)$ and $(c,b)$ | $(c,b)\mapsto(b,b)$ |
| $(a,b)$ | $(b,c)$ and $(c,c)$ | $(b,c)\mapsto(c,c)$ |

The other endpoints stay fixed. The three unused vertices can go to any retained vertex. This gives a retraction onto $a\to b$ and $w\to c$.

**Why four are necessary.** A model of exactly the shared patterns must
keep the three names distinct. Identifying two would introduce an equality
absent from both inputs. It must realize $\exists x\,E(x,c)$, yet each
named choice would introduce an arrow absent from at least one input.
That leaves only a fourth vertex as witness.

In the displayed model every endomorphism fixes the three names. It must
fix $w$ as well, since $w$ is the unique predecessor of $c$. Thus the
four-vertex structure has no proper retract. Each projection identifies
$w$ with a different named vertex.

## Which logic does the comparison preserve?

The inputs interpret a common signature of sorts, constants and relation symbols with specified argument sorts. A finite pattern $Q$ uses its elements as variables, its names as constraints and its facts as atomic requirements. A realization is a homomorphism preserving sorts, names and facts. Existence of a realization expresses a **primitive positive** sentence, built from atomic formulas and equality by conjunction and existential quantification.

### The product remembers assignments

The product $A\times B$ pairs elements sort by sort and pairs corresponding constants. A relation holds on a tuple exactly when it holds on both projections. For each $Q$ we obtain

$$
\operatorname{Hom}(Q,A\times B)
\cong \operatorname{Hom}(Q,A)\times\operatorname{Hom}(Q,B).
$$

The projections give one direction. The inverse sends $(f,g)$ to $x\mapsto(f(x),g(x))$. The projections determine both coordinates. [Patterns.agda](../../agda/Patterns.agda) proves the [projection laws and uniqueness](../../agda/Patterns.agda#L80-L93) pointwise on elements. Different proofs of fact preservation do not affect this comparison.

### The core remembers existence

Let $K$ be a core of the finite product. The inclusion and retraction give the two implications

$$
Q\to K \quad\Longleftrightarrow\quad (Q\to A)\ \land\ (Q\to B),
$$

where an arrow means that a homomorphism exists. Individual realizations can merge. The product retains their identities and multiplicities.

For a noninjective endomorphism of a finite structure, a sufficiently large power sends every element onto a cycle. If the exponent is a multiple of all cycle lengths, every cycle point is fixed. This gives a proper retraction. Hence every endomorphism of a finite core is injective and therefore an automorphism. If two finite cores admit maps both ways, both composites are automorphisms, so the maps are isomorphisms. This proves uniqueness up to isomorphism.

[explore.py](../../casaubon/explore.py) searches directly for proper idempotent endomorphisms. It fixes names, prunes assignments as soon as an assigned fact would be lost, and composes successive retractions. The search is exponential. The Python search has one sort. The Agda product supports many.

## Python reference

### Identify vertices

Use distinct hashable vertices. As with Python dictionary keys, two references
denote the same vertex when `x is y or x == y`. This applies to names, facts,
path joins and fixed points of a retraction. For example, if `v = float("nan")`,
reuse `v` wherever that vertex occurs. A fresh `float("nan")` is a distinct
vertex. The map sending `v` to itself fixes it even though `v == v` is false.

### Declare the arity of an empty table

`Model(vertices, relations, names)` still infers arities from rows. Use a set of tuples per relation and an optional dictionary from constant names to vertices. Relation names must be nonblank strings. The optional `arities` dictionary can specify any subset of the relations, including empty ones. Each declared arity must be a nonnegative integer (booleans are rejected). Every row must have the required length and use only model vertices.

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

Both inputs satisfy $E(a,c)\lor E(b,c)$. Neither disjunct holds in both. An ordinary structure satisfying the disjunction must satisfy at least one disjunct. No such structure can have exactly the common truths of these inputs in a language containing these three sentences.

In the indexed family of inputs, the support of $\varphi$ is the set of indices where it holds. Conjunction intersects supports and disjunction takes their union. Here the disjuncts have complementary singleton supports. This already models a change of standpoint without assuming any rule for gluing local observations.

## Change one assumption at a time

Without names or apartness, projection to the fork followed by a fold of its two leaves gives a single arrow. The product contains the shared edge $(a,a)\to(b,b)$ as a section. Neither input has a loop, so the resulting edge cannot collapse further.

With `named=True`, the six matchings fall into three pairs. Sending the fork’s root to the first, middle or final vertex of the chain gives core sizes four, three or four, respectively. Only the first case retains two arrows. In the middle case a named vertex is isolated.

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

**Order matters.** Closing the inputs under nonempty paths lets one arrow of the fork match two arrows of the chain. Closing the product afterwards requires the two walks to have the same length. In this example the fork has no walk of length two. If we instead use the inward fork $a\to c\leftarrow b$ as the second input, even prior closure leaves a nine-element core.

### Why nine becomes three

**Proposition.** Let $A,B$ be directed graphs with $n\ge 2$ vertices each, at least one edge each, no constants and full apartness. The product core has size $n$ if a bijective edge-preserving map exists in either direction. Otherwise it has size $n^2$.

**Proof.** Each output coordinate of an endomorphism colors the $n\times n$ board with $n$ available colors. Cells in different rows and different columns must have different colors. A color class lies in a single row or column. Indeed, if two cells of a color occupy different columns, they share a row, and every other cell of that color must lie in that row. Each class has at most $n$ cells. Counting forces all classes to be full lines, and disjointness forces the lines to be parallel.

Each output coordinate is therefore a permuted projection. When the coordinates use different axes, the endomorphism is bijective. When they use the same axis, one coordinate gives a bijective edge-preserving map between the factors. Preservation follows by pairing any edge of that axis with a fixed edge of the other graph.

Conversely, given such a map $f\colon A\to B$, a retraction onto its graph is given by $(x,y)\mapsto(x,f(x))$. All distinct vertices of this graph are apart, so it is already a core. The other direction is symmetric. $\square$

The immediate chain has no branching vertex and the fork has no two-step walk, ruling out both bijections. After path closure the chain acquires $a\to c$ and the identity on positions maps the fork into the chain.

## What did we forget about the source?

[Trinity.agda](../../agda/Trinity.agda) distinguishes a weak system from a closed profile. With $O$ the divine essences, $P$ the persons and $\epsilon\colon P\to O$ their assignment, the fibre over $o$ is a dependent sum

$$
\operatorname{Person}(o)=\sum_{p:P}(\epsilon(p)=o).
$$

Three distinguished elements of one fibre still allow a fourth. A profile therefore makes $O$ contractible and gives inverse maps between $P$ and the three positions named Father, Son and Spirit. One inverse law proves coverage, the other distinction. An additional predicate requires each person to be eternal.

A weak system can identify Father and Son. Any name-preserving map carries that equality to the target, so this system has no map to a separated profile. In particular, the inclusion of separated profiles in this weak category has no left adjoint. Its unit would have to supply just such a map. The obstruction is `noUnit`.

### A source can have two participant positions

The closed profiles distinguish generation, procession and making. The source type $D(P)=P+(P\times P)$ has constructors $s(x)$ and $j(x,y)$. A joint source is one expression with two ordered places. The following profiles close their origin tables under exactly the listed facts.

| Profile | Generation | Procession |
| --- | --- | --- |
| `sole` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(s(F),H)$ |
| `jointPrinciple` | $\operatorname{Gen}(s(F),S)$ | $\operatorname{Proc}(j(F,S),H)$ |

Both profiles exclude making the Son. The joint constructor draws on the language of a single principle at Florence. Closing the tables is an extra modeling assumption. In the [Florence dialogue](../../sources/09-florence/README.md), the mere absence of an exclusivity clause leaves the question open.

#### Reproduce the profile check

To test the distinction with the type checker, put this in a fresh `agda/Trial.agda` and run `(cd agda && agda --no-libraries Trial.agda)` from the repository root.

```agda
{-# OPTIONS --safe --without-K #-}
module Trial where

open import Trinity

example : Profile sole (standard sole)
example = checked sole
```

Change `standard sole` to `standard jointPrinciple` in the type while keeping the proof fixed. The new model uses a different source constructor, so the supplied proof fails to type-check.

#### A mixed witness

Persons and sources now occupy separate sorts, with relations recording the constructor graphs. In the product the Spirit has the unique procession witness

$$
u=(s(F),j(F,S))\in D(P)\times D(P).
$$

It lies outside the image of $D(P\times P)\to D(P)\times D(P)$. Projecting the people in one source expression preserves the constructor on both sides. The two coordinates of $u$ use different constructors. Even a third system with additional persons cannot supply a single constructed witness mapping to both tables by constructor-preserving maps. The proofs are `common`, `noUniform` and `noCommonSource` in [Origins.agda](../../agda/Origins.agda). The comparison is possible because its relational vocabulary admits this mixed witness.

### What belongs over the Son

The incarnational record fixes one subject and indexes wills and operations by nature. For distinct natures $d,h$, tagged occurrences $(d,u)$ and $(h,v)$ are distinct by first projection. A map out of the dependent sum identifies their bearers. The identity and the constant map to a singleton illustrate two choices on the same base. [Independence.agda](../../agda/Independence.agda) varies those choices independently for wills and operations. The [dialogue on wills](../../sources/07-wills/README.md) shows why the axis of a count matters.

## Does the fourth witness yield a fourfold?

In the two tests from §7 of *Constructed Theophany*, we count an outgoing arrow as producing and an incoming arrow as receiving. At the full boundary the four-vertex core has producers $Q_{10}=\{a,w\}$ and recipients $Q_{01}=\{b,c\}$. Nobody does both. More generally, a homomorphism to the outward fork would send any two-step walk to a two-step walk there. The fork has none. Restricting the boundary cannot supply the missing $Q_{11}$ role under this interpretation.

For a boundary $B$, let $c_B(x)$ record an edge from $x$ into $B$ and $k_B(x)$ an edge from $B$ into $x$. On a rectangular boundary in the product,

$$
\begin{aligned}
c_{B\times C}(x,y)&=c_B(x)\land c_C(y),\\
k_{B\times C}(x,y)&=k_B(x)\land k_C(y).
\end{aligned}
$$

Projection proves one direction and pairing witnesses proves the other. A correlated boundary can exclude the pair. Also, taking a core can discard isolated vertices. Tests that depend on their presence require the full structure. The local proofs include `Bits` and `obstruction` in [Fourfold.agda](../../agda/Fourfold.agda).

## A different universal question

How much information about **one** system is needed to reproduce its responses? In the $\Lambda$-system of §8, fixing the ground gives the manifestation map $\mu\colon O\times C\to R$. Here $O$ denotes origins, $C$ contexts and $R$ response states. Currying and then fixing a context $c$ gives a processional chain

$$
O\xrightarrow{\ell}R^C\xrightarrow{\operatorname{ev}_c}R,
\qquad \ell(o)(c)=\mu(o,c).
$$

The intermediate role is the law. A vessel enters at $\sigma\colon R\to V^\ast$, with interpretation $\iota\colon R\times V^\ast\to R$. Neither map updates the origin. In a stochastic model a law can return distributions, with sampling data needed to obtain a trajectory.

Two origins satisfy $o\sim o'$ exactly when $\mu(o,c)=\mu(o',c)$ for all $c$. In sets, $O/{\sim}$ identifies with the image of $\ell$. Any exact factorization $\mu(o,c)=d(e(o),c)$ supplies a unique surjection

$$
e(O)\longrightarrow O/{\sim},\qquad e(o)\longmapsto [o].
$$

Equality of encodings forces equality of response laws, so the map is well defined. Every class has a representative, and the formula fixes every value on the reachable image.

For example, suppose $O=\{0,1\}^2$, $C=R=\{0,1\}$ and $\mu((x,y),c)=xc$. The response at $c=1$ reveals $x$. Even the entire law hides $y$. An observer with access to the origin can inspect both coordinates. [Manifestation.agda](../../agda/Manifestation.agda) proves the kernel inclusion, uniqueness of the decoder on the reachable image and the impossibility of recovering both indistinguishable origins by an extensional decoder.

## Verification and scope

From the repository root, with Agda 2.6.4.3 and its built-ins, run

```sh
(cd agda && agda --no-libraries All.agda)
```

[Comparisons.agda](../../agda/Comparisons.agda) supplies `Plain.two`, `Named.four`, `Separated.nine` and `Reachable.three` along with the disjunction and path-order counterexamples. [Nine.agda](../../agda/Nine.agda) proves injectivity in the nine-cell example. [Patterns.agda](../../agda/Patterns.agda) supplies `CoreOf.bound`, showing that every homomorphically equivalent model has room for the certified core on each sort.

The general square-or-diagonal argument, the treatment of disjunctions by supports, and the quotient in sets above are paper proofs. The Python search runs independently of Agda. A test of a proposed common Form requires a choice of relations and allowable interpretations in advance. The missing middle role and the inward fork show how an analogy can fail. These tests leave metaphysical priority undecided.

## Further reading

These bibliographic references are retained for orientation. No external edition was consulted for this comparison.

- B. ten Cate, V. Dalmau, M. Funk and C. Lutz, [*Extremal Fitting Problems for Conjunctive Queries*](https://doi.org/10.1145/3584372.3588655), PODS 2023, §3. The direct product encodes common conjunctive patterns.
- A. Kazda and M. Máróti, [*Constraint Satisfaction Problem*, chapter 2](https://www2.karlin.mff.cuni.cz/~barto/student/csp-notesold.pdf), Definition 2.13 and Theorem 2.14. These give the finite core criterion and uniqueness up to isomorphism.
- [*Catechism of the Catholic Church*, §§245–248](https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_one/article_1/paragraph_2_the_father.html). The discussion of procession motivates the joint expression in the closed model.
