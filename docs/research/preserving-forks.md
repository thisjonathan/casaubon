# Which names force a fourth vertex?

In the [creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
the Spirit proceeds from the Father. The Son appears beside the Father
in the next phrase, where the subject is worship. The Son’s own
origin from the Father belongs to a separate clause.

Suppose we compare these two claims of origin with a hypothetical
chain. We match the Father with its source, the Son with its
intermediary, and the Spirit with its final recipient. If we
shorten our record of the comparison, how much can we recover
by insisting that the Spirit stay paired with the final recipient?

We can still tell who immediately precedes each of them. In the
creed the answer is the Father. In the chain it is the intermediary,
the very figure we first paired with the Son. To record both
answers together we pair the Father with the intermediary.

Suppose we draw the same kind of arrow for generation and
procession. With only the Spirit’s match fixed, we can reduce
the whole comparison to one arrow from the pair of sources to
the pair of recipients. Why do we need two arrows and four pairs
as soon as we also keep the original match for **either Father or Son**?

## What does it mean to keep a name?

A name fixes one pair of positions in the comparison. Keeping the
Son’s name, for instance, requires every shorter record to keep
the Son paired with the intermediary. If we release his name, we
lift that requirement. The two claims of origin we draw from the
creed stay the same.

For the [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the local catalog gives “τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον” and the gloss
“Who proceeds from the Father”. The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
records `proceeds(spirit,father)` and, from the Son clause,
`begotten(word,father)`, where `word` names the Son.

Reading “from the Father” as “from the Father alone”
would add `soleorigin(spirit,father)` and
[exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Exclusivity remains OPEN in this fragment because neither it nor its
denial follows. I consulted only the local catalog and mapping for
the passage. The linked parallel creeds and
[council edition](https://www.papalencyclicals.net/councils/ecum02.htm)
remain unconsulted.

The grants for generation and procession both put the recipient
first. Following the
[fourth witness study](../patterns/README.md#from-a-clause-to-an-arrow),
we draw arrows in the opposite direction, from source to recipient.
Using the same kind of immediate arrow for both gives us a fork
from the Father (a) to the Son (b) and the Spirit (c). The chain
we supply for comparison runs from source (a) through articulation
(b) to enactment (c). Our initial matches pair like letters.

When we ask “Who points to the Spirit?” the fork gives us the
Father (a). For the corresponding place in the chain, enactment
(c), the answer is articulation (b). Pooling the arrows would give c
two named sources, a and b. To remember which account supplied which
answer, we write them together, fork first, as w = (a,b).

The **product** makes all nine such pairs available. They form one
sort of vertex, and the selected names are constants. An arrow in
the binary relation E requires an immediate step in both accounts.
Since only a points to c in the fork and only b in the chain, w is
the only source of an arrow into C = (c,c). The table shows every
arrow, leaving three pairs isolated.

| Source | Recipients |
| --- | --- |
| A = (a,a) | B = (b,b) and (c,b) |
| w = (a,b) | (b,c) and C = (c,c) |

Whichever names we keep, we can compare either branch of the fork
with either step of the chain. That is why the Spirit also appears
in the first row. Suppose a reader chooses the Spirit’s procession
from the Father as a parallel to the first step. From A = (a,a)
we reach the Spirit in the fork and articulation in the chain.
Only (c,b) records those choices together.

Would keeping all three names protect the reader’s choice?
The Spirit’s name fixes **(c,c)**, leaving (c,b) free. The only
arrow involving (c,b) starts at A, and A already points to B = (b,b).
So we can merge (c,b) with B and still answer “Where does A point?”
But reading the two positions of B gives us the Son and articulation.
We would now match generation to the first step of the chain even
though the reader chose procession.

**A solution survives even though the fork’s choice of c is lost.**
An assignment specifies how a reader fills each blank in a pattern.
Here the blank is the recipient of the arrow from A. In the full
product the [product law](../../agda/Patterns.agda#L80-L93) pairs
any two assignments for the same pattern uniquely. At each blank
the first coordinate must give the answer in the fork and the
second the answer in the chain. To recover both assignments this
way from a shorter record, we must keep every pair they use.

How small can the record be if we need only know whether a solution
exists? We seek a **retract** with as few vertices as possible. We
keep the named pairs, choose which other vertices to retain, and
keep all arrows between retained vertices. For this smaller record
to be a retract, we must be able to fold the whole product onto it.
The fold must fix every retained vertex and send arrows to arrows.

An *existential conjunction* asks whether one assignment satisfies
all the facts and equalities in a list. Given a solution, we can
apply the fold to every value. This preserves the arrows and leaves
the names in place. Equal values stay equal because the fold sends
each vertex to just one place. Conversely, any solution in the
smaller record already works in the product. Thus the two records
agree on whether a solution exists.

## A fixed answer can survive in a smaller comparison

At A we could replace one recipient with another. Could we do the
same for the source of the arrow into C? If we fix C, the fold
must send w → C to an arrow ending at C. The second row gives only
one possibility, w → C itself. So keeping the Spirit’s match fixes
the pair of sources w even if we release both other names.

With C alone fixed by name, we can send both sources to w and every
other vertex to C. All four arrows then become w → C. A single
vertex would need an arrow back to itself, and there is no such
loop. So two vertices suffice and both are indispensable.

If we release C, both rows can instead fold onto A → B, moving w
even while A and B stay fixed. Again two vertices suffice.
[WitnessImage.forced and releaseC](../../agda/Comparisons.agda#L165-L189)
settle [which names fix w](../laws/Patterns.md#check-the-fourth-witness).

What forces us to keep both rows? If we keep the Father’s match
as well as the Spirit’s, we need A in addition to w and C. Each
arrow out of A must still start at A after the fold. The first row
shows that A points to neither w nor C. We therefore need a
fourth vertex, but we can choose between B and (c,b).

Keeping the Son’s match instead of the Father’s takes away that
choice. We must keep B, and only A points to B. In either case
four vertices suffice. We keep A → B and w → C, fold (c,b) onto B
and (b,c) onto C, and send the three isolated vertices to A.

## Why four can have two explanations

So far we have matched like letters. If we change the matches,
will a count of four still tell us that we need two arrows?
The arrows in the product depend only on the fork and the chain.
Changing the matches can give a name to an isolated vertex, which
we must then keep even though no arrow touches it.

To count the vertices we need, we can consider each row of the
first table separately. Each row forms an outward star, a root
pointing to its leaves. The same reasoning works for any finite disjoint
union of such stars and isolated vertices with at least one edge
and no other relations.

A named leaf forces its only parent to stay, just as C forced w.
A fixed root needs at least one leaf even if none is named, as we
saw when we fixed A. Each star containing a name therefore costs
its root plus the larger of one and the number of named leaves.
Each named isolate costs one vertex. If no star contains a name,
we still need two vertices beyond the named isolates for one edge.

These costs add because the stars are disjoint. To see why they
suffice, we fold each remaining leaf of a retained star onto a
retained sibling. If no star contains a name, we first choose one
edge to keep. We can then fold every unnamed star onto a single
retained edge, sending its root to the source and all its leaves
to the recipient. Unnamed isolates can go anywhere in the smaller
record.

The [earlier alignment comparison](../patterns/README.md#change-one-assumption-at-a-time)
keeps all three names. Here we vary which names we keep for each
alignment. Each row lists the chain positions matched to fork
positions a, b, and c in order. Each column selects the matches
to keep by their **fork** positions, from none (∅) to all three
(abc). The entries give the computed minimum numbers of vertices
for immediate arrows.

| Alignment | ∅ | a | b | c | ab | ac | bc | abc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| abc | 2 | 2 | 2 | 2 | 2 | 4 | 4 | 4 |
| acb | 2 | 2 | 2 | 2 | 4 | 2 | 4 | 4 |
| bac | 2 | 2 | 3 | 2 | 3 | 2 | 3 | 3 |
| bca | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 3 |
| cab | 2 | 3 | 3 | 2 | 4 | 3 | 3 | 4 |
| cba | 2 | 3 | 2 | 3 | 3 | 4 | 3 | 4 |

With all three names, abc and cab both require four vertices.
We can see what those four preserve by releasing c. In abc the
two remaining names already form A → B, so the other star can fold
onto that edge. In cab they fix two isolates, (a,c) and (b,a).
We still need an edge beside them, so the count stays at four.
Only in the first two rows does a minimum of four require two
arrows.

In abc the fold onto A → B merges C with B even though they differ
in **both** coordinates. What if we want to preserve that distinction
even after releasing c? We add the positive binary relation
`Apart`, which holds precisely when two vertices differ in both
coordinates.

If folds must preserve `Apart` as well as E, **all 48 minima are nine**.
Every fold preserves apartness and sends A → B and w → C to
arrows, so [TwoEdges.normal-form](../../agda/Nine.agda#L124-L176)
applies even without names. The theorem tells us that the map
leaves the chain coordinate unchanged and applies the same
permutation to the fork at every chain position. That permutation
fixes the root, so the only possibilities are the identity and an
exchange of the fork leaves throughout the product. Both are
bijections, so no vertices can merge.

The extra vertices record distinctions we asked the comparison to
preserve. They add no persons to the creed. The Son’s place beside
the Father in worship still supplies neither a second source of
procession nor a signed denial of one.

## Offline check

The [companion test](../../tests/test_inquiry_preserving_forks.py)
runs the core search for six alignments and eight subsets of names,
first with E alone and then with E and `Apart`. Each search continues
until no proper fold remains. For E alone the test also considers
all 512 subsets of vertices as possible fixed sets. It checks all
512 candidate images by asking whether each root and its leaves
can map into the image while fixing every vertex in it. For each
fixed set it compares the minimum size of an image containing that
set with the size returned by the core search.

For apartness the test tries all 3⁹ colourings of the nine vertices
for one coordinate. It keeps those that give different colours to
vertices related by `Apart`, then checks all 144 ordered pairs of
surviving colourings against the arrows. Two maps survive.

The general star argument is a paper proof.
Neither that argument nor the Python searches extend the Agda certificates.

```sh
python3.12 -B -m unittest tests.test_inquiry_preserving_forks
```
