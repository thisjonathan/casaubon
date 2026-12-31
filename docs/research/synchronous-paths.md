# Can named endpoints reveal when two paths fall out of step?

In the creed attributed to Constantinople I, the Spirit proceeds
*ἐκ τοῦ πατρὸς*, “from the Father”. The Son appears beside the Father
in the next clause, where the question is who receives worship.
Suppose another account led from the Father to the Spirit through
an intermediary. Both routes begin and end alike. Yet when the
second reaches the intermediary, the first has already reached the
Spirit. **What could answer to the second step?**

The [local Greek entry](../../sources/catalog.json#L79-L94) gives the
wording and gloss for the 381 column, Spirit clause, of the
[parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/).
I consulted only the local record and the mapping of the
[Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18).
Under key `381` the mapping takes `proceeds(spirit,father)` directly
from this clause and `begotten(word,father)` from the Son clause.
Reading “from the Father alone” would add `soleorigin(spirit,father)`
and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Exclusivity remains OPEN here because the selected clauses and rules
establish neither it nor its denial.

## What an agreement preserves

Following [the fourth witness](../patterns/README.md#from-a-clause-to-an-arrow),
I draw each arrow from source to recipient, reversing the order in
the two grants. The Father (a) points both to the Word (b) and to
the Spirit (c). This fork F (a → b, a → c) treats generation and
procession alike. Keeping them distinct would prevent a match based
solely on corresponding endpoints. The chain C (a → b → c) represents
the hypothetical stages. Like the inward fork I (a → c ← b) used
below, it adds nothing to the creed’s grants.

In the *product* we record both positions together, fork first.
From (a,a) each account independently reaches c. Now require one
arrow in each account at every step, with no waiting. The direct
route in the fork takes us to (c,b). The chain still needs to go
from b to c, but the fork has no arrow out of c. Choosing its other
branch would strand us just as soon at (b,b).

The Agda proofs `Reachable.independent` and `Reachable.noSynchrony`
establish [independent reachability and the impossibility of synchrony](../../agda/Comparisons.agda#L234-L243)
from (a,a) to (c,c). Ruling out such a joint walk supplies no
signed denial about procession.

Recording reachable pairs in each account before forming the product
lets the accounts travel independently.
Tracing routes in the product of immediate arrows keeps them in step.
Pooling arrows would let us switch accounts midway.

Reading a product walk one coordinate at a time gives two
walks of equal length. Conversely, pairing successive positions on
two equally long walks gives a product walk. Write L(x,y) for all
positive lengths of directed walks from x to y, allowing repeats.
A *loss* from (x,u) to (y,v) occurs precisely when L(x,y) and L(u,v)
are both nonempty but have no length in common.

The [existing analysis](../patterns/README.md#change-one-assumption-at-a-time)
asks how the matching of names affects the size of the smallest
part we can keep. Here we ask whether trying every matching exposes
every loss. Each matching names only three of the nine pairs.
If one walk returns to its start while the other ends somewhere new,
naming both ends would match one point to two different partners.

We have one sort of vertex, three constants and one binary relation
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
[example graphs](../../casaubon/explore.py#L411-L435) `FORK`, `CHAIN`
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

TT and TI both lose half their edges without changing a single
answer about reachability between names under any alignment.
In TI the inward fork allows only one step, so again every loss
pairs a return with a change.
Can a and b reach **one common successor**, wherever it lies?

Under identity in TI, a names (a,a) and b names (b,b). Both branches
of I end at c. Since T can change vertex in one step or return in
two, each starting pair independently reaches both (a,c) and (b,c).
Synchronizing forces T to change vertex on the one step available.
Now (a,a) reaches only (b,c), while (b,b) reaches only (a,c).
Each still has a successor. Giving each starting point its own
variable would miss the loss of both answers to
`∃z (E(a,z) ∧ E(b,z))`, where the same z must serve twice.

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
the entire independent relation. Give each vertex a variable, assert
every edge between the corresponding variables and equate each named
vertex’s variable to its name. The vertices themselves supply a
solution. If the same question has a synchronized solution, the
value assigned to each variable tells us where to send its vertex.

In TT we can build the map for every alignment. Each of the four
active pairs in {a,b} × {a,b} independently reaches all four,
including itself. A synchronized step switches both letters, so
equal letters stay equal and unequal letters stay unequal. Within
each of these two blocks one step reaches the other pair and two
steps return to the start.

Every alignment names at least one active pair because at most one
of a and b can match c. If it names two, the matching fixes or
exchanges a and b, putting both named pairs in the same block.
Keep all names and isolated vertices fixed and send every unnamed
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
matchings per row, verifies the TT maps and intersects the two TI
successor sets under identity. The length, visibility and finite
converse arguments above are prose proofs.

```sh
python3.12 -B -m unittest tests.test_inquiry_synchronous_paths
```
