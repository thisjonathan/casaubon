# When do two boundary witnesses combine?

The [Spirit clause of the creed attributed to 381](../../sources/catalog.json#L79-L94)
names the Father and the Son together in worship. When it speaks of
the Spirit’s procession, it names the Father. Does the omission of the
Son here count against procession from the Son?

On the reading adopted in the local catalog, “from the Father”
identifies a source without settling whether the Father is the
sole source. Suppose a second reader takes the phrase to mean
“from the Father alone”. Neither reader can establish from these
words that the Spirit proceeds from the Son. Only the second
has grounds to deny it.

Casaubon asks separately whether a claim follows and whether its
denial follows. With the selected clauses and rules, procession
from the Son is **OPEN** on the first reading because neither
follows. Adding the premise that the Father is the sole source
makes the claim **OPPOSED** because now the denial alone follows.
Procession from the Father is **SUPPORTED** on either reading
because only the affirmation follows.

Why would we need a fourth verdict? We have yet to ask what happens
when we have grounds both for and against the same claim.

Constantinople III counts two natural wills, one faculty for each
of Christ’s two natures. The Cairo agreement also counts two natural
wills and speaks of one personal will, the will of the acting
subject. On the natural count the two accounts agree.

Suppose an editor files both numbers under a single heading, the
number of natural wills. The entry for one now affirms what the
entry for two rules out, since different exact counts of the same
thing are incompatible. The verdict **BOTH** records a conflict
that arose when the editor counted unlike things together.

What distinctions can we afford to lose when we compare two accounts?
We first draw the relations of origin in the creed to see how a
drawing can preserve who receives from whom and lose a denial.
We then ask when a role we find by pooling arrows belongs to either
account on its own, and when witnesses from separate drawings can
combine in their product. Finally, we return to the wills to see
what a change of names must preserve to leave all four verdicts intact.

## Which way does the arrow run?

The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
puts the recipient first in `proceeds(spirit,father)` and
`begotten(word,father)`, where `word` names the Son.
To compare procession with the Son’s generation, we draw one
kind of arrow for both, **from** the Father to each recipient.
The resulting [fork](../patterns/README.md#from-a-clause-to-an-arrow)
looks the same on the exclusive reading. The added premise gives us
a denial, and we draw arrows only for affirmations. The missing
arrow from the Son to the Spirit cannot tell us whether the answer
was OPEN or OPPOSED.

What can the fork tell us about the Son? In the
[fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
we ask whether a point sends an arrow to a neighbour and whether
it receives one from a neighbour. The **boundary** specifies which
neighbours count as witnesses. The point under study may lie outside it.
We record the answers as two digits, or bits, **outgoing, incoming**
in that order.

With everyone admitted, the Son scores 01. The arrow from the Father
supplies the 1. To justify the 0 we can examine both arrows in the
fork. Each starts at the Father, so neither can start at the Son.
We have ruled out an outgoing witness in the drawing even on the
reading that leaves procession from the Son open.

Like the Son, the Spirit only receives (01), while the Father
only produces (10). A middle would do both (11) without any
conflict between affirmation and denial. The two bits here
record directions of arrows. With nobody admitted, every point
scores 00.

In general a 1 requires an arrow and evidence that its far endpoint
counts. A 0 requires a way to derive a contradiction from any proposed
witness (a function to the empty type). An unsuccessful search alone
would leave that obligation unmet. We cannot assume arbitrary tests
are decidable.

If we drew the arrows in argument order and still called the tail
the producer, the Father would become a recipient at the full
boundary. To read the arrow as “receives from” we must exchange
the tests too. Neither convention changes the passage or the
premises we take from it, which we call its grants.

In [Fourfold](../../agda/Fourfold.agda), E specifies the arrows
on a type X in Agda’s `Set`, and B specifies the boundary. Suppose
we have justified both bits at a point x. When we reverse E and
keep x and B fixed, any neighbour that x reached now points to x,
with the same evidence. Since the change works both ways, a proof
excluding a witness travels with its test too.

Thus `Transpose.swap` exchanges 10 and 01. If the ordered bits stay
the same, they must agree. Otherwise the witness for the 1 would
contradict the proof of absence for the 0 after reversal
(`Transpose.fixed`). Only 11 and 00 stay fixed, though the unordered
pair always survives. For example, the
[four-vertex core](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
has two producers and two recipients. Reversal exchanges their
roles and still leaves it without a middle.

Even an asymmetric relation gives 00 everywhere at the empty
boundary. For the two witness types to imply each other at **all**
boundaries and points, the relation must be symmetric. Conversely,
if every arrow has a reverse, either witness supplies the other.

In `Transpose.sufficient` the reverse arrow keeps the same neighbour,
already in the boundary. For `Transpose.necessary`, an arrow x → y
gives outgoing evidence at x for the singleton {y}. Any incoming
witness must then start at y, so it supplies y → x. The argument
works without deciding either bit and requires no equality between proofs.

When we compare two drawings, we need to know whether both use the
same convention. In their **product** the points are pairs, with an
arrow between them exactly when both coordinates have one. With just
a → b and boundary {b}, a has profile 10 (`Transpose.asymmetric`).
Pairing this example with itself gives 10 at (a,a) for {(b,b)} in
`Transpose.square`. Reversing both copies gives 01. If we reverse
only the first, the first copy lacks an outgoing arrow at a and the
second lacks an incoming one. The product gives 00 in `Transpose.oneFactor`.

Reversing both drawings keeps the same pair of neighbours as witness,
even on a diagonal boundary, where only matching pairs count
(`Transpose.productSwap`). If we start with separate witnesses, we
also need to know that the boundary admits them together. In `Bits`
the boundary is a rectangle B × C, so any allowed first endpoint can
accompany any allowed second. After reversal the outgoing bit is the
conjunction of the old incoming bits (both must be 1), and the incoming
bit is the conjunction of the old outgoing bits.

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
a and c need to count. Could another point serve as a middle
when we admit only b? In [Fourfold.agda](../../agda/Fourfold.agda),
`ChainGrowth.noSmallMiddle` excludes a middle **anywhere** in the
chain. No arrow ends at a or starts at c, and b has neither witness
at {b}. Enlarging {b} to the full boundary gives b both witnesses
(`ChainGrowth.fullMiddle`), so absence need not persist as the
boundary grows (`ChainGrowth.notStable`).

What does persist when we enlarge the boundary? On any type X
in `Set` we keep the binary relation E and the query x fixed.
An inclusion B ⊆ C supplies a function from B(u) to C(u) at every u.
`BoundaryGrowth.incoming` carries a witness u → x across that inclusion.
`BoundaryGrowth.outgoing` does the same for x → v. Each keeps the endpoint
and arrow and applies the function only to the membership proof. A
middle therefore persists as the boundary grows. Conversely, if we
can rule out a middle at C, we can rule one out at B by carrying
any proposed witnesses up to C.

**When does absence persist upwards?** For a given B, every C containing B
lacks a middle at x exactly when no two-step walk u → x → v exists in E.
`BoundaryGrowth.stable` forgets the boundary memberships and applies the
obstruction to the two arrows. Conversely, `BoundaryGrowth.forcesNoWalk`
tests the full boundary, which contains B and admits both endpoints of
any proposed walk. The endpoints may coincide. No finiteness or decision
procedure is required. Absence here means a function to the empty type.

For the [named four-vertex example](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold),
`noMiddle` excludes the walk itself, so no boundary can supply
the missing role. Enlarging **E** can change that premise.

To isolate the effect of adding an arrow, we return to the three
vertices of the chain and admit all three. With just a → b,
`ChainGrowth.noSingleMiddle` rules out a middle. The map `addStep`
embeds this relation in the chain on the same vertices. Adding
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

We can trace the Son’s two roles by keeping just the arrows in
question. With a → b from the creed in E and the proposed addition
b → c in F, the Son receives in E (01) and produces in F (10) at
the full boundary. Neither relation has a middle anywhere
(`SplitChain.neither`). Their union gives the Son both roles (11),
witnessed by c and a (`SplitChain.pooled`).

For any two immediate relations E and F on the same type X in `Set`,
we keep the boundary B and the point x fixed. Each bit of the union
is a **disjunction**. An outgoing witness in the union gives us an
endpoint in B and a choice of E or F for the arrow. We can therefore
supply a witness in E or one in F. Conversely, either witness gives
us one in the union, with the same endpoint and membership proof
(`RelationUnion.outgoing` and `RelationUnion.combineOut`). Reversing
both relations gives the same two implications for the incoming bit
(`RelationUnion.incoming` and `RelationUnion.combineIn`). The choices
are independent, even when an arrow belongs to both relations.

When can we always attribute 11 at x in the union to a single input?
The difficulty arises when one relation supplies the incoming arrow
and the other supplies the outgoing arrow. We must be able to replace
**every mixed pair** by a pair in E or a pair in F, still at x with
endpoints in B. The replacements may use different neighbours.

This condition suffices because pairs drawn from one relation already
give the required answer (`MiddleOrigin.sufficient`). It is necessary
because any mixed pair, in either order, supplies 11 in the union.
If we can always attribute that role to one input, that input gives
us the replacement pair (`MiddleOrigin.necessary`). For example, if
E is included in F, both arrows can always be taken in F. No decision
procedure is assumed.

The [finite check](../../tests/test_theorem_relation_union.py) compares
endpoint sets for all ordered pairs of the 16 relations on two points,
all four boundaries, and both queries, then checks the split chain on
three points. Sets forget which input supplied a shared arrow. Neither
calculation closes the arrows under inference.

## A converse for either bit

In a union either drawing can supply an arrow. In a product we
need an arrow in **both** coordinates, and the boundary must admit
the two neighbours together. A rectangle lets us combine separate
witnesses in either direction. If we can always combine them in
just one direction, must the boundary be rectangular?

For types X and Y in Agda’s `Set`, a predicate D on X × Y specifies
which pairs the boundary admits. Its two projections record which
points have partners. Evidence for L(u) consists of a partner v
with D(u,v), and evidence for R(v) consists of a partner u with
D(u,v). In [Fourfold.Boundary](../../agda/Fourfold.agda), the following
three conditions imply one another.

* `Rectangle` lets us construct D(u,v) from L(u) and R(v) for every u,v.
* `RebuildOut` says that if x points into L and y points into R, then
  (x,y) points into D. This must hold for **all** binary relations E on X
  and F on Y and all x,y.
* `RebuildIn` says that if x receives an arrow from L and y receives one
  from R, then (x,y) receives one from D, with the same quantifiers.

For any D, `projectOut` and `projectIn` take a joint witness apart.
Each coordinate supplies an arrow, and the other coordinate supplies
the partner needed for membership in the projection. Going back,
the two endpoints may have entered the boundary with different
partners. `Rectangle` lets `rebuildOut` and `rebuildIn` pair them
with each other.

Why must the boundary admit every such pair? Since reconstruction
must work for all relations, we can choose equality for both.
Each point then has only a loop to itself. Given L(u) and R(v),
these loops supply the separate witnesses at u and v. The only
possible joint endpoint is (u,v), so either reconstruction gives
D(u,v) (`outForcesRectangle` and `inForcesRectangle`). This proves
existence without requiring uniqueness of proofs or maps.

For a **fixed** pair of relations the tests may never call for a
missing pair. If neither relation has any arrows, for instance,
there is nothing to reconstruct, even on a diagonal.

## One edge tests both directions

Which pairs does the chain actually require? We compare two copies
of a → b → c. The signature has one vertex sort, one immediate
binary arrow relation, and no names. Of the nine pairs, the diagonal
boundary D admits only (a,a), (b,b), and (c,c). Each projection still
contains all three vertices. We can see what the projections lose
by asking about the edge (a,b) → (b,c) first at its tail and then
at its head.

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

On the diagonal both factors supplied outgoing witnesses at (a,b),
yet the boundary excluded their pair. What could we infer from
the failure of the joint test on a rectangle?

Suppose each reader admits only b. At (a,b) the first arrow reaches
b, whereas the second reaches c. Again the joint test fails. This
time the rectangle {b} × {b} would admit any combination of separate
witnesses. Since we have the first, we can rule out the second
(`ProductEmpty.chainExample`, the right-hand alternative).

The [fork drawn from 381](../patterns/README.md#from-a-clause-to-an-arrow)
shows how a passage can supply the decisive witness. On either reading
of “from the Father”, the Father points to the Spirit. If the left
boundary admits the Spirit, we have an outgoing witness at the Father.
If we can rule out a joint arrow from the Father and a point y
into the rectangle, we can rule out an arrow from y into the right
boundary. It would combine with the one we have from the creed.

For arbitrary relations E and F and boundaries B and C, we write P
and Q for the respective outgoing witness types at x and y, and J
for the joint type at (x,y) on B × C. The [fourfold comparison](../patterns/README.md#does-the-fourth-witness-yield-a-fourfold)
gives us pairing and projection, maps in both directions between J
and P × Q. We write ¬ for refutation. Pairing lets a refutation of J
rule out a pair of witnesses, and projection gives the converse.

$$
\neg J \quad\Longleftrightarrow\quad \neg(P \land Q).
$$

In [Fourfold.agda](../../agda/Fourfold.agda), `ProductEmpty.excludePair`
uses pairing and `ProductEmpty.excludeJoint` uses projection.
Either individual absence refutes a pair. Naming **which** factor
fails takes more information.

Suppose we have ¬J and can decide P at this point. A refutation
of P settles the left side. A witness for P rules out Q, since
any witness for Q would complete the pair (`ProductEmpty.decideLeft`).
Even a decision about the absence of P suffices. If we have ¬¬P,
any Q would give us ¬P by the same exclusion of a pair, contradicting
¬¬P (`ProductEmpty.split`). Neither argument needs a search of the
second graph. If both factors fail, the choice need not be unique.

### How much would a uniform choice assume?

Could we always name a side that fails when we have ruled out a joint
witness? For all such rectangles and relations in Agda’s `Set`, the
rule ¬J → (¬P ∨ ¬Q) is equivalent to **weak excluded middle**. This
principle says that for every A we can either rule out A or rule out
its absence (¬A ∨ ¬¬A). Applying it to P gives the local decision
just used (`ProductEmpty.sufficient`).

For the converse, each graph needs only one vertex with a loop.
Membership of the sole vertex requires A on the left and ¬A on
the right. A joint witness would supply both, so we can rule it
out. Since the loops supply both arrows, a refutation on either
side rules out the corresponding membership. The uniform rule
thus gives us ¬A or ¬¬A (`ProductEmpty.necessary`). Finite carriers
alone leave the same logical question about boundary membership.

The [independent check](../../tests/test_theorem_product_empty.py)
illustrates the distinction with a Kripke model. From an initial stage
there are two incompatible terminal extensions. Negation at a stage
excludes evidence there and at every extension. Since A holds only
in the first extension, ¬A holds only in the second. The initial
stage already rules out a joint witness, yet neither individual
absence holds there. This example concerns the growth of information
about membership. It supplies no signed denial in the dialogue calculus.

## A missing pair that the chain cannot detect

On the diagonal both projections contained every vertex, yet
the boundary excluded the only pair reachable from (a,b).
Would the chain detect every omission from a rectangle?

This time we admit all nine pairs except (a,c).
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

The [finite test](../../tests/test_law_fourfold.py) checks both directions
at all nine points. For equality arrows it tries all 512 boundaries and
expects precisely the missing pairs in L × R to obstruct reconstruction.
For chain arrows it checks all rectangles, the diagonal, and the boundary
missing only (a,c). Python uses membership in finite sets for inhabitation
and [product](../../casaubon/explore.py) for paired edges. Agda checks
the proof independently. The correspondence between these representations
remains informal.

To repeat the finite checks on the drawings and check the Agda proofs,
run these commands from the repository root.

```sh
python3.12 -B -m unittest tests.test_law_fourfold tests.test_theorem_boundary_growth tests.test_theorem_transpose tests.test_theorem_product_empty tests.test_theorem_relation_union
(cd agda && agda --no-libraries All.agda)
```

## When is a change of names harmless?

In the [dialogue on Christ’s will](../../sources/07-wills/dialogue.txt),
A counts natural faculties and B counts personal wills. When both
ask about “one will”, does B merely rename what A counts?

We can compare their answers while both have only the clauses of
Constantinople III (681), then see what changes when B alone adds
the Cairo agreement (2014). This shortened exchange omits the other
questions and starts, like the original, without grants or readings.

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

In both runs A’s first question is **AMBIGUOUS**. Before Casaubon
can give any of the four verdicts, A must specify what to count.
A chooses natural faculties. In the [mapping for 681](../../sources/07-wills/case.json),
the *Exposition* on natural volitions and action supplies two natural
wills, excluding one (**OPPOSED**).

B changes the axis of the count to *personal* wills. To repeat A’s
argument on that axis, B would need a count of two or three personal
wills. The mapping supplies neither. Does it give B grounds to
affirm one personal will? The passage following the five synods
does give us one acting subject. But the rules contain no inference
from unity of subject to one personal will. With the council alone,
B’s question is **OPEN**.

For this turn in the original exchange, `answer-66` in `Sessions.agda`
rules out every derivation of one personal will and, separately,
every derivation of its denial. If the first proof of impossibility
already counted as a denial, B would have A’s verdict. Agda checks
both proofs against the grants and rules in the generated context.
Whether the council’s words warrant those grants remains a question
for the reader.

What changes when B adds Cairo? The mapping of §8, p. 5, grants one
personal will (**SUPPORTED**) alongside two natural wills. For both documents
we consulted only the
[local summaries of the council and Cairo](../../sources/07-wills/README.md)
and mappings.

A’s denial and B’s affirmation can stand together because they answer
different questions. Even before B added Cairo, a mere change of
names would have let B repeat A’s argument for the denial.

### What has to move with a term?

[KnowledgeOrder.transport](../../agda/KnowledgeOrder.agda) preserves a
proof whenever we retain its grants. For instance, exchanging the
order of two grants leaves both available. The
[exchange argument in Conversation](../../agda/Conversation.agda)
uses this result in both directions, keeping the question and rules fixed.

To follow a change of name through A’s question and the proof of
its denial, [SignSymmetry](../../agda/SignSymmetry.agda) compares
two presentations of the grants and rules. They share sorts (kinds
of terms), predicates, and a finite ordered list of argument sorts
for each predicate. Each supplies its own terms of each sort, signed
grants, and ground rules with finite ordered lists of premises.

A `Map` replaces terms within their sorts, keeping predicates and signs
fixed. Every translated grant must be available, and each rule must
travel with all its premises and its conclusion. Thus `transport` can
rebuild a finite proof from its leaves up, translating the grants and
then each inference that uses them.

Carrying A’s denial forward still leaves room for a new affirmation
that would make the verdict BOTH. To exclude it, suppose a return
map meets the same requirements and undoes the first map on source
terms. Since the round trip restores each term, induction
on the list of arguments shows that it restores the original signed
question. Thus `reflect` brings any proof of the translated question
back to the source. This one inverse law suffices for questions we
translate from the source. An `Iso` requires both laws so either
presentation can serve as source, without requiring equality of proof
witnesses.

For either sign, `preserveStatus` carries a derivation forward.
Where the source rules out a derivation, it brings any proposed
proof back by reflection and applies the source refutation, a
function to the empty type. `reflectStatus` reverses the roles.
All four verdicts therefore travel both ways for the corresponding
questions without a decision procedure.

How does this general argument apply to the verdicts in the dialogue?
The proof `agrees` checks the clauses for supported, opposed,
unsettled (OPEN), and both against [Councils.Status](../../agda/Councils.agda).
The generic proof does not match every generated constructor to a
rule in this presentation.

### What if the two axes become one?

We can see why the return map matters by comparing two ways of
renaming the axes. The hypothetical `Counts` example retains two
natural wills and one personal will as grants. Its sole rule derives
the denial of one natural will from two.

In `exchange` the axis names trade places throughout, while the
numbers stay fixed. Now the first grant gives two personal wills
and the translated rule excludes one. A’s question has become a
question about one personal will, yet the verdict remains OPPOSED.
Swapping the names throughout a second time restores the original
argument. Swapping the grants alone would leave the question about
one personal will OPEN because the rule would still concern natural
wills.

If we instead file both counts under natural, the two questions
about one coincide (`coalesce`). The second grant now affirms one
natural will and the rule denies it, giving BOTH (`merged`). We
cannot carry that affirmation back to the original natural count
(`failsReflection`), so an arbitrary map need not preserve a verdict.

The conflict belongs to the merger. In the dialogue B changes the
question within a fixed vocabulary, and Cairo preserves the distinction
that the merger erased.

The [offline check](../../tests/test_foundations_rename.py) compares
verdicts before and after the swap on every subset of eight signed
grants (two axes, two numbers, and two signs), asking all eight
questions each time. One rule application suffices because the only
conclusion is negative and the premise positive. This trial neither
changes the registry nor checks the whole interpreter.

To repeat the comparison and check the proofs with Agda’s safety
options, run these commands from the repository root.

```sh
python3.12 -B -m unittest tests.test_foundations_rename
(cd agda && agda --no-libraries --safe --without-K All.agda)
```
