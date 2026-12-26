# Which names force a fourth vertex?

The Spirit proceeds from the Father. In the next phrase of the
[creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
the Son appears alongside the Father in worship. If a comparison
keeps the Spirit in view but leaves the source of procession unnamed,
how much of the argument about origins must it retain?

In the original fork and chain comparison, **naming the Spirit fixes
the pair of answers to “Who points to the Spirit?”** Yet a record of
that pair can lose the other branch of the fork. To keep two arrows
we need a second name, either Father or Son, even though neither
occurs in the question.

## What does it mean to keep a name?

In the [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the local catalog prints “τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον” and glosses
it “Who proceeds from the Father”. The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
grants `proceeds(spirit,father)` and, from the passage on the Son,
`begotten(word,father)`. Reading “from the Father” as “from the Father alone” would supply
`soleorigin(spirit,father)` and [exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Neither sign of exclusivity follows in this fragment. I used the local
catalog and mapping only. The linked parallel creeds and
[council edition](https://www.papalencyclicals.net/councils/ecum02.htm)
remain unconsulted.

The [fourth witness study](../patterns/README.md#from-a-clause-to-an-arrow)
reverses the recipient-first order of both grants and treats generation
and procession alike as immediate arrows. This gives a fork from Father
(a) to Son (b) and Spirit (c). A hypothetical chain runs from source
(a) through articulation (b) to enactment (c). Initially we match like
letters. Keeping a name means requiring maps to fix that correspondence.
Releasing the Son leaves the generation arrow intact. No change to the
Greek or to the document’s grants follows from varying these constraints.

There is one sort, a binary relation E and the selected constants.
The product pairs each possible answer in the fork with each possible
answer in the chain, requiring an arrow in both coordinates. Pooling
the two sets of arrows under the original names would give c two named predecessors.
Here the sole predecessor of C = (c,c) is w = (a,b). Writing A and B
for the other diagonal pairs, we can see every arrow at once.

| Source | Recipients |
| --- | --- |
| A = (a,a) | B = (b,b) and (c,b) |
| w = (a,b) | (b,c) and C = (c,c) |

The remaining three pairs are isolated. We seek a smallest retract,
an induced part onto which the whole product maps while preserving
arrows and names and fixing every retained vertex. Projection onto
this part and inclusion back preserve the existence of solutions to
existential conjunctions of facts and equalities. Only the
[product law](../../agda/Patterns.agda#L80-L93) guarantees a unique
pairing for every prescribed pair of assignments. A fold can merge
the two recipients of A.

## A fixed answer can survive in a smaller comparison

[WitnessImage.forced and releaseC](../../agda/Comparisons.agda#L165-L189)
already settle [which names fix w](../laws/Patterns.md#check-the-fourth-witness).
C forces w by its unique incoming arrow, whereas even A and B together
allow w to move when C is free. Does fixing w therefore force four
vertices? With C alone, both sources can go to w and every other
vertex to C. The answer survives in just two vertices.

Yet fixing **either** A or B alongside C forces four. A needs a
recipient, and neither choice belongs to the arrow w → C. B in turn
requires A as its only predecessor. Thus even without naming the
Father, keeping both recipients forces two disjoint edges. Four
suffice by folding the leaves of each row onto its diagonal recipient, fixing both
sources and sending isolates to A. Without C both rows can fold onto
A → B. A loop would be needed to do better than two.

## Why four can have two explanations

The same count works for any finite disjoint union of outward stars
and isolated vertices with at least one edge and no other relations.
Each named isolate costs one vertex. Each star containing a name
costs its root plus the larger of one and the number of named leaves.
If no star contains a name, an additional two vertices suffice and
are necessary for the whole collection of stars.

Indeed, a fixed leaf forces its unique parent, and a fixed parent
requires at least one of its own leaves. These costs add because the
stars are disjoint. Keeping precisely those vertices allows every
other leaf of a retained star to fold onto a retained sibling.
Every untouched star can map to one retained edge, choosing an edge
first if necessary. Unnamed isolates may go anywhere in the image.
This proves the minimum and explains why counting fixed vertices
alone can miss the cost of a choice between interchangeable leaves.

The [earlier alignment comparison](../patterns/README.md#change-one-assumption-at-a-time)
keeps all three names. Here each row lists the chain positions matched
to fork a, b, c in that order. Columns give the names retained on the
fork side. Entries are computed minimum sizes for immediate arrows.

| Alignment | ∅ | a | b | c | ab | ac | bc | abc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| abc | 2 | 2 | 2 | 2 | 2 | 4 | 4 | 4 |
| acb | 2 | 2 | 2 | 2 | 4 | 2 | 4 | 4 |
| bac | 2 | 2 | 3 | 2 | 3 | 2 | 3 | 3 |
| bca | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 3 |
| cab | 2 | 3 | 3 | 2 | 4 | 3 | 3 | 4 |
| cba | 2 | 3 | 2 | 3 | 3 | 4 | 3 | 4 |

In both abc and cab all three names cost four. But in cab the names
a and b fix the isolates (a,c) and (b,a). Even before c is named,
these two vertices must accompany a single edge. By contrast, in abc
the same two names already form an edge and leave the other star free.
Only in the first two rows does a minimum of four require two arrows.

Adding a positive binary relation `Apart` changes the argument.
Two cells must remain apart when they differ in **both** coordinates.
Now **all 48 minima are nine**. This is an instance of
[TwoEdges.normal-form](../../agda/Nine.agda#L124-L176).
Even before names restrict the maps, preservation of apartness and
the two arrows A → B and w → C permits only the identity or an
exchange of the fork leaves throughout the board. Both are bijections.
The nine vertices express a constraint on comparison. They supply
no additional persons or signed denials in the creed.

## Offline check

The [companion test](../../tests/test_inquiry_preserving_forks.py)
runs the core search to exhaustion of proper folds for six alignments,
eight subsets and both signatures. For E alone it also checks all
512 subsets of cells as possible fixed sets against all 512 candidate
images, testing whether each root can carry its leaves into the image.
For apartness it filters all 3⁹ coordinate colourings, then checks
all 144 ordered pairs of surviving colourings against the arrows.
Two maps survive. The general star argument is a paper proof.
Neither that argument nor the Python searches extend the Agda certificates.

```sh
python3.12 -B -m unittest tests.test_inquiry_preserving_forks
```
