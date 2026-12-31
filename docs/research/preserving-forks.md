# Which names force a fourth vertex?

In the [creed attributed to Constantinople I](../../sources/catalog.json#L79-L94),
the Spirit proceeds from the Father. The Son appears beside the Father
in the next phrase, where the subject is worship. The Son’s own
origin from the Father belongs to a separate clause.

Suppose we keep only the Spirit’s place fixed when comparing two
accounts of origins. In our example that suffices to preserve both
answers to “Who points to the Spirit?” Yet one arrow can then stand
for both generation and procession. To keep two arrows we must also
fix the place of **either Father or Son**.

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
order. Treating generation and procession alike as immediate arrows
gives a fork from Father (a) to Son (b) and Spirit (c). A hypothetical
chain runs from source (a) through articulation (b) to enactment (c).
Initially we match like letters. If we keep the Son’s name, every
shorter record must still pair him with articulation. Releasing the
name leaves the generation arrow intact in the fork.

Pooling the arrows would give c two named sources, a and b. To track
which account supplies each answer, the **product** pairs each fork
position with each chain position. An arrow requires an immediate
step in both. Only a points to c in the fork and only b in the chain,
so the sole arrow into C = (c,c) comes from w = (a,b).

The nine pairs form one sort of vertex. The selected names are
constants and the arrows form a binary relation E. The table shows
every arrow, leaving three pairs isolated.

| Source | Recipients |
| --- | --- |
| A = (a,a) | B = (b,b) and (c,b) |
| w = (a,b) | (b,c) and C = (c,c) |

Where does A point? Suppose the fork chooses c and the chain b.
Only (c,b) records those choices together. In general the
[product law](../../agda/Patterns.agda#L80-L93) pairs any two prescribed
assignments uniquely. Folding (c,b) onto B leaves A with a recipient,
but reading back the first coordinate now gives b. **A solution
survives even though the fork’s choice of c is lost.**

We seek a **retract** with as few vertices as possible. We keep all
arrows between retained vertices and fold the whole product onto
that smaller record. The fold must fix every retained vertex, respect
the chosen names and send arrows to arrows. Thus any assignment
satisfying a list of facts and equalities still satisfies them after
folding, and any solution in the smaller record already works in the
product. For these existential conjunctions the two records agree
on whether a solution exists.

## A fixed answer can survive in a smaller comparison

[WitnessImage.forced and releaseC](../../agda/Comparisons.agda#L165-L189)
settle [which names fix w](../laws/Patterns.md#check-the-fourth-witness).
Keeping C forces w because the arrow into C has nowhere else to start.
Yet with C alone both sources can fold onto w and every other vertex
onto C. If we release C, both rows can instead fold onto A → B,
moving w even while A and B stay fixed. Either way two vertices
suffice. A single vertex would need an arrow back to itself, and
there is no such loop.

Keeping the Father alongside the Spirit fixes A. Neither of A’s
possible recipients belongs to w → C, so we need a fourth vertex
even though we can choose which recipient to keep. Keeping the Son
alongside the Spirit forces B and hence A, the only source of an
arrow into B. In either case four suffice. We keep A → B and w → C,
fold each row’s other recipient onto B and C respectively and send
the three isolated vertices to A.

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
