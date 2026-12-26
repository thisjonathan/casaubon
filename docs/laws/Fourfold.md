# When do two boundary witnesses combine?

In the [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold),
an outgoing bit asks for an arrow **to** the boundary. An incoming bit asks
for an arrow **from** it. The query point itself can lie outside the boundary.

## Which way does the arrow run?

In the [Spirit clause of the creed attributed to 381](../../sources/catalog.json#L79-L94),
the Spirit proceeds from the Father. The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
puts the recipient first in `proceeds(spirit,father)`, just as it does
in `begotten(word,father)`. Yet the [fork](../patterns/README.md#from-a-clause-to-an-arrow)
draws both arrows **from** the Father. If we drew them in argument order
and kept calling the tail the producer, the Father would change from
producer to recipient at the full boundary. Reading the arrow as
“receives from” would instead require us to exchange the tests as well.
The passage and its grants stay fixed under either drawing convention.

The profile at x records the bits in **outgoing, incoming** order. For any type X
in Agda’s `Set`, binary relation E and boundary predicate B, reversing E
keeps x and B fixed. The very endpoint that x reached now points to x,
with the same membership and arrow evidence. This works in both directions,
so a proof excluding a witness also travels with its test.
In [Fourfold](../../agda/Fourfold.agda), `Transpose.swap` therefore exchanges
10 and 01 while preserving 11 and 00. By `Transpose.fixed` only 11 and 00
stay fixed in this order. The unordered pair always survives. Thus the
[four-vertex core](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
still lacks a middle after reversal, even though its producers and
recipients trade places. The argument assumes evidence for each reported bit,
including a function to the empty type for a zero. It neither decides
arbitrary predicates nor treats a missing arrow as a signed denial.

Agreement at one boundary can conceal an asymmetric relation. Even the
empty boundary gives 00 everywhere. Across **all** boundaries and points,
the two witness types imply each other exactly when every arrow has a
reverse. In `Transpose.sufficient` the reverse arrow keeps the same
endpoint. For `Transpose.necessary`, an arrow x → y gives outgoing
evidence at x for the singleton {y}. Any incoming witness must then
start at y. This stronger test works without deciding either bit and
requires no equality between proofs.

In a product, reversing every arrow reverses **both** coordinates.
`Transpose.productSwap` applies even to a diagonal boundary, since the
same joint endpoint survives. The rectangular hypothesis in `Bits`
enters only when we try to build that endpoint from separate witnesses.
On B × C the new outgoing bit is the conjunction of the old incoming
bits in the factors, and the new incoming bit combines the old outgoing bits.

For the sole arrow a → b and boundary {b}, `Transpose.asymmetric` gives
10 at a. Pairing this witness with itself in `Transpose.square` gives
10 at (a,a) for {(b,b)}, hence 01 after full reversal. Reversing just
the first factor leaves neither a common outgoing direction nor a common
incoming one, giving 00 in `Transpose.oneFactor`.

The [finite check](../../tests/test_theorem_transpose.py) tests all 16
relations on two vertices, including loops, against all four boundaries
at both points. The product counterexample uses only the two endpoints
of the Agda example. Its isolated third vertex contributes no witness.

## Can a larger boundary reveal a middle?

Who receives and also produces? In the hypothetical chain a → b → c,
the answer depends on which endpoints count. With only b in the boundary,
neither neighbour counts. With all three vertices admitted, b receives
from a and produces c. Both arrows were present throughout.

| Boundary | Incoming witnesses at b | Outgoing witnesses at b |
| --- | --- | --- |
| {b} | none | none |
| {a,b} | a | none |
| {a,b,c} | a | c |
| {a,c} | a | c |

The last row shows why the question concerns the two neighbours. A middle
need not belong to the boundary itself. In [Fourfold.agda](../../agda/Fourfold.agda),
`ChainGrowth.noSmallMiddle` excludes a middle **anywhere** for {b}.
`ChainGrowth.fullMiddle` supplies both witnesses at b for the full boundary.
`ChainGrowth.notStable` uses the inclusion of the first boundary in the
full one to refute persistence of absence at b.

For any type X in `Set`, fix a binary relation E on X and a query x.
An inclusion B ⊆ C supplies a function from B(u) to C(u) at every u.
`BoundaryGrowth.incoming` carries a witness u → x across that inclusion.
`BoundaryGrowth.outgoing` does the same for x → v. Each keeps the endpoint
and arrow and applies the function only to the membership proof. Hence a
middle persists upwards, and its absence passes downwards by composition.

**When does absence persist upwards?** For a given B, every C containing B
lacks a middle at x exactly when no two-step walk u → x → v exists in E.
`BoundaryGrowth.stable` forgets the boundary memberships and applies the
obstruction to the two arrows. Conversely, `BoundaryGrowth.forcesNoWalk`
tests the full boundary, which contains B and admits both endpoints of
any proposed walk. The endpoints may coincide. No finiteness or decision
procedure is required. Absence here means a function to the empty type.

This explains the stronger conclusion for the named four-vertex example
in the [comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold).
Its `noMiddle` excludes the walk itself, so every boundary fails to supply
the role. Enlarging **E** changes that premise. At the full boundary,
`ChainGrowth.noSingleMiddle` rules out a middle for the sole arrow a → b.
`addStep` embeds that relation in the chain on the same vertices. Adding
b → c supplies the missing arrow at b even though c already counted.
These are tests of immediate arrows under a chosen interpretation.
They assert neither a signed denial nor uniqueness of a map.

The [independent Python check](../../tests/test_theorem_boundary_growth.py)
compares endpoint sets at all three vertices for all 27 inclusions among
the eight boundaries, separately for each relation. Each vertex can be
outside both sets, in the larger alone, or in both.

## Who supplies both arrows?

The distinction between the Son’s generation and the Spirit’s procession
matters even after we agree to draw both as arrows. In the
[Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
as mapped for `381`, both start at the Father. Pooling those two arrows
therefore gives the Father two recipients and still gives the Son none.
The [Spirit clause](../../sources/catalog.json#L79-L94) names the Son
alongside the Father in worship. Does the Son also participate in
procession? Reading “from the Father” as exclusive would
[rule that out](../../casaubon/corpus.py#L84-L89).
The selected fragment leaves it open. An arrow from the Son to the
Spirit would require an additional premise.

The hypothetical chain isolates the effect of such a premise by keeping
only the arrow of generation a → b in E and placing the proposed b → c
in F. At the full boundary the Son (b) has profile 01 in E and 10 in F,
with the outgoing bit first. The union gives him 11, witnessed by c
and a (`SplitChain.pooled`), although each relation
separately lacks a middle anywhere (`SplitChain.neither`). The earlier
boundary argument kept the arrows fixed. Here the boundary stays fixed
and the two arrows come from different relations.

For any two immediate relations E and F on the same type X in `Set`,
fix one boundary B and one point x. Each bit of the union is a
**disjunction**. An outgoing witness carries an endpoint in B and a
choice of E or F for its arrow. Moving that choice outside the witness
keeps the endpoint and its membership proof intact
(`RelationUnion.outgoing` and `RelationUnion.combineOut`). Reversing
both relations gives the same two implications for the incoming bit
(`RelationUnion.incoming` and `RelationUnion.combineIn`). The choices
are independent, even when an arrow belongs to both relations.

When can we always attribute 11 at x to a single input? Exactly when
**every mixed pair** there can be replaced by a pair in E or a pair
in F, still at x with endpoints in B. The replacements may use different
neighbours. This suffices because pairs drawn from one relation already
give the required answer (`MiddleOrigin.sufficient`). It is necessary
because any mixed pair, in either order, supplies 11 in the union
(`MiddleOrigin.necessary`). For example, if E is included in F, both
arrows can always be taken in F. No decision procedure is assumed.

The [finite check](../../tests/test_theorem_relation_union.py) compares
endpoint sets for all ordered pairs of the 16 relations on two points,
all four boundaries and both queries, then checks the split chain on
three points. Sets forget which input supplied a shared arrow. Neither
calculation closes the arrows under inference. In the product comparison
that follows, each arrow needs evidence in **both** coordinates. The
remaining question is whether their endpoints can be admitted together.

## A converse for either bit

Fix types X and Y in Agda's `Set` and a predicate D on X × Y.
Write L(u) for a witness v with D(u,v), and R(v) for a witness u with
D(u,v). In [Fourfold.Boundary](../../agda/Fourfold.agda), the following
three conditions imply one another.

* `Rectangle` lets us construct D(u,v) from L(u) and R(v) for every u,v.
* `RebuildOut` says that if x points into L and y points into R, then
  (x,y) points into D. This must hold for **all** binary relations E on X
  and F on Y and all x,y.
* `RebuildIn` says that if x receives an arrow from L and y receives one
  from R, then (x,y) receives one from D, with the same quantifiers.

The product relates two pairs exactly when both coordinate arrows hold.
The coordinate projections preserve arrows. For any D, `projectOut` and
`projectIn` use the same boundary pair to supply both projection witnesses.
In reverse, `rebuildOut` and `rebuildIn` use `Rectangle` to admit the pair
selected by the two arrows, even if the original partners differ.

For `outForcesRectangle` and `inForcesRectangle`, choose equality for both
relations. Given L(u) and R(v), the two loops supply the factor witnesses.
The only possible joint endpoint is (u,v), so reconstruction gives D(u,v).
This concerns existence. It imposes no uniqueness on proofs or maps.
For a **fixed** pair of relations the converse can fail. With no arrows,
both reconstruction implications hold vacuously even on a diagonal.

## One edge tests both directions

Use one vertex sort, one immediate binary arrow, no names and two copies
of the chain a → b → c. Take D to be the three diagonal pairs. Both
projections are full. In the nine-vertex product consider the edge
(a,b) → (b,c).

| Query | Separate witnesses | Only possible joint witness | In D? |
| --- | --- | --- | --- |
| Outgoing at (a,b) | b and c | (b,c) | No |
| Incoming at (b,c) | a and b | (a,b) | No |

In `Diagonal`, `separateOut` and `separateIn` give the witnesses.
`noOut` and `noIn` eliminate any proposed joint witness into the empty
type. These are constructive impossibility proofs. No signed dialogue
denial or historical grant is involved.

## Which factor lacks an outgoing witness?

At (a,b) the diagonal excludes (b,c) even though both arrows exist.
Now suppose each reader admits only b as an endpoint. The joint test
still fails, but now we can locate the failure in one factor.
The first arrow reaches b,
whereas the second reaches c. On the rectangle {b} × {b}, any second
witness could be paired with the first, contradicting joint absence.
This is the right-hand alternative in `ProductEmpty.chainExample`.

The [fork drawn from 381](../patterns/README.md#from-a-clause-to-an-arrow)
shows how a passage can supply the decisive witness. With the Spirit
admitted on the left, the arrow from the Father to the Spirit settles
the left test at the Father. If a rectangular comparison there rules
out a joint arrow, the other factor must lack an arrow into its chosen
boundary. Reading “from the Father” as exclusive would add a restriction
on other sources. The inference uses only the positive arrow, so it
leaves that dispute open in the selected fragment.

For arbitrary relations E and F and boundaries B and C, write P and Q
for the respective outgoing witness types at x and y, and J for the
joint type at (x,y) on B × C. The [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
already gives the maps in both directions between J and P × Q.
Composing a refutation with those maps gives

$$
\neg J \quad\Longleftrightarrow\quad \neg(P \land Q).
$$

In [Fourfold.agda](../../agda/Fourfold.agda), `ProductEmpty.excludePair`
uses pairing and `ProductEmpty.excludeJoint` uses projection.
Either individual absence refutes a pair. Going back from a refuted
pair to **a choice** of which factor fails takes more information.
If we can decide P at this point, a negative answer settles the left
side and a witness settles the right by the argument above
(`ProductEmpty.decideLeft`). Even a decision about the absence of P
suffices. Given ¬¬P, any Q would refute P and so lead to contradiction
(`ProductEmpty.split`). Neither argument needs a search of the second
graph. If both factors fail, the choice need not be unique.

### How much would a uniform choice assume?

For all such rectangles and relations in Agda’s `Set`, the rule
¬J → (¬P ∨ ¬Q) is equivalent to **weak excluded middle**, the principle
that for every A we have ¬A ∨ ¬¬A. Applying the principle to P gives
the local decision just used (`ProductEmpty.sufficient`). For the converse,
each graph needs only one vertex with a loop. Membership of the sole
vertex requires A on the left and ¬A on the right. A joint witness
would supply both, so the uniform rule must return a refutation of A
or a refutation of ¬A (`ProductEmpty.necessary`). Finite carriers alone
therefore leave the same logical question about boundary membership.

The [independent check](../../tests/test_theorem_product_empty.py)
illustrates the distinction with a Kripke model. From an initial stage
there are two incompatible terminal extensions. A holds only in the
first, so ¬A holds only in the second. Negation at a stage excludes
evidence there and at every extension. Thus the initial stage already
rules out a joint witness, yet neither individual absence holds there.
This example concerns the growth of information about membership.
It supplies no signed denial in the dialogue calculus.

The diagonal exposed a different difficulty. Even complete decisions
about both projections cannot put a missing pair back in the boundary.
Whether that omission ever matters depends on the arrows.

## A missing pair that the chain cannot detect

Keep the same arrows and take all nine pairs except (a,c). In
`WithoutAC`, every u has partner b and every v has partner b. In
particular (a,b) and (b,c) witness L(a) and R(c). Joining those
projections would give the excluded (a,c), so `notRectangle` rules
out `Rectangle`.

Yet (a,c) is isolated. No chain arrow ends at a, so the first coordinate
of a product target rules out (a,c). No chain arrow starts at c, so the
second coordinate of a product source rules it out too. Thus `chainOut`
and `chainIn` can pair the supplied arrows directly at every query.
The very edge (a,b) → (b,c) that failed the diagonal tests now supplies
`exampleOut` at (a,b) and `exampleIn` at (b,c).

Across all nine queries the outgoing bit holds exactly on {a,b} × {a,b}
and the incoming bit on {b,c} × {b,c}. Both agree with the projected
tests everywhere. Switching to equality arrows puts a loop at (a,c)
and makes both reconstructions fail there. This is why the converse
quantifies over relations even when the fixed chain has real witnesses.

Run from the repository root.

```sh
python3.12 -B -m unittest tests.test_law_fourfold tests.test_theorem_boundary_growth tests.test_theorem_transpose tests.test_theorem_product_empty tests.test_theorem_relation_union
(cd agda && agda --no-libraries All.agda)
```

The [finite test](../../tests/test_law_fourfold.py) checks both directions
at all nine points. For equality arrows it tries all 512 boundaries and
expects precisely the missing pairs in L × R to obstruct reconstruction.
For chain arrows it checks all rectangles, the diagonal and the boundary
missing only (a,c). Python uses membership in
finite sets for inhabitation and [product](../../casaubon/explore.py) for
paired edges. Agda checks the proof independently. The correspondence
between these representations remains informal.

## When is a change of names harmless?

Does B merely rename A’s “one will”? Both speakers deliberately share
the same initial document, with no local claims or readings. In the
[original exchange](../../sources/07-wills/dialogue.txt), dropping the
other questions leaves this replay.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

Both runs give AMBIGUOUS, OPPOSED, OPEN and SUPPORTED. The first response
precedes a typed question. In the [local mapping](../../sources/07-wills/case.json),
681, *Exposition*, natural volitions and action, grants two natural wills.
The same-axis exclusion rule derives a denial of one natural will.
Neither sign of the personal count follows in that fragment. B alone adds
2014, Cairo §8, p. 5, which grants one personal will directly. The
[source notes](../../sources/07-wills/README.md) link both documents.
Reading unity of subject as sufficient for one personal will would already
settle B’s question under 681. That reading adds an inference absent here.

### What has to move with a term?

[KnowledgeOrder.transport](../../agda/KnowledgeOrder.agda) lifts a proof
along grant inclusion with its conclusion fixed. The exchange argument
in [Conversation](../../agda/Conversation.agda) uses two such lifts for
the two directions of evidence. Neither changes the question or the rule
table. [SignSymmetry](../../agda/SignSymmetry.agda) extends that argument
to two ground presentations with common sorts, predicates and finite lists
of argument sorts. Each presentation supplies its own terms per sort,
signed grants and rules with finite ordered premise lists.

A `Map` sends each term to a term of the same sort, keeping predicates
and signs fixed. Every grant must have a translated grant and every rule
a translated rule with all premises and the head mapped together.
`transport` rebuilds finite proof trees recursively. A return map satisfying
the same requirements and undoing the first map on source terms gives
`reflect` at every translated question. Induction over the arguments
restores the original literal. This one inverse law suffices there.
An `Iso` requires both laws, so either presentation can be the source.
The laws concern terms and impose no equality on proof witnesses.

For a question of either sign, the same maps work on its opposite.
`preserveStatus` sends derivations forward and precomposes impossibility
proofs with reflection. `reflectStatus` reverses the roles. Thus supported,
opposed, unsettled (OPEN) and both each travel both ways. A denial is a
derivation in its own right. Ruling out a derivation requires a function
to the empty type. These implications require no decision procedure.
`agrees` checks the four evidence clauses against
[Councils.Status](../../agda/Councils.agda). The generic proof does not
identify every generated constructor with a rule in this presentation.

### What if the two axes become one?

The hypothetical `Counts` example keeps just two grants, two natural
wills and one personal will, and one rule deriving denial of one natural
will from two. In `exchange` the axis names trade places throughout,
including in the rule. Numbers stay fixed. The translated question about
one remains opposed. Moving only the grants would leave that question open.

Mapping both axes to natural instead makes the two distinct questions
about one coincide (`coalesce`). At the image, the second grant supplies
the affirmation and the rule supplies the denial (`merged`). Pulling the
affirmation back to the original natural count is impossible
(`failsReflection`). This is a failure of a general guarantee for arbitrary
maps. It leaves the historical readings fixed. The actual dialogue changes
which formula a speaker asks about within a fixed vocabulary.

The [offline check](../../tests/test_foundations_rename.py) compares the
swap on every subset of eight signed grants (two axes, two numbers and
two signs), asking all eight questions each time. One rule application
suffices because the only head is negative and the premise positive.
This trial neither changes the registry nor checks the whole interpreter.

```sh
python3.12 -B -m unittest tests.test_foundations_rename
(cd agda && agda --no-libraries --safe --without-K All.agda)
```
