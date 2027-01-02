# Can named endpoints reveal when two paths fall out of step?

In the creed attributed to Constantinople I, the Spirit proceeds
*ἐκ τοῦ πατρὸς*, “from the Father”. The Son appears beside the Father
in the next clause, where the question is who receives worship.

Suppose we draw a single arrow from the Father to the Spirit and
compare it with a hypothetical route through an intermediary.
An index giving only the source and the final recipient would
list the Father and the Spirit for both routes. Yet by the time
the second route reaches the intermediary, the first has already
reached the Spirit. If we want to match the routes step by step,
**what could answer to the second step?**

Here we can name the start and finish and ask whether the routes
between them take the same number of steps. What if we have to
decide which names in one account correspond to which in the
other? We will see why even trying every matching can leave a
discrepancy hidden. Sometimes we can bring it to light by naming
two starting points and asking whether they have a destination
in common.

Before we match the names, which links of origin does the creed
itself supply? The [local Greek entry](../../sources/catalog.json#L79-L94)
gives the wording and gloss for the 381 column, Spirit clause, of the
[parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
For the passage I consulted only the local record and the mapping of the
[Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18).
Under key `381` the mapping takes `proceeds(spirit,father)` directly
from this clause and `begotten(word,father)` from the Son clause,
where `word` names the Son.

Reading “from the Father alone” would add `soleorigin(spirit,father)`
and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Exclusivity remains OPEN here because the selected clauses and rules
establish neither it nor its denial.

## What an agreement preserves

The grants for generation and procession both put the recipient
first. Following
[the fourth witness](../patterns/README.md#from-a-clause-to-an-arrow),
we reverse that order to draw an arrow from source to recipient.
The Father (a) points both to the Word (b) and to the Spirit (c).
To draw this fork F (a → b, a → c) with a single kind of arrow,
we count generation and procession alike. Keeping them distinct
would prevent a match based solely on corresponding endpoints.

In the hypothetical chain C (a → b → c), b marks the intermediate
stage. By matching like letters we pair the Word with the
intermediary. We could change that match without changing a
single arrow in either account.

If we ask only whether c is reachable from a, the fork and the
chain agree. Each supplies a route of its own. Pooling the arrows
would let us switch accounts midway, taking a → b from the fork
and b → c from the chain. Can we follow the two routes together
while keeping each account to its own arrows?

In the *product* each of the fork’s three positions can be paired
with any of the chain’s three. We write the fork’s position first.
We start at (a,a). Taking the fork’s direct arrow to c while the
chain takes its first arrow to b brings us to (c,b). Why can’t
we stay at c while the chain finishes? **Each step requires an
arrow in each account.** Waiting at c would require an arrow
from c back to c. The fork has no arrow out of c at all, and
choosing its other branch would strand us just as soon at (b,b).

The Agda proofs `Reachable.independent` and `Reachable.noSynchrony`
establish [independent reachability and the impossibility of synchrony](../../agda/Comparisons.agda#L234-L243)
from (a,a) to (c,c). Ruling out such a joint walk supplies no
signed denial about procession.

The two answers depend on when we pair the positions. To test
*independent reachability*, we first record which destinations
each account can reach in one or more steps. We then form the
product of those relations. The fork’s one step and the chain’s
two steps each count as a whole journey from a to c.

To test *synchronized reachability*, we first pair immediate arrows
and then trace routes in the product. Each step contributes
exactly one arrow to each of the two walks.
Reading off the two coordinates therefore gives walks of equal
length. Conversely, pairing successive positions on two equally
long walks gives a product walk.

If several routes lead to the same destination, the failure of
one pair of walks need not settle the question. Any common length
will do. We write L(x,y) for the set of all positive lengths of
directed walks from x to y, allowing repeats. Even a walk back to
its starting point must follow at least one arrow.
A *loss* from (x,u) to (y,v) occurs precisely when L(x,y) in the
first account and L(u,v) in the second are both nonempty but have
no length in common.

The [existing analysis](../patterns/README.md#change-one-assumption-at-a-time)
varies the matching of names to see how small a part of the product
we can keep. Here we keep all nine pairs and ask whether trying
every matching exposes every loss. Each one-to-one matching, or
*alignment*, gives names to just three of them. To ask about a
route by name, we must be able to name its start and finish
**under the same matching**.

Neither the fork nor the chain allows a walk back to its start.
Suppose now that the first walk returns to a while the second
goes from a to b. At the start, (a,a), we have to match a with a.
At the finish, (a,b), we would have to match a with b instead.
Changing the match to name the finish would cost us the name
for the start.
The same difficulty arises whenever just one walk returns to its
starting point.

To state the test precisely, we use one sort of vertex, three
constants, and one binary relation E for the chosen reachability
test, with no apartness predicate. An alignment is
a bijection p from the first set of vertices to the second.
Name x denotes (x,p(x)). A loss from (x,u) to (y,v) can change
the answer to E(x,y) under some alignment exactly when
**x = y if and only if u = v**.

A one-to-one matching must preserve both sameness and difference.
Conversely, this condition lets us set p(x) = u and p(y) = v
without assigning two partners to any vertex. We can pair the
remaining vertices in any order. The argument works for equally
large finite graphs with all positions named.
In acyclic graphs no positive walk returns to its start, so every loss
is visible under some alignment.

## How much one alignment conceals

Does one alignment suffice to reveal all the losses in two
acyclic graphs? We compare the fork F and the chain C
with each other and with an inward fork I (a → c ← b). Like the
chain, the inward fork is hypothetical. Neither adds anything to
the creed’s grants.

The first nine rows cover all ordered pairs of these three
[example graphs](../../casaubon/explore.py#L411-L435) `FORK`, `CHAIN`,
and `INWARD`. To allow returns, we also use T, in which a and b
point to each other and c is isolated, and R, which adds c → a to
the chain.

Each row tests all 81 choices of a start and a finish in the
product. The first two counts give the number of choices for
which the finish is reachable under each test. “Exposed” counts
distinct losses seen across the six alignments. “Alignments”
counts matchings that reveal at least one loss.

| Pair | Independent | Synchronized | Lost | Exposed | Alignments |
| --- | --- | --- | --- | --- | --- |
| FF | 4 | 4 | 0 | 0 | 0 |
| FC | 6 | 4 | 2 | 2 | 2 |
| FI | 4 | 4 | 0 | 0 | 0 |
| CF | 6 | 4 | 2 | 2 | 2 |
| CC | 9 | 5 | 4 | 4 | 2 |
| CI | 6 | 4 | 2 | 2 | 2 |
| IF | 4 | 4 | 0 | 0 | 0 |
| IC | 6 | 4 | 2 | 2 | 2 |
| II | 4 | 4 | 0 | 0 | 0 |
| TT | 16 | 8 | 8 | 0 | 0 |
| TI | 8 | 4 | 4 | 0 | 0 |
| TR | 36 | 36 | 0 | 0 | 0 |
| RR | 81 | 27 | 54 | 18 | 3 |

Across the first nine rows, synchronization retains 37 of 49
independent pairs. FC and CC each show losses under just two
alignments, though CC loses twice as many pairs.

In FC the chain’s two steps from a to c can be paired independently
with either fork arrow. Matching like letters (the identity alignment)
reveals the loss from (a,a) to (c,c). Fixing a and exchanging b and c
reveals the other, from (a,a) to (b,c). No single alignment can
pair the chain’s c with both leaves of the fork.

Why does matching like letters reveal nothing in CC? With two
copies of the chain, identity matches every route to itself and
misses all four losses. Either copy can supply the long route
a → b → c against either short edge in the other. Exchanging b
and c matches the long route to the first edge a → b in both
directions of comparison. Exchanging a and b does the same for
the second edge b → c.

What changes when we allow returns? In TT a return takes an even
number of steps and a change of vertex an odd number. Every loss
pairs a return with a change, as from (a,a) to (a,b). Naming both
pairs would require matching a with both a and b.
All eight losses escape every alignment.

A return in T can, however, keep pace with a return in R.
In TR the first returns take two and three steps, yet both
walks return at six. Comparing only the shortest lengths would
miss that agreement. In T the destination depends on whether
the length is even or odd. In R it depends on the remainder
after division by three. The lengths from one through six give
every combination of the two remainders, so every independently
reachable pair survives.

In RR both walks go round a cycle of three. Now the two
remainders must agree. Even two changes of vertex can conflict
if one walk advances by one place and the other by two. Since
both walks change vertex, an alignment can expose such a loss
even though it cannot expose a return paired with a change.

## Can an unnamed witness do better?

In both TT and TI, synchronization costs us half the independent
edges. Yet under every alignment the two tests agree whenever
we specify both endpoints by name. In TI the inward fork
a → c ← b allows just one step. The exchange a → b → a in T
can match that step only by changing vertex. As in TT, every
loss pairs a return with a change.

If naming the finish prevents us from seeing the loss, we might
leave the finish unspecified. We can still insist that two walks
end at the same place. Can a and b reach **one common successor**,
wherever it lies?

Under the identity alignment in TI, a names (a,a) and b names
(b,b). One possible destination for both is (a,c). From (b,b) the two
arrows b → a in T and b → c in I take us there together.
From (a,a), however, getting back to a in T takes at least two
steps, a → b → a. The fork reaches c in one and can go no
further. So (a,c) works for both starts only if we let the
accounts travel independently.

The other candidate, (b,c), reverses the difficulty. Now it is
the start (b,b) that requires a return in T. These are the only
candidates because T alternates between a and b, while both
branches of I end at c. With synchronized steps (a,a) reaches only (b,c),
while (b,b) reaches only (a,c).

Each start still has a successor. If we gave each its own variable,
we could use those two different destinations and answer yes.
In `∃z (E(a,z) ∧ E(b,z))` the same z must serve twice. Either
destination works independently. Neither works under synchrony.

The same requirement limits how we can move vertices. Suppose
a map fixes the named vertices and sends independent edges to
synchronized edges. Where could it send (a,c)? The two edges
into (a,c) from the named starts would still have to end together,
at the image of (a,c). But (a,a) and (b,b) have no common
successor under synchrony. This rules out such a map in TI under
the identity alignment.

How far does this argument extend beyond a single shared
variable? An *existential conjunction* asks whether one assignment
satisfies every condition in a list. For a fixed alignment on
finite graphs, **such a map exists exactly
when the two relations agree on all existential conjunctions of
E-atoms and equalities**.

Given a map of this kind, we apply it to each value in an
independent solution. The map preserves edges and fixes the names.
Equal values have equal images, so the new assignment satisfies
the same conditions under synchrony. This is
how [homomorphisms transport witnesses](../../agda/Patterns.agda#L318-L327)
by composition. In reverse the identity works because every
synchronized edge already holds independently.

For the converse, finiteness lets us ask one question describing
the entire independent relation. We give each vertex a variable,
assert every edge between the corresponding variables, and equate
each named vertex’s variable to its name. The vertices themselves
supply a solution. If the two relations agree on all such questions,
there must be a synchronized solution too. Sending each vertex to
the value of its variable fixes the names by the equalities and
preserves every edge we asserted.

Could a shared variable also expose a loss in TT? Here we can
build the map for every alignment. Since c is isolated, only
the four pairs in {a,b} × {a,b} occur on edges. Each of these
active pairs independently reaches all four, including itself.

A synchronized step switches both letters, so equal letters stay
equal and unequal letters stay unequal. Within each of these two
blocks one step reaches the other pair and two steps return to the
start. We could therefore send all four active pairs into one
block if the names allowed it.

Every alignment names at least one active pair because at most one
of a and b can match c. If it names two, the matching fixes or
exchanges a and b, putting both named pairs in the same block.
We keep all names and isolated vertices fixed and send every unnamed
active pair to one chosen named active pair. Every independent edge
now lands inside that block. Thus no question of the stated form
detects the eight losses, even with shared variables.

This fold merges distinct assignments, so we cannot always
recover the choices the two accounts supplied. In the full
product, once we specify an assignment in each account for the
same pattern, each blank must receive the pair of values they
give it, in order. The product’s [unique pairing of maps with prescribed
projections](../../agda/Patterns.agda#L80-L93) thus guarantees
more than agreement about the existence of a solution.

Both TT and TI are hypothetical. The two arrows into c in TI
belong to the inward fork we supplied. In `381` the Father and Son
appear together in worship, giving us no second arrow of procession.

## Offline check

The [test](../../tests/test_inquiry_synchronous_paths.py) computes
reachability by closing the arrows to a fixed point. For independent
reachability it closes each graph separately before forming the
product. For synchrony it closes the product of immediate arrows.
It checks both results against an enumeration of exact lengths
1 through 9 in each factor. A shortest positive walk in the product
has no repeated vertex except a possible final return, since we
could cut out any shorter circuit. The product has nine vertices,
so nine steps suffice even on cycles.

The check exhausts all six matchings per row, verifies the TT
maps, and intersects the two TI successor sets under identity.
The length, visibility, and finite converse arguments above are
prose proofs.

```sh
python3.12 -B -m unittest tests.test_inquiry_synchronous_paths
```
