# The geometry of agreement

Why does Cyril’s Twelfth Anathema ask for a confession both that the
Word suffered in the flesh and that he was crucified in the flesh?
For an editor concerned with what follows from the passage, the first
clause might seem dispensable. Crucifixion already entails suffering
under the rules used here. For a historian asking how Cyril’s argument
meets those of other witnesses, the cost of abbreviation is surprisingly
high.

**Removing the explicit attribution of suffering preserves every
document’s conclusions and destroys the only two loops of agreement
that survive a comparison of 2,080 pairs of assertions.** The two
loops turn out to trace the same path. The path brings three questions
about the Incarnation into contact. Who was born of Mary? What did the
Word assume? Who suffered?

## Three witnesses, three grounds

The [Greek catalog](../../sources/catalog.json) records the object of
the confession in [Cyril’s Anathema XII](../../sources/04-ephesus/case.json)
under `cyril-cross`.

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκί

The two participles attribute suffering and crucifixion to the same
subject, the Word of God. The repeated σαρκί supplies the respect in
which each is predicated. Casaubon represents each clause separately,
reading “in flesh” as “in his humanity”. The second clause then
supplies a second way of establishing the content of the first.

The distinction matters when we place the passage alongside
[Gregory’s Letter 101](../studies/12-gregory.md) and the
[anathemas of Constantinople II](../../sources/06-one-nature/case.json).
All three witnesses, as read here, affirm the human suffering of the
Word. Only two of the three pairs can establish it on common grounds.

| Witnesses | What survives when each gives up premises the other lacks? |
| --- | --- |
| Gregory and Cyril | Each supplies the attribution of suffering directly, on the reading of Gregory examined below. |
| Cyril and Constantinople II | Each supplies crucifixion in the flesh, from which suffering follows. |
| Gregory and Constantinople II | The two routes to suffering have no common premise sufficient for that conclusion. Both witnesses expressly grant the title *Theotokos*. |

```mermaid
graph TD
    C["Cyril · Anathema XII"]
    G["Gregory · Letter 101"]
    K["Constantinople II · 553"]
    C ---|"Suffering in the flesh"| G
    C ---|"Crucifixion in the flesh"| K
    G ---|"Mary is Theotokos"| K
```

The third side changes the question. Allow a group of witnesses to
agree on either the Passion or the Marian title, provided that one
argument suffices for the whole group. Each pair qualifies. The three
together do not, since they share neither an argument for suffering
nor a confession of the title. Calling Mary *Theotokos* plays no role
here as a premise from which to infer the Passion. It gives Gregory
and the council another ground on which to meet.

There is a second way home from the council to Gregory. Both grant
that the Word possessed a human mind. Replacing the title with that
claim leaves the three sides in place. The question now concerns
what the Word assumed, where the title concerned the identity of the
one born.

## Why the other nineteen witnesses cannot fill the triangle

A triangle might lack an interior of its own and still bound a patch
of smaller triangles through other witnesses. In this case a single
edge rules out every such filling. **Gregory and Cyril share their
edge with no third witness.** Only those two supply the attribution
of suffering directly, and Cyril’s excerpt supplies neither the
Marian title nor a human mind. No triangle for any of the three
assertions contains that edge.

Imagine adding the boundaries of any number of filled triangles,
cancelling edges that occur twice. The Gregory–Cyril edge occurs
zero times in every such sum and once in our loop. This proves that
the loop survives, even in the presence of all the other witnesses
and all three assertions. In cohomological language, assigning 1 to
that edge and 0 to every other edge gives a cocycle over
$\mathbf F_2$ whose value on the loop is 1.

The complete calculation gives a stronger result. The 22 fragments
establish 65 distinct signed assertions between them, counting an
affirmation and a denial separately. Each assertion on its own gives
a complex with zero first cohomology. Of the $\binom{65}{2}=2{,}080$
unordered pairs, exactly two have nonzero first cohomology. We write
$P$ for the Passion, $T$ for the Marian title and $M$ for the human mind.

| Assertions allowed | Dimension of $H^1$ over $\mathbf F_2$ | Gregory–Cyril–553 loop |
| --- | ---: | --- |
| $P$ or $T$ | 1 | Generates first homology |
| $P$ or $M$ | 1 | Generates first homology |
| $T$ or $M$ | 0 | Missing two sides |
| $P$, $T$ or $M$ | 1 | Generates first homology |

The last row is a separate computation. Both pairwise generators have
the same three edges under inclusion into the larger complex. The
edge argument shows that their common image is nonzero, and the rank
calculation shows that it accounts for all of first homology there.

## What the editor can change

**Abbreviating Cyril.** If the editor records only crucifixion from
XII, the rule `cross` still establishes suffering. Every individual
document keeps every signed conclusion, but Gregory and Cyril lose
their edge. Both loops disappear. The same loss occurs if the editor
retains the text in full but compares only verdicts. All three
witnesses now agree on suffering, so they fill the triangle themselves.
In one experiment a side disappears. In the other a face appears.

**Extending the excerpt.** [Cyril’s First Anathema](https://www.newadvent.org/fathers/3810.htm)
confesses the title *Theotokos*. What if the editor includes just that
grant alongside XII? Now Gregory, Cyril and the council share the title.
The first loop bounds a face, while the second still survives when the
available questions are suffering and the human mind. As soon as the
title is allowed as a third question, its new face fills the common
loop there too. Unlike the abbreviation, this experiment adds a
conclusion to Cyril’s record. It tests the scope of an excerpt without
attributing the title to the wording of XII.

**Reconsidering Gregory.** The catalog’s `gregory-passion` reads
παθητὸν σαρκί, ἀπαθῆ θεότητι. The adjectives contrast capacity for
suffering in flesh with impassibility in divinity. The
[registered reading](../../sources/12-gregory/case.json) goes further
in taking the letter to attribute an actual passion. Withholding that
attribution costs Gregory the conclusion itself and removes both loops.
The calculation locates a question for a reader of
[Letter 101](https://www.newadvent.org/fathers/3103a.htm). Which part of
the argument warrants moving from capacity to event? The topology
cannot settle that question or establish literary dependence.

## A census with every individual verdict held fixed

Exactly three direct grants can each be removed while preserving the
closure of their document. Besides Cyril’s attribution of suffering,
the two others are the Marian title in 553 and in the Catholic–Assyrian
declaration of 1994. Each of these last two witnesses can recover the
title from the Word’s human birth and divinity. Since the grants belong
to different witnesses, the eight choices below all preserve the
individual closures. Entries in the middle columns give dimensions
of first cohomology.

| Direct grants withheld | $P$ or $T$ | $P$ or $M$ | Other nonzero pairs | Total nonzero pairs |
| --- | ---: | ---: | ---: | ---: |
| None | 1 | 1 | 0 | 2 |
| 553 title | 1 | 1 | 4 | 6 |
| Cyril suffering | 0 | 0 | 0 | 0 |
| 553 title and Cyril suffering | 0 | 0 | 4 | 4 |
| 1994 title | 1 | 1 | 0 | 2 |
| Both titles | 0 | 1 | 0 | 1 |
| 1994 title and Cyril suffering | 0 | 0 | 0 | 0 |
| All three | 0 | 0 | 0 | 0 |

Withholding the direct title from 553 removes the edge from Gregory
to the council in the first picture. The loop survives by a detour
through 1994, which shares the direct title with Gregory and a proof
from birth and divinity with 553. Four further pairs now exhibit
loops. Each couples the title with one of a human mind, two natures,
the denial of one nature or the denial of three natures. Withholding
the direct title from 1994 as well cuts the detour.

## How the calculation works

For each witness $d$ let $D_d$ be its direct grants, and let $C$ be
deductive closure. A nonempty family belongs to the agreement complex
for $q$ precisely when

$$
\sigma\in K_q \quad\Longleftrightarrow\quad
q\in C\left(\bigcap_{d\in\sigma}D_d\right).
$$

A proof here means a sufficient set of common premises under the
shared rules. It may consist of a single direct assertion. Each
minimal sufficient set yields a simplex on its suppliers. Taking
their union gives $K_q$. The two-question experiment uses
$K_p\cup K_q$, where each face must have a common proof of at least
one question. The intersection $K_p\cap K_q$ requires both.

For the three questions at issue the maximal faces already give a
short description of the entire calculation. Braces enclose a filled
simplex together with all its faces.

| Assertion | Maximal families with a common proof |
| --- | --- |
| $P$ | {431}, {Gregory101, Cyril12}, {Cyril12, Leo28, 553} |
| $T$ | {431, 451}, {Gregory101, 553, 681, 1994} |
| $M$ | {382, 451, Gregory101, 553, 681} |

Because both individual first homology groups vanish, exactness of
the Mayer–Vietoris sequence gives

$$
H_1(K_p\cup K_q)\cong
\ker\left[H_0(K_p\cap K_q)\longrightarrow
H_0(K_p)\oplus H_0(K_q)\right].
$$

Each component of the intersection maps to the two components
containing it. For $P$ and $T$ the intersection consists of three
isolated vertices, Gregory, 553 and 431. The first two belong to the
same component on each side, so their columns coincide. The column
for 431 is independent. For $P$ and $M$ only Gregory and 553 occur,
again with identical columns. In either case there is exactly one
relation. The witnesses can travel between Gregory and 553 by a chain
of agreements on either question separately, yet no chain preserves
both agreements at once.

The [implementation](../../casaubon/agreement.py) also computes the
rank directly from all edges and triangles. Over the field of two
elements, the common dimension of first homology and cohomology is
$|E|-\operatorname{rank}\partial_1-\operatorname{rank}\partial_2$.
Adjoining the three-edge cycle to the triangle boundaries raises
their rank precisely when the cycle survives. An
[independent test](../../tests/test_agreement_topology.py) reconstructs
the faces by closing intersections of actual grants, then repeats
the calculation for every pair under all 32 combinations of the
five editorial choices.

```sh
python3.12 -B -m casaubon visualize topology -o cycles.html
python3.12 -B -m unittest tests.test_agreement_topology
```

The [offline atlas](../visualize.md#what-fills-the-triangle) separates
the pictured witnesses from the full count. An inventory of verdicts
would leave the first eight readings of the corpus indistinguishable.
A history of the grounds on which the witnesses agree would have to
tell them apart.
