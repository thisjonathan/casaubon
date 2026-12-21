# Can named endpoints reveal when two paths fall out of step?

In the creed attributed to Constantinople I, the Spirit proceeds
*ἐκ τοῦ πατρὸς*. The Son appears beside the Father in the next clause,
where the question is who receives worship. Suppose another account
reaches the Spirit from the Father by way of an intermediate figure.
In what sense would the two accounts agree? If the question concerns
only the endpoints, a single step in the creed might answer to two
in the comparison. Asking for a counterpart to each step changes the
answer even when the names at both ends stay fixed.

The [local Greek entry](../../sources/catalog.json#L79-L94) identifies
the [parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
381 column, Spirit clause. Its gloss gives “from the Father”.
The [Exposition of the 150](../../sources/03-constantinople/case.json#L8-L18)
supplies `proceeds(spirit,father)` and, in the Son clause,
`begotten(word,father)` as direct grants under key `381`. Reading
“from the Father alone” would add `soleorigin(spirit,father)` and
[exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Without that addition, exclusivity remains OPEN in this fragment.
The graph comparisons leave those rules intact. My evidence for
the passage is the local record and mapping.

## What an agreement preserves

Following [the fourth witness](../patterns/README.md#from-a-clause-to-an-arrow),
I reverse the argument order and use one arrow from source to recipient
for generation and procession alike. With Father, Word and Spirit named
a, b and c, this gives the fork F (a → b, a → c). Keeping the two
predicates distinct would prevent a step of generation from matching
one of procession merely because their endpoints correspond. The chain
C (a → b → c) represents a hypothetical sequence of stages. Neither
this sequence nor the inward fork I (a → c ← b) adds a grant to the creed.

The product represents a position by a pair of vertices, one from
each account. If we first replace each graph’s arrows by all reachable
pairs, one product step can combine journeys of different lengths.
If we form the product first, every step must advance both coordinates
by one arrow. From (a,a) to (c,c) the fork takes one step and the
chain takes two. Agda already proves
[independent reachability and the impossibility of synchrony](../../agda/Comparisons.agda#L234-L243)
here. The latter proof rules out a path by construction. It supplies
no signed denial about procession. The [existing analysis](../patterns/README.md#change-one-assumption-at-a-time)
also varies the matching of names to study core size. What remains
unclear is whether varying that matching can expose **every** difference
between the two path relations. It can for these three graphs, even
though the identity matching misses the largest discrepancy.

For endpoints x and y let L(x,y) collect all positive lengths of
directed walks between them, allowing repeats. For (x,u) and (y,v),
independent reachability requires both L(x,y) and L(u,v) to be nonempty.
Synchronized reachability requires their intersection to be nonempty.
Indeed, projecting a product walk gives two walks of the same length,
and pairing corresponding vertices of any two such walks recovers a
product walk. Thus the losses are exactly the pairs of disjoint nonempty
length sets. Pooling the arrows would allow a walk to switch accounts
along the way and answer a different question.

The observation language has one sort, one binary relation E for the
chosen reachability relation and three constants. There is no apartness
predicate. An alignment is a bijection p between the vertex sets, so
name x denotes (x,p(x)). A loss can appear in a named atom precisely
when **x = y if and only if u = v**. Necessity follows from injectivity.
Conversely the prescriptions p(x) = u and p(y) = v then give a partial
bijection which extends by matching the remaining vertices. This works
for any two equally large finite graphs with all positions named.
In particular every loss between acyclic graphs is exposed somewhere,
since a positive walk in either graph has distinct endpoints.

## How much one alignment conceals

The first nine rows cover all ordered pairs of the three
[example graphs](../../casaubon/explore.py#L411-L435). To test the
acyclic restriction, T exchanges a and b with c isolated, and R adds
c → a to the chain. Each row compares all 81 ordered endpoint pairs
on the nine product vertices. “Exposed” counts distinct losses visible
across the six alignments, while “Alignments” counts matchings showing
at least one loss.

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

FC and CC each register a difference under just two alignments.
In FC the chain’s long route a → c can meet either fork arrow in
the independent relation. Fixing a and exchanging b and c exposes
the loss from (a,a) to (b,c) that the identity misses. In CC either
coordinate can supply the long route against either short edge in the
other, doubling the loss. Identity now matches each route to itself
and conceals all four. Across the nine comparisons, synchronization
retains 37 of 49 independent pairs.

In TT a return takes an even number of steps and a change of vertex
an odd number. Every loss therefore pairs a return with a change,
as from (a,a) to (a,b). No bijection can display both endpoints
as names. Yet unequal shortest lengths alone would be a poor test.
In TR the first returns take two and three steps, but both coordinates
return at six. Every prescribed pair of residues modulo two and three
occurs within those six steps. In RR the two residues modulo three
must agree, so even two changes can conflict, as when one walk
advances by one place and the other by two.

## Can an unnamed witness do better?

TT and TI both lose half their edges without changing a single
named atom under any alignment. In TI the inward fork permits only
one step, so each loss pairs a return in T with a change in I.
The two rows part company when we ask whether a and b have a
common successor, wherever it lies in the product.

Under the identity alignment in TI, a names (a,a) and b names
(b,b). Independently, each can reach both (a,c) and (b,c), since
T can either change vertex in one step or return in two while
either branch of I ends at c. Synchronizing the walks forces T
to change vertex. That leaves (b,c) as the only successor of
(a,a) and (a,c) as the only successor of (b,b). Each source
still has a successor, but `∃z (E(a,z) ∧ E(b,z))` has gone from
two witnesses to none. Sharing z requires the same pair to
answer both questions. Giving each atom its own variable would
conceal the difference.

This failure rules out any map from independent to synchronized
reachability that fixes the names and preserves edges. Such a map
would have to send either common successor to a common successor.
More generally, for a fixed alignment, **agreement on all existential
conjunctions of E-atoms and equalities is equivalent to the existence
of such a map**. The
identity already preserves edges in the reverse direction, and
[homomorphisms transport witnesses](../../agda/Patterns.agda#L318-L327)
by composition. Conversely, we can describe the finite independent
relation in one existential conjunction. We quantify one variable
per vertex, assert every edge and equate each named vertex’s
variable to its name.
The vertices themselves witness this conjunction independently.
Any synchronized assignment satisfying it supplies the required map.

In TT we can construct the map for every alignment. Each of the four
active pairs in {a,b} × {a,b} independently reaches all four, including
itself. Synchronization splits them into two complete blocks, according
to whether the coordinates agree. Every alignment names at least one
active pair, since only one of a and b can map to c. If it names two,
they belong to the same block, since the matching either fixes or
exchanges a and b.

The fold fixes all names and isolated vertices and sends each remaining
active pair to one chosen named active pair. Every independent edge
then lands inside the same complete block, so even a variable shared
across several atoms cannot expose the eight losses. The fold merges
assignments, so this agreement in truth falls short of the product’s
[unique pairing of maps with prescribed
projections](../../agda/Patterns.agda#L80-L93).

Both comparisons are hypothetical. In particular, the two arrows
into c in TI belong to the inward fork we supplied. The Spirit
clause names the Father and Son together in worship, which gives
us no second arrow of procession under the reading of `381`.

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
