# Can named endpoints reveal when two paths fall out of step?

In the creed attributed to Constantinople I, the Spirit proceeds
*ἐκ τοῦ πατρὸς*, “from the Father”. The Son appears beside the Father
in the next clause, where the question is who receives worship.
Suppose we draw a single arrow from the Father to the Spirit and
compare it with a hypothetical route through an intermediary.
An index giving only the source and the final recipient would
record the same thing twice.
Yet by the time the second route reaches the intermediary, the
first has already reached the Spirit. **What could answer to the
second step?**

Whether we need an answer depends on what we want to compare.
If each stage in one account must have a counterpart in the other,
we need to know how many steps each route can take. We will see
why a discrepancy can escape every way of matching the names.
Sometimes we can bring it to light by naming two starting points
and asking whether they have a destination in common.

The [local Greek entry](../../sources/catalog.json#L79-L94) gives the
wording and gloss for the 381 column, Spirit clause, of the
[parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
For the passage I consulted only the local record and the mapping of the
[Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18).
Under key `381` the mapping takes `proceeds(spirit,father)` directly
from this clause and `begotten(word,father)` from the Son clause.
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
stage. Matching it to the Word is a choice we make for the
comparison. Neither the chain nor the inward fork I (a → c ← b)
used below adds anything to the creed’s grants.

If we ask only whether c is reachable from a, the fork and the
chain agree. Each supplies a route of its own. Pooling the arrows
would let us switch accounts midway. We keep the accounts separate
and ask whether we can follow the two routes together.

In the *product* we record both positions together, fork first.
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

The order in which we form the product matters. If we first record
which destinations each account can reach in one or more steps,
the product pairs the fork’s whole journey with the chain’s.
If we pair immediate arrows first and then trace routes, each
step contributes exactly one arrow to each of the two walks.
Reading off the two coordinates therefore gives walks of equal
length. Conversely, pairing successive positions on two equally
long walks gives a product walk.

Where several routes are available, a single pair of equally long
walks suffices. Write L(x,y) for all positive lengths of directed
walks from x to y, allowing repeats. Even a walk back to its
starting point must follow at least one arrow.
A *loss* from (x,u) to (y,v) occurs precisely when L(x,y) and L(u,v)
are both nonempty but have no length in common.

The [existing analysis](../patterns/README.md#change-one-assumption-at-a-time)
asks how the matching of names affects the size of the smallest
part we can keep. Here we ask whether trying every matching exposes
every loss. Each matching names only three of the nine pairs.
To ask about a route by name, we must be able to name its start
and finish **under the same matching**. Suppose the first walk
returns to a while the second goes from a to b. Naming the start
(a,a) would pair a with a. To name the finish (a,b) we would
have to pair the same vertex with b as well.

We have one sort of vertex, three constants, and one binary relation
E for the chosen reachability test, with no apartness predicate.
An alignment matches the vertices one to one by a bijection p.
Name x denotes (x,p(x)). A loss from (x,u) to (y,v) can change
the answer to E(x,y) under some alignment exactly when
**x = y if and only if u = v**.
A one-to-one matching must preserve both sameness and difference.
Conversely, this condition lets us set p(x) = u and p(y) = v and
pair the remaining vertices in any order.
This works for equally large finite graphs with all positions named.
In acyclic graphs no positive walk returns to its start, so every loss
is visible under some alignment.

## How much one alignment conceals

The first nine rows compare all ordered pairs of the three
[example graphs](../../casaubon/explore.py#L411-L435) `FORK`, `CHAIN`,
and `INWARD`. To allow returns, T exchanges a and b with c isolated,
and R adds c → a to the chain. Each row tests all 81 ordered pairs
of product vertices. “Exposed” counts distinct losses seen across
the six alignments. “Alignments” counts matchings that reveal at
least one loss.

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
reveals the other, from (a,a) to (b,c).

With two copies of the chain, identity matches every route to itself
and misses all four losses. Either copy can now supply the long route
against either short edge in the other. Exchanging b and c matches
the long route to the first edge in both directions of comparison.
Exchanging a and b does the same for the second edge.

In TT a return takes an even number of steps and a change of vertex
an odd number. Every loss pairs a return with a change, as from
(a,a) to (a,b). Naming both pairs would require matching a with
both a and b. All eight losses escape every alignment.

Unequal shortest lengths alone would mislead us in TR. The first
returns take two and three steps, yet both walks return at six.
Within those six steps every combination of remainders on division
by two and three occurs, so every independently reachable pair
survives. In RR both walks go round a cycle of three. Their remainders
must agree, so even two changes can conflict if one advances by one
place and the other by two.

## Can an unnamed witness do better?

In both TT and TI, synchronization costs us half the independent
edges. Yet under every alignment, if we name a start and a finish,
we get the same answer as before about whether one can reach the
other. In TI we compare the exchange a → b → a in T with the inward
fork a → c ← b in I. The fork allows just one step, so every loss
again pairs a return with a change. No alignment can name both
ends of such a route. But we can name two starting points and
leave the destination unspecified.
Can a and b reach **one common successor**, wherever it lies?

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

This rules out any map that fixes the names and sends independent
edges to synchronized edges in TI under identity. The image of
either common successor would have to be reachable from both starts.

For a fixed alignment on finite graphs, **such a map exists exactly
when the two relations agree on all existential conjunctions of
E-atoms and equalities**. These questions ask whether one assignment
satisfies all the conditions. Applying the map to each value in a
solution gives a synchronized solution. This is how
[homomorphisms transport witnesses](../../agda/Patterns.agda#L318-L327)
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

In TT we can build the map for every alignment. Each of the four
active pairs in {a,b} × {a,b} independently reaches all four,
including itself. A synchronized step switches both letters, so
equal letters stay equal and unequal letters stay unequal. Within
each of these two blocks one step reaches the other pair and two
steps return to the start.

Every alignment names at least one active pair because at most one
of a and b can match c. If it names two, the matching fixes or
exchanges a and b, putting both named pairs in the same block.
We keep all names and isolated vertices fixed and send every unnamed
active pair to one chosen named active pair. Every independent edge
now lands inside that block. Thus no question of the stated form
detects the eight losses, even with shared variables. This fold
merges assignments, so agreement about existence falls short of the
product’s [unique pairing of maps with prescribed
projections](../../agda/Patterns.agda#L80-L93).

Both comparisons are hypothetical. The two arrows into c in TI
belong to the inward fork we supplied. In `381` the Father and Son
appear together in worship, giving us no second arrow of procession.

## Offline check

The [test](../../tests/test_inquiry_synchronous_paths.py) compares
closure to a fixed point in each order with a separate enumeration
of exact lengths 1 through 9 in each factor. A shortest positive walk
in the product has no repeated vertex except a possible final return,
so nine steps suffice even on cycles. The check exhausts all six
matchings per row, verifies the TT maps, and intersects the two TI
successor sets under identity. The length, visibility, and finite
converse arguments above are prose proofs.

```sh
python3.12 -B -m unittest tests.test_inquiry_synchronous_paths
```
