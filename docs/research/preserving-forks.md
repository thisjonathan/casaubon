# Which names force a fourth vertex?

In the [creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
the Spirit proceeds from the Father. The Son appears beside the Father
in the next phrase, where the subject is worship. The Son’s own
origin from the Father belongs to a separate clause.

Suppose we compare these two claims of origin with a hypothetical
chain. We match the Father with its source, the Son with its
intermediary, and the Spirit with its final recipient. How much
of the comparison can we recover if we insist on keeping only
the Spirit’s match?

We can still tell who immediately precedes the Spirit in one account
and who immediately precedes the final recipient in the other.
Yet if we draw the same kind of arrow for generation and procession,
one arrow in the shorter record can serve for both. To require two
arrows we must also keep the match for **either Father or Son**.

## What does it mean to keep a name?

For the [381 column, Spirit clause](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/),
the local catalog gives “τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον” and the gloss
“Who proceeds from the Father”. The [mapping for `381`](../../sources/03-constantinople/case.json#L8-L18)
records `proceeds(spirit,father)` and, from the Son clause,
`begotten(word,father)`. Reading “from the Father” as “from the Father alone”
would add `soleorigin(spirit,father)` and
[exclude procession from the Son](../../casaubon/corpus.py#L84-L89).
Exclusivity remains OPEN in this fragment because neither it nor its
denial follows. I consulted only the local catalog and mapping for
the passage. The linked parallel creeds and
[council edition](https://www.papalencyclicals.net/councils/ecum02.htm)
remain unconsulted.

The [fourth witness study](../patterns/README.md#from-a-clause-to-an-arrow)
reads both grants from source to recipient, reversing their written
order. We follow it in drawing the same kind of immediate arrow for
generation and procession. This gives a fork from Father (a) to Son
(b) and Spirit (c). The chain we supply for comparison runs from
source (a) through articulation (b) to enactment (c).

Initially we match like letters. Keeping the Son’s name means that
every shorter record must keep the Son paired with articulation.
If we release his name, we lift that requirement. The Father still
points to the Son in the fork, and we can still compare that arrow
with either step of the chain.

Consider the question “Who points to the Spirit?” The fork gives
the Father (a). For the corresponding place in the chain, enactment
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

The Spirit also appears in the first row. Suppose we compare the
Spirit’s procession from the Father with the first step of the chain. From
A = (a,a) we reach the Spirit in the fork and articulation in the
chain. Only (c,b) records those choices together. Keeping the
Spirit’s name fixes **(c,c)**. Even if we keep all three names,
we can merge (c,b) with B = (b,b). The only arrow involving (c,b)
starts at A, and A already points to B.

After the merger we can still answer “Where does A point?” But
reading the two positions of B gives us the Son and articulation.
We would now match generation to the first step of the chain even
if we originally chose procession. **A solution survives even though
the fork’s choice of c is lost.** In the full product the
[product law](../../agda/Patterns.agda#L80-L93) pairs any two assignments
for the same pattern uniquely. To recover both assignments from a
shorter record by reading off the coordinates, we must keep every
pair they use.

How small can the record be if we need only know whether a solution
exists? We seek a **retract** with as few vertices as possible. We keep all
arrows between retained vertices and fold the whole product onto
that smaller record. The fold must fix every retained vertex, respect
the chosen names, and send arrows to arrows. If an assignment
satisfies a list of facts and equalities, applying the fold to every
value gives another solution. Equal values stay equal because the
fold sends each vertex to just one place. Conversely, any solution
in the smaller record already works in the product. Thus the two
records agree on existence for these existential conjunctions.

## A fixed answer can survive in a smaller comparison

Why does the answer about the Spirit survive when the choice of
recipient can disappear? If we fix C, the fold must send w → C to
an arrow ending at C. The second row gives only one possibility,
w → C itself. With C alone fixed by name, we can send both sources
to w and every other vertex to C. All four arrows then become w → C.
A single vertex would need an arrow back to itself, and there is no
such loop. So two vertices suffice and both are indispensable.

If we release C, both rows can instead fold onto A → B, moving w
even while A and B stay fixed. Again two vertices suffice.
[WitnessImage.forced and releaseC](../../agda/Comparisons.agda#L165-L189)
settle [which names fix w](../laws/Patterns.md#check-the-fourth-witness).

If we keep the Father’s match as well as the Spirit’s, we need
A in addition to w and C. The fold must send
each arrow out of A to an arrow still starting at A. Neither w nor
C occurs among its recipients in the first row. We therefore need
a fourth vertex, but we can choose between B and (c,b).

Keeping the Son’s match instead of the Father’s takes away that
choice. We must keep B, and only A points to B. In either case
four vertices suffice. We keep A → B and w → C, fold (c,b) onto B
and (b,c) onto C, and send the three isolated vertices to A.

## Why four can have two explanations

Each row forms an outward star, a root pointing to its leaves.
The same reasoning works for any finite disjoint union of such stars
and isolated vertices with at least one edge and no other relations.
A named leaf forces its only parent, while a fixed root needs at least
one leaf even if none is named. Each star containing a name therefore
costs its root plus the larger of one and the number of named leaves.
Each named isolate costs one vertex. If no star contains a name, we
still need two vertices beyond the named isolates for one edge.

These costs add because the stars are disjoint, and they suffice.
Each remaining leaf of a retained star can fold onto a retained sibling.
All stars without names can fold onto one retained edge, choosing
an edge first if necessary. Unnamed isolates can go anywhere.

The [earlier alignment comparison](../patterns/README.md#change-one-assumption-at-a-time)
keeps all three names. Here each row lists the chain positions matched
to fork a, b, c in order. Each column selects which matches must stay
fixed, from none (∅) to all three (abc). The entries give the computed
minimum numbers of vertices for immediate arrows.

| Alignment | ∅ | a | b | c | ab | ac | bc | abc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| abc | 2 | 2 | 2 | 2 | 2 | 4 | 4 | 4 |
| acb | 2 | 2 | 2 | 2 | 4 | 2 | 4 | 4 |
| bac | 2 | 2 | 3 | 2 | 3 | 2 | 3 | 3 |
| bca | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 3 |
| cab | 2 | 3 | 3 | 2 | 4 | 3 | 3 | 4 |
| cba | 2 | 3 | 2 | 3 | 3 | 4 | 3 | 4 |

With all three names, abc and cab both require four vertices.
To see what those four preserve, release c. In abc the two remaining
names already form A → B, so the other star can fold onto that edge.
In cab they fix two isolates, (a,c) and (b,a). We still need an edge
beside them, so the count stays at four. Only in the first two rows
does a minimum of four require two arrows.

The positive binary relation `Apart` holds when two pairs differ in
**both** coordinates. If folds must also preserve this relation,
**all 48 minima are nine**. This is an instance of
[TwoEdges.normal-form](../../agda/Nine.agda#L124-L176).
Even without names, preserving apartness and the two arrows A → B
and w → C allows only the identity or an exchange of the fork leaves
throughout the product. Both are bijections, so no vertices can merge.

The extra vertices record distinctions we asked the comparison to
preserve. They add no persons to the creed. The Son’s place beside
the Father in worship still supplies neither a second source of
procession nor a signed denial of one.

## Offline check

The [companion test](../../tests/test_inquiry_preserving_forks.py)
runs the core search to exhaustion of proper folds for six alignments,
eight subsets, and both signatures. For E alone it also checks all
512 subsets of cells as possible fixed sets against all 512 candidate
images, testing whether each root can carry its leaves into the image.
For apartness it filters all 3⁹ coordinate colourings, then checks
all 144 ordered pairs of surviving colourings against the arrows.
Two maps survive. The general star argument is a paper proof.
Neither that argument nor the Python searches extend the Agda certificates.

```sh
python3.12 -B -m unittest tests.test_inquiry_preserving_forks
```
