# When do two boundary witnesses combine?

The [Spirit clause of the creed attributed to 381](../../sources/catalog.json#L79-L94)
names the Father and the Son together in worship. When it speaks of
the Spirit’s procession, it names the Father. Does the omission of the
Son here count against procession from the Son?

On the reading adopted in the local catalog, “from the Father”
identifies a source without settling whether the Father is the
sole source. A reader who takes the phrase to mean “from the Father alone”
has grounds to deny procession from the Son.
Simply recording that neither reader can establish procession from
the Son would hide the very point on which they differ.

Casaubon asks separately whether the claim follows and whether its
denial follows. With the selected clauses and rules, procession from
the Son is **OPEN** because neither follows. Adding the premise that
the Father is the sole source makes it **OPPOSED** because we can
now derive the denial. Procession from the Father is **SUPPORTED**
on either reading because the affirmation alone follows.

Even when we have grounds for an affirmation, we still need to ask
about its denial. Constantinople III counts two natural wills, the
faculties of Christ’s two natures. The Cairo agreement also counts
two natural wills and speaks of one personal will, the will of the
acting subject. Suppose an editor files both numbers under a single
heading, the number of natural wills. The entry for one now affirms
what the entry for two rules out, since different exact counts of
the same thing are incompatible. The verdict **BOTH** lets us trace
the conflict to the editor’s decision to count unlike things together.

What distinctions can we afford to lose when we compare two accounts?
We begin by drawing the relations of origin in the creed. The drawing
preserves enough to tell us who receives from whom, even when it
loses a denial. We then ask when evidence for a role in each of two
drawings suffices to establish that role in their product. Finally,
we return to the wills to see what a change of names must preserve
if it is to leave all four verdicts intact.

## Which way does the arrow run?

The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
puts the recipient first in `proceeds(spirit,father)` and
`begotten(word,father)`, where `word` names the Son.
To compare procession with the Son’s generation,
the [fork](../patterns/README.md#from-a-clause-to-an-arrow) draws one
kind of arrow for both, **from** the Father to each recipient.
We get exactly the same fork on the exclusive reading. The added
premise gives us a denial, and we draw arrows only for affirmations.
The missing arrow from the Son to the Spirit therefore cannot tell
us whether the answer was OPEN or OPPOSED.

In the [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
we ask whether a point sends an arrow to a neighbour and whether
it receives one from a neighbour. The **boundary** specifies which
neighbours count as witnesses. The point under study may lie outside it.
With everyone admitted, the Father only produces (10), while the Son
and the Spirit only receive (01). A middle would do both (11).
With nobody admitted, every point scores 00.

The two digits, or bits, record **outgoing, incoming** in that order.
At the full boundary the Father supplies the 1 in the Son’s 01. To justify
the 0 we can examine both arrows in the fork. Each starts at the Father,
so neither can start at the Son. This argument rules out an outgoing
witness in the drawing even on the reading that leaves procession
from the Son open.

In general a 1 requires an arrow and evidence that its far endpoint
counts. A 0 requires a way to derive a contradiction from any proposed
witness (a function to the empty type). An unsuccessful search alone
would leave that obligation unmet. We cannot assume arbitrary tests
are decidable.

Drawing the arrows in argument order while still calling the tail the
producer would turn the Father into a recipient at the full boundary.
To read the arrow as “receives from” we must exchange the tests too.
Neither convention changes the passage or its grants.

For any type X in Agda’s `Set`, let E specify the arrows and B the
boundary. Suppose we have justified both bits at a point x. When we
reverse E and keep x and B fixed, the neighbour that x reached now
points to x, with the same evidence. Since the
change works both ways, a proof excluding a witness travels with
its test too. In [Fourfold](../../agda/Fourfold.agda), `Transpose.swap`
exchanges 10 and 01. If the ordered bits stay the same, they must
agree. Otherwise the witness for the 1 would contradict the proof
of absence for the 0 after reversal (`Transpose.fixed`). Thus only
11 and 00 stay fixed, though the unordered pair always survives.
Reversal exchanges producers and recipients in the
[four-vertex core](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
and still leaves it without a middle.

Even an asymmetric relation gives 00 everywhere at the empty boundary.
Across **all** boundaries and points,
the two witness types imply each other exactly when every arrow has a
reverse. In `Transpose.sufficient` the reverse arrow keeps the same
endpoint. For `Transpose.necessary`, an arrow x → y gives outgoing
evidence at x for the singleton {y}. Any incoming witness must then
start at y. This stronger test works without deciding either bit and
requires no equality between proofs.

To compare two drawings, form their **product**. Its points are pairs,
with an arrow between them exactly when both coordinates have one.
With just a → b and boundary {b}, a has profile 10
(`Transpose.asymmetric`). Pairing this example with itself gives 10
at (a,a) for {(b,b)} in `Transpose.square`. Reversing both copies
gives 01. Reverse only the first and the copies no longer agree on
either direction, giving 00 in `Transpose.oneFactor`.

Full reversal keeps the joint endpoint even on a diagonal boundary,
where only matching pairs count (`Transpose.productSwap`). To build
that endpoint from separate witnesses, `Bits` uses a rectangle B × C,
where any allowed first endpoint can accompany any allowed second.
After reversal the outgoing bit is the conjunction of the old incoming
bits (both must be 1), and similarly for the incoming bit using the
old outgoing bits.

The [finite check](../../tests/test_theorem_transpose.py) tests all 16
relations on two vertices, including loops, against all four boundaries
at both points. The product counterexample uses only the two endpoints
of the Agda example. Its isolated third vertex contributes no witness.

## Can a larger boundary reveal a middle?

In the hypothetical chain a → b → c, b receives from a and produces c.
How much of the chain must we admit before b counts as a middle?

| Boundary | Incoming witnesses at b | Outgoing witnesses at b |
| --- | --- | --- |
| {b} | none | none |
| {a,b} | a | none |
| {a,b,c} | a | c |
| {a,c} | a | c |

The last two rows show why we can drop b itself. Only its neighbours
a and c need to count. For {b} alone, [Fourfold.agda](../../agda/Fourfold.agda)
goes further than the table. `ChainGrowth.noSmallMiddle` excludes a
middle **anywhere** in the chain. Enlarging {b} to the full boundary
gives b both witnesses (`ChainGrowth.fullMiddle`), so absence need
not persist as the boundary grows (`ChainGrowth.notStable`).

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
These tests concern immediate arrows under the chosen interpretation.

The [independent Python check](../../tests/test_theorem_boundary_growth.py)
compares endpoint sets at all three vertices for all 27 inclusions among
the eight boundaries, separately for each relation. Each vertex can be
outside both sets, in the larger alone, or in both.

## Who supplies both arrows?

Could we cite the [Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
for both steps of a chain from the Father through the Son to the Spirit?
The mapping for `381` supplies the Son’s generation (a → b). We would
have to add the premise that the Spirit proceeds from the Son (b → c).
The [local reading of the Spirit clause](../../sources/catalog.json#L79-L94)
leaves that claim open. An exclusive reading of “from the Father” would
[give grounds to deny it](../../casaubon/corpus.py#L84-L89).

With just a → b in E and b → c in F, the Son receives in E (01) and
produces in F (10) at the full boundary. Neither relation has a middle
anywhere (`SplitChain.neither`). Their union gives the Son both roles
(11), witnessed by c and a (`SplitChain.pooled`).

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
all four boundaries, and both queries, then checks the split chain on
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

Given a joint arrow, we can read off each coordinate separately.
For any D, `projectOut` and `projectIn` use the same boundary pair
to supply both witnesses. Going back, the two endpoints may have
entered the boundary with different partners. `Rectangle` lets
`rebuildOut` and `rebuildIn` pair them with each other.

Why must the boundary admit every such pair? Choose equality for both
relations, so each point has only a loop to itself. Given L(u) and R(v),
these loops supply the separate witnesses. The only possible joint
endpoint is (u,v), so either reconstruction gives D(u,v)
(`outForcesRectangle` and `inForcesRectangle`). This proves existence
without requiring uniqueness of proofs or maps. The freedom to choose
relations matters. For a **fixed** pair with no arrows, neither test
ever asks us to reconstruct anything, even on a diagonal.

## One edge tests both directions

In two copies of the chain a → b → c, the signature has one vertex
sort, one immediate binary arrow relation, and no names. Of the nine
pairs, D admits only (a,a), (b,b), and (c,c). Each projection still
contains all three vertices. The edge (a,b) → (b,c) lets us see
what the projections lose in both directions.

| Query | Separate witnesses | Only possible joint witness | In D? |
| --- | --- | --- | --- |
| Outgoing at (a,b) | b and c | (b,c) | No |
| Incoming at (b,c) | a and b | (a,b) | No |

The chain gives each coordinate just one successor at the tail and
one predecessor at the head. In `Diagonal`, `separateOut` and `separateIn`
supply these witnesses. Since neither forced pair lies on the diagonal,
`noOut` and `noIn` rule out joint witnesses. These constructive
proofs of impossibility supply no signed denial or historical grant.

## Which factor lacks an outgoing witness?

Suppose instead that each reader admits only b. At (a,b) the first
arrow reaches b, whereas the second reaches c. Again the joint test
fails. This time the rectangle {b} × {b} would admit any combination
of separate witnesses. Since we have the first, we can rule out the
second (`ProductEmpty.chainExample`, the right-hand alternative).

The [fork drawn from 381](../patterns/README.md#from-a-clause-to-an-arrow)
shows how a passage can supply the decisive witness. With the Spirit
admitted on the left, the arrow from the Father to the Spirit settles
the left test at the Father. If a rectangular comparison there rules
out a joint arrow, the other factor must lack an arrow into its chosen
boundary. Either reading of “from the Father” supplies the arrow.

For arbitrary relations E and F and boundaries B and C, write P and Q
for the respective outgoing witness types at x and y, and J for the
joint type at (x,y) on B × C. The [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
gives us pairing and projection, maps in both directions between J
and P × Q. Write ¬ for refutation. Pairing lets a refutation of J
rule out a pair of witnesses, and projection gives the converse.

$$
\neg J \quad\Longleftrightarrow\quad \neg(P \land Q).
$$

In [Fourfold.agda](../../agda/Fourfold.agda), `ProductEmpty.excludePair`
uses pairing and `ProductEmpty.excludeJoint` uses projection.
Either individual absence refutes a pair. Naming **which** factor
fails takes more information.
If we can decide P at this point, a negative answer settles the left
side and a witness settles the right by the argument above
(`ProductEmpty.decideLeft`). Even a decision about the absence of P
suffices. Given ¬¬P, any Q would refute P and so lead to contradiction
(`ProductEmpty.split`). Neither argument needs a search of the second
graph. If both factors fail, the choice need not be unique.

### How much would a uniform choice assume?

Could we always name a side that fails? For all such rectangles and
relations in Agda’s `Set`, this rule ¬J → (¬P ∨ ¬Q) is equivalent to
**weak excluded middle**. For every A we must be able either to rule
out A or to rule out its absence (¬A ∨ ¬¬A). Applying the principle to P gives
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

On the diagonal even complete information about both projections
cannot restore a missing pair. Would every omission be detectable?

## A missing pair that the chain cannot detect

Return to the two chains and admit all nine pairs except (a,c).
In `WithoutAC`, b can partner every vertex on either side. In particular
(a,b) and (b,c) witness L(a) and R(c). A rectangle would have to
admit (a,c) too (`notRectangle` rules out `Rectangle`).

Yet (a,c) is isolated. No chain arrow ends at a or starts at c,
so (a,c) can be neither target nor source. Thus `chainOut` and
`chainIn` can pair the supplied arrows directly at every query.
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
For chain arrows it checks all rectangles, the diagonal, and the boundary
missing only (a,c). Python uses membership in
finite sets for inhabitation and [product](../../casaubon/explore.py) for
paired edges. Agda checks the proof independently. The correspondence
between these representations remains informal.

## When is a change of names harmless?

In the [dialogue on Christ’s will](../../sources/07-wills/dialogue.txt),
A and B share the clauses of Constantinople III so we can isolate
the effect of their readings of “one will”. Does B merely rename
what A counts? This shortened exchange omits the other questions
and starts, like the original, without grants or readings.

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

In both runs **AMBIGUOUS** asks A to specify what to count. A chooses
natural faculties. In the [mapping for 681](../../sources/07-wills/case.json),
the *Exposition* on natural volitions and action supplies two natural
wills, excluding one (**OPPOSED**). B changes the axis of the count
to *personal* wills. To repeat A’s argument on that axis, B would
need a count of two or three personal wills. The mapping supplies neither.

Could B argue instead from the one acting subject in the passage
following the five synods? That argument would work if unity of
subject implied one personal will. The rules contain no such
inference. With 681 alone, B’s question is **OPEN**.

For this turn in the original exchange, `answer-66` in `Sessions.agda`
rules out every derivation of one personal will and, separately,
every derivation of its denial. If the first proof of impossibility
already counted as a denial, B would have A’s verdict. Agda checks
both proofs against the grants and rules in the generated context.
Whether the council’s words warrant those grants remains a question
for the reader.

B alone adds 2014. The mapping of Cairo §8, p. 5, grants one personal
will (**SUPPORTED**) alongside two natural wills. Only the
[local summaries of the council and Cairo](../../sources/07-wills/README.md)
and mappings were consulted.

A’s denial and B’s affirmation can stand together because they answer
different questions. A mere change of names would have to preserve
A’s argument for the denial.

### What has to move with a term?

[KnowledgeOrder.transport](../../agda/KnowledgeOrder.agda) preserves a
proof whenever we retain its grants. The
[exchange argument in Conversation](../../agda/Conversation.agda)
uses this result in both directions, keeping the question and rules fixed.

[SignSymmetry](../../agda/SignSymmetry.agda) lets us rename the axis
in A’s question. The two presentations share sorts (kinds of terms),
predicates, and a finite ordered list of argument sorts for each
predicate. Each supplies its own terms of each sort, signed grants,
and ground rules with finite ordered lists of premises.

A `Map` replaces terms within their sorts, keeping predicates and signs
fixed. Every translated grant must be available, and each rule must
travel with all its premises and its conclusion. Thus `transport` can
rebuild a finite proof from its leaves up, translating the grants and
then each inference that uses them.

Carrying A’s denial forward still leaves room for a new affirmation
that would make the verdict BOTH. To exclude it, suppose a return
map meets the same requirements and undoes the first map on source
terms. By induction over the arguments, the round trip restores the
original signed question. Thus `reflect` brings any proof of the
translated question back to the source. This one inverse law suffices
here. An `Iso` requires both laws so either presentation can serve as
source, without requiring equality of proof witnesses.

For either sign, `preserveStatus` carries a derivation forward.
Where the source rules out a derivation, it brings any proposed
proof back by reflection and applies the source refutation, a
function to the empty type. `reflectStatus` reverses the roles.
All four verdicts therefore travel both ways without a decision
procedure. `agrees` checks the clauses for supported, opposed,
unsettled (OPEN), and both against [Councils.Status](../../agda/Councils.agda).
The generic proof does not match every generated constructor to a
rule in this presentation.

### What if the two axes become one?

The hypothetical `Counts` example retains two natural wills and one
personal will as grants. Its sole rule derives the denial of one
natural will from two. In `exchange` the axis names trade places
throughout, while the numbers stay fixed. Now the first grant gives
two personal wills and the translated rule excludes one. A’s question
has become a question about one personal will, yet the verdict remains
OPPOSED. Swapping the grants alone would leave it OPEN because the
rule would still concern natural wills.

If we instead file both counts under natural, the two questions about one
coincide (`coalesce`). The second grant affirms one and the rule
denies it, giving BOTH (`merged`). We cannot carry that affirmation
back to the original natural count (`failsReflection`), so arbitrary
maps offer no such guarantee. The conflict belongs to the merger.
In the dialogue B changes the question within a fixed vocabulary,
and Cairo preserves the distinction that the merger erased.

The [offline check](../../tests/test_foundations_rename.py) compares the
swap on every subset of eight signed grants (two axes, two numbers, and
two signs), asking all eight questions each time. One rule application
suffices because the only head is negative and the premise positive.
This trial neither changes the registry nor checks the whole interpreter.

```sh
python3.12 -B -m unittest tests.test_foundations_rename
(cd agda && agda --no-libraries --safe --without-K All.agda)
```
