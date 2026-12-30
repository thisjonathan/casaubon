# The geometry of agreement

In the twelfth of his formal condemnations, or anathemas, Cyril of
Alexandria asks readers to affirm that the [Word of God](../glossary/theology.md#the-word),
the Son, suffered in the flesh **and** was crucified in the flesh.
Why keep both clauses in a summary? If we accept that crucifixion
entails suffering, the second alone tells us that Christ suffered.
But a reader who affirms suffering without mentioning the cross
could have agreed with Cyril on the strength of the first clause alone.

Dividing the clauses between two witnesses would preserve both
premises but conceal their place in a single confession. To see what
depends on keeping them together, start with [three witnesses](#three-witnesses-three-grounds),
each a passage or group of passages. Count Cyril’s confession as one.

Draw a side when two witnesses can make the same argument for a
claim under discussion. Fill the triangle when one argument serves
all three. If Gregory of Nazianzus’s letter warrants saying that
Christ actually suffered as well as that he could suffer, Gregory
shares Cyril’s first premise. The Second Council of Constantinople
shares the second. Gregory and the council agree on Mary’s title,
yet no argument serves all three. If Gregory warrants only the
capacity, even his side with Cyril is missing.

Now [shorten Cyril](#what-the-editor-can-change) by omitting the first
clause. We lose the premise he shared with Gregory. Restore it and
[include what the council says about suffering](#what-did-the-council-itself-say).
All three now share that premise. Either edit removes the loop
without changing any witness’s conclusions.

Even an unchanged count can conceal a change of argument. Return to
the original excerpts and [follow the change of witnesses](#when-one-triangle-replaces-another)
as we compare the child’s birth, Christ’s human mind and his suffering.
Gregory and the council agree on the mind, so the same three sides
form a loop. Accepting agreement on suffering however reached fills
that triangle without erasing a single side. We still count one
independent loop, but it now runs through Cyril’s Second Letter and
the councils of Chalcedon and Constantinople.

The longer proofs explain [why the other witnesses cannot fill the gap](#why-the-other-nineteen-witnesses-cannot-fill-the-triangle),
[how a fourth witness could](#a-fourth-witness),
[what happens when we merge records](#when-the-rank-hides-a-change-of-argument) and
[how to check the count](#how-the-calculation-works).

## Three witnesses, three grounds

The [Greek catalog](../../sources/catalog.json) records the object of
the confession in [Cyril’s Anathema XII](../../sources/04-ephesus/case.json)
under `cyril-cross`.

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

The two participles attribute suffering and crucifixion to the same
subject, the Word of God. Both times we read σαρκί, “in flesh”, as
“in his humanity”. We enter two premises in one record. The further
step from crucifixion to suffering belongs to our [rules of
inference](../../casaubon/corpus.py). The wording alone cannot tell
us why Cyril included both clauses.

The distinction matters when we place the passage alongside
[Gregory’s Letter 101](../studies/12-gregory.md) and the
[anathemas of Constantinople II](../../sources/06-one-nature/case.json)
in 553. For the moment we take the letter to affirm the event and
use only the council’s statement about crucifixion to establish
suffering. Count even a single direct affirmation as an argument.
Which pairs can establish Christ’s suffering, traditionally called
the *Passion*, from what both supply?

| Witnesses | What survives when each gives up premises the other lacks? |
| --- | --- |
| Gregory and Cyril | Each supplies the attribution of suffering directly, on the reading of Gregory examined below. |
| Cyril and Constantinople II | Each supplies crucifixion in the flesh, from which suffering follows. |
| Gregory and Constantinople II | They reach the same conclusion about suffering by different routes. Both call Mary *Theotokos*, Mother of God. |

```mermaid
graph TD
    C["Cyril · Anathema XII"]
    G["Gregory · Letter 101"]
    K["Constantinople II · 553"]
    C ---|"Suffering in the flesh"| G
    C ---|"Crucifixion in the flesh"| K
    G ---|"Mary is Theotokos"| K
```

Cyril can agree with each of the other two about the Passion because
his confession contains both clauses. Gregory’s record lacks the
crucifixion premise, while our excerpt from the council leaves
suffering to be inferred. The last row therefore closes the circuit
only if we admit a second question. Calling Mary *Theotokos* tells
us whom she bore. It gives Gregory and the council a common premise
about the birth without explaining how either establishes the Passion.
Since XII supplies no such title, neither question gives all three a
common argument.

Gregory and the council also agree that the Word possessed a human
mind. Substituting this claim for the title closes the same circuit.
Both versions depend on whether we [shorten Cyril’s record](#what-the-editor-can-change)
or [read the council more fully](#what-did-the-council-itself-say).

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
[the Twelfth Anathema](../../sources/04-ephesus/README.md#god-suffered),
the rule `cross` still establishes suffering.
Gregory lacks that premise. His side with Cyril disappears in both
versions of the loop, although every affirmation and denial still
follows where it did before. Before trying to [fill the triangle
from the council’s own words](#what-did-the-council-itself-say),
consider two edits that change what an individual witness can establish.

**Extending the excerpt.** [Cyril’s First Anathema](https://www.newadvent.org/fathers/3810.htm)
confesses the title *Theotokos*. What if the editor includes just that
affirmation alongside XII? Now Gregory, Cyril and the council share
the title. Their agreement fills the triangle whenever the title is
among our questions. If we ask only about suffering and the human
mind, the loop survives. Unlike the abbreviation, this experiment adds a
conclusion to Cyril’s record. It tests the scope of an excerpt without
attributing the title to the wording of XII.

**Reconsidering Gregory.** The catalog’s `gregory-passion` reads
παθητὸν σαρκί, ἀπαθῆ θεότητι. The adjectives contrast capacity for
suffering as a human being with inability to suffer as God. The
[registered reading](../../sources/12-gregory/case.json) goes further
in taking the letter to attribute an actual passion. Withholding that
attribution costs Gregory the conclusion itself and removes both loops.
The calculation locates a question for a reader of
[Letter 101](https://www.newadvent.org/fathers/3103a.htm). Which part of
the argument warrants moving from capacity to event? The topology
cannot settle that question or establish literary dependence.

## What did the council itself say?

The [record for 553](../../sources/06-one-nature/case.json) draws
the crucifixion from Anathema 10. It already uses Anathemas 2–3 for
the Word’s human birth and his identity with the child, yet it passes
over a clause in [Anathema 3](https://www.papalencyclicals.net/councils/ecum05.htm)
itself. The council condemns the separation of the miracle worker
from the sufferer. It assigns the miracles and the sufferings to the
same subject, the incarnate Word. The [Greek wording, session 8, canon 3, quoted in note 97](https://malankaralibrary.com/ImageUpload/edb185d65b3a26d221b958413e5ead5e.pdf#page=92),
*τὰ πάθη, ἅπερ ἑκουσίως ὑπέμεινε σαρκί*, means “the sufferings
which he willingly endured in the flesh.”

There is a stronger textual case here for recording an event than
in Gregory’s adjective. The verb describes what the subject endured.
The interpretive step is to take the council’s repudiation of a
division of subjects as warrant for the attribution it presupposes.
For a study of the council’s teaching I would include it. The narrower
record answers the more limited question of what Anathema 10
contributes to the proof of suffering on its own.

The [atlas](../visualize.md) applies each edit separately to the
registered reading. The entries count independent loops over the
field of two elements.

| Direct record | Passion and title | Passion and mind | What happens to the three witnesses? |
| --- | ---: | ---: | --- |
| Registered | 1 | 1 | All sides present, interior empty |
| Withhold suffering from Cyril XII | 0 | 0 | The Gregory–Cyril side disappears |
| Add suffering from Anathema 3 at 553 | 0 | 0 | The three share the affirmation itself |

The two zeros in each column have opposite explanations. Shortening
Cyril leaves too little shared evidence to complete the circuit.
Including Anathema 3 gives all three witnesses the very affirmation
that previously joined only Gregory and Cyril. Every individual
conclusion survives both edits.

We could also fill the triangle simply by accepting agreement on
conclusions, since the council already reaches the same answer by
way of crucifixion. That change in what we count as agreement can
also create a side elsewhere. In [the comparison with Cyril’s Second
Letter](#when-one-triangle-replaces-another) the new side completes
another loop just as the old one fills.

## A fourth witness

John of Damascus asks whether the Mother of God bore two natures and
whether two natures hung on the cross. In [*Exposition of the Orthodox
Faith* IV.7](https://www.newadvent.org/fathers/33044.htm) his answer
turns on whom we name as the subject of birth and suffering. He
applies the title to Mary and says of the incarnate Word that he
“was crucified in the flesh, suffered in the flesh.” These three
claims suffice for an experiment in which the old records stay intact.

Each side of the original triangle now belongs to a smaller triangle
with John as its third vertex. John shares the assertion of suffering
with Gregory and Cyril, crucifixion with Cyril and the council, and
the title with the council and Gregory. Adding the boundaries of
these three faces cancels each new edge twice. What remains is the
old perimeter. The three original witnesses still lack a common
argument for either claim.

The question of Christ’s human mind tests the limits of this result.
[III.6](https://www.newadvent.org/fathers/33043.htm) discusses the
mind of Christ in the course of arguing that the Word took on the
whole of humanity. The chapter also closes by attributing suffering
to Christ in his human nature. Our trial records **both** claims
there. We keep just these five chapter-level attributions across
the two passages. Other claims in the chapters
lie outside this trial.

| Addition to the 22 fragments | Passion and title | Passion and mind |
| --- | ---: | ---: |
| None | 1 | 1 |
| IV.7 | 0 | 1 |
| IV.7 and III.6 separately | 0 | 1 |
| The two chapters as one witness | 0 | 0 |

The last two rows draw on identical evidence. III.6 supplies the
mind and IV.7 the crucifixion, while both supply suffering. Counting
John as one witness brings all three together. It tells us what we
can cite across the chapters without attributing the argument of
III.6 to IV.7.

### When the marked edge belongs to a triangle

Even on the question of the mind, IV.7 defeats our first proof.
The triangle on Gregory, Cyril and John now contains the marked
Gregory–Cyril edge. Yet the loop survives. Mark **Gregory–John**
as well. On suffering and mind the only triangle containing either
mark contains both, since the only argument Gregory shares with
IV.7 on these questions is the direct attribution of suffering.
Every triangle therefore has even parity, while the old perimeter
still crosses just one mark. Cancelling edges in pairs preserves
parity, so no collection of triangles can fill that perimeter.

Changing the second question back to the title leaves exactly as
many triangles, fifteen in each comparison. What changes is where
they meet the marks. Gregory and John now share the title with
each of 553, 681 and 1994. Each of those three triangles contains
just the second mark. A failed certificate alone would leave us
where we began with the mind. Here the three faces through John
described above supply the positive proof of a filling.

This gives a criterion for **any one additional witness** under the
registered readings and rules. The three faces through that witness
suffice if it grants suffering, crucifixion and the chosen third
claim directly. To see why each grant is necessary, keep the mark
on Gregory–Cyril. Without direct suffering it still lies in no
triangle. If the witness grants suffering but lacks crucifixion,
mark its edge to Cyril as well. Of Cyril’s two premises only
suffering is then shared. If instead the witness lacks the chosen
third grant, mark its edge to Gregory, as we did for IV.7. Even a
proof of the title from birth and divinity would be of no help,
since [Gregory’s record](../../sources/12-gregory/case.json) supplies
neither premise. In either case the two marks occur together in
one triangle and nowhere else among the triangles.

The [replay](../../tests/test_warrant_unfilled.py) checks the marks
against every triangle, including faces of larger groups. The
[independent calculation](../../tests/test_agreement_topology.py)
tests all 512 subsets of the nine premises in minimal proofs of
the three conclusions. Requiring three grants leaves six free
choices, accounting for the 64 subsets per pair that allow a filling.

The step that lets us use the second mark for IV.7 is editorial. We count only
what the selected passage supplies, without carrying the mind
claim over from III.6. An explicit attribution of a human mind
in IV.7 would warrant reconsidering that choice. The trial uses
the [local chapter mappings](../../tests/test_presentations.py)
and the excerpts above. The linked editions were not consulted.

### Must a fourth witness say that the Word suffered?

Cyril’s Second Letter, accepted at Ephesus in 431, gives us a reason
to hesitate. In [our reading](../../sources/04-ephesus/case.json),
Mary’s child suffered in his humanity, and that child is the Word.
The editor can therefore attribute suffering to the Word without
finding the two clauses of Anathema XII in the letter. How far could
a fourth witness take us by this route?

Keep all 22 records and ask about the child’s human birth from Mary
(B), the Word’s human mind (M) and his suffering in the flesh (P).
On **grounds**, Gregory and XII share P directly, XII and 553 share
the Word’s crucifixion in the flesh (K), and 553 and Gregory share M.
Adding birth to the comparison changes nothing at either end of the
marked Gregory–XII edge, since neither excerpt supplies B. The proof
above therefore still requires all three direct grants MPK.

On **verdicts**, where each witness may reach the conclusion by its
own argument, the [other perimeter](#when-one-triangle-replaces-another)
runs from 431 to Chalcedon (451) by birth, from 451 to 553 by mind
and back to 431 by suffering. The same proof works with a different
mark. Only 431 and 451 supply B, so without B in the new record
their edge lies in no triangle. With B but without M, mark also
the new witness’s edge to 451. Birth is all they share among these
questions. The two marks occur together in the birth triangle and
in no other triangle. If P is missing from the conclusions, use the
edge to 431 instead. Conversely, a witness reaching all three
conclusions supplies a triangle on each side, and the three new
edges cancel in pairs.

Neither B nor M follows from other premises here. For P the
[editor’s rules](../../casaubon/corpus.py#L70-L73) allow either K
by `cross` or the identity of child and Word (I) together with the
child’s human suffering (S) by `passion`. Alongside direct P these
exhaust the possibilities. Thus **BMP, BMK and BMIS** are exactly
the minimal additions that fill the verdict loop. Deleting either
I or S defeats the longer argument, even though a different witness
can do the work with only three grants.

The [calculation](../../tests/test_warrant_grounds_9.py) follows
each named perimeter through the whole collection. Each row after
the first adds one hypothetical record.

| Direct grants | Verdicts on 431–451–553 | Grounds on Gregory–XII–553 |
| --- | --- | --- |
| None | Survives | Survives |
| BM | Survives | Survives |
| BMP | Fills | Survives |
| BMK | Fills | Survives |
| BMIS | Fills | Survives |
| MPK | Survives | Fills |
| BMPK | Fills | Fills |

BM reaches every corner of the verdict triangle. Its agreement with
431 on birth and with 553 on mind still gives it no part in their
agreement on suffering. BMK supplies that missing conclusion. Compare
it with BMPK, which has exactly the same consequences on **every**
question. Of these two, only BMPK can join Gregory and XII on the
strength of P itself. This is the
[failure of safe comparison](theory.md#when-is-a-particular-comparison-safe)
for `cross` at Gregory. The marked edge tells us why the loss of that
one common proof matters even when we allow fillings through every
other witness.

The [rational soul in Cyril’s Second Letter](#what-would-we-have-to-read-differently)
puts the starting point in doubt. The participle in *ἐμψυχωμένην ψυχῇ
λογικῇ* describes the flesh. If the union warrants attributing its
intellect to the Word, as a reader might infer by analogy with the
[gloss on Chalcedon’s final confession](../../sources/05-chalcedon/README.md#L10),
431 itself supplies M alongside B, I and S. Then all three witnesses
already agree on the mind and the verdict triangle fills without any
addition. Withholding that step leaves the letter’s argument for
suffering intact. Deciding between the readings requires comparing
how each passage connects the rational soul to the Son. The local
phrase and gloss leave that judgment open.

## A census with every individual verdict held fixed

Can we reproduce the difference between BMK and BMPK by shortening
the existing records? Exactly three direct grants can each be removed
while preserving the closure of their document. Besides Cyril’s attribution of suffering,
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

## Which proofs travel together?

A witness can carry more than one proof. Cyril’s two clauses give
an example. Instead of drawing one point per witness, draw one per
sufficient argument, and fill a face when a single witness carries all
the arguments on it. Then Cyril himself supplies the edge between
the direct and inferred routes to suffering.

More precisely, let $\mathcal M_q$ consist of the inclusion-minimal
sets of direct grants sufficient for the signed assertion $q$. For a
selection $Q$ of questions form the incidence relation

$$
d\mathrel{R}(q,S)\quad\Longleftrightarrow\quad
q\in Q,\quad S\in\mathcal M_q,\quad S\subseteq D_d.
$$

The label matters even when two questions have identical supports.
On the document side, the families with a common neighbour form
$\bigcup_{q\in Q}K_q$. On the support side, families with a common
neighbour are the proofs a witness can supply together. Unused
columns supply no vertices. These are the two **Dowker complexes**
of the same relation. Their realizations are homotopy equivalent.
For nested relations the equivalences respect inclusion up to
homotopy, as shown by [Chowdhury and Mémoli, Theorem 3](https://samirchowdhury.github.io/assets/2018-dowker.pdf#page=6).
A change of documentary unit can change the vertex set itself, so
comparisons across scales require a separate argument.

There is a smaller drawing still. Retain one support per maximal
supplier family and repeat the construction. This leaves every
document face unchanged. The new support complex is the **nerve**
of those maximal families. It has a face whenever those families
share a witness. The [atlas](../visualize.md#what-fills-the-triangle)
keeps the full list of labelled supports alongside this reduced view.
For example, the title proof from the Word’s birth and divinity has
two suppliers, 553 and 1994. Both also grant the title directly.

### A certificate for the shape of the loop

For the union of all three questions the five letters in the diagram
stand for these maximal families.

| Family | Sufficient argument | Documents |
| --- | --- | --- |
| A | The child’s birth, his identity with the Word and the Word’s divinity establish the title | 431, 451 |
| B | Direct attribution of suffering | Gregory, Cyril XII |
| C | Crucifixion establishes suffering | Cyril XII, Leo, 553 |
| D | Direct Marian title | Gregory, 553, 681, 1994 |
| E | Direct affirmation of a human mind | Gregory, 382, 451, 553, 681 |

For $P$ with $T$ the nerve has an isolated A and the three edges
BC, BD and CD. The witnesses to these edges are Cyril, Gregory and
553 respectively. No document belongs to all three families. For
$P$ with $M$ the mind family replaces D and the isolated point is
the singleton 431, which supplies a proof of suffering through the
identity of the child. In each case we obtain a circle and one
isolated point.

For $P,T,M$ together, the maximal faces are AE, BC, BDE and CDE.
For instance, Gregory carries all three arguments in BDE, and 451
supplies the link AE. We can remove A with AE, BD with BDE, CD with
CDE, then D with DE. At every step the smaller face has exactly one
proper coface. Each removal is an elementary collapse, leaving the
three sides BC, BE and CE of a circle.

This gives the homotopy types $S^1\sqcup\lbrace\ast\rbrace$ for each exceptional
pair and $S^1$ for the triple. In particular these spaces have no
higher homology or integral torsion. The conclusion uses the incidence
relation and the collapses. The first Betti number alone could never
establish it. The [test](../../tests/test_presentations.py) reconstructs
the co-occurrences and replays every proposed collapse.

## What counts as one witness?

An editor who abbreviates XII drops a premise. An editor who
divides XII between its two clauses keeps both premises but changes
what a reader can cite together. To isolate this second choice, hold
the combined stock of direct grants fixed within each comparison.
In particular, both trials with Anathema I include its affirmation
of the title. The last three columns count independent cycles over
$\mathbf F_2$.

| Unit chosen for Cyril | Witnesses | $P,T$ | $P,M$ | $P,T,M$ |
| --- | ---: | ---: | ---: | ---: |
| Each clause of XII separately | 23 | 0 | 0 | 0 |
| XII intact, the registered reading | 22 | 1 | 1 | 1 |
| Title from I and intact XII as two witnesses | 23 | 1 | 1 | 1 |
| Title from I attached to XII | 22 | 0 | 1 | 0 |
| Second letter (431) and XII as one witness | 21 | 1 | 1 | 2 |

In the first row Gregory still agrees with one clause and the
council with the other. What breaks the circuit is the loss of a
single witness to both arguments B and C. Abbreviation would have
cost Gregory his agreement with XII altogether.

Where joining the clauses restores a loop, attaching I to XII fills
it whenever the title counts. The third and fourth rows differ only
in whether one witness can supply the title alongside both arguments
for suffering. The comparison of suffering and mind cannot detect
the move.

Why then does joining the Second Letter to XII produce a *second*
loop when we ask all three questions? Both passages already establish
the Passion. The [supplier theorem](theory.md#one-theorem-about-all-selections)
ensures that pooling registered documents adds no signed conclusion
beyond those available separately. It leaves open which proofs a
reader can now cite together and who else already connects them.

### Which loops survive a merger?

A merger replaces two witnesses with one. To follow the arguments
that survive it, draw a point for each proof. We can then use the
same Mayer–Vietoris sequence as in the calculation for two questions
below, allowing the old complex to have loops of its own.

Fix the questions, the vocabulary of direct grants and the accepted
rules. Write $R(D)$ for all labelled minimal supports $(q,S)$ with
$S\subseteq D$. In the **full dual** $K$ each witness contributes
the simplex on its row $R(D)$. Keeping the labels lets us follow a
proof even when its supplier family ceases to be maximal. Indices in
two independently reduced nerves need not identify the same proof.

Suppose the editor replaces grants $X,Y$ by one record $X\cup Y$.
Put $U=R(X\cup Y)$. Both old rows lie in $U$, so every old face
remains and the new complex is exactly $K'=K\cup\Delta U$. The
intersection $L=K\cap\Delta U$ consists of all old faces whose
vertices lie in $U$. It includes any such faces supplied by **other**
witnesses. If $U$ is empty nothing changes.

Over $\mathbf F_2$, let $i$ denote inclusion of $L$ in $K$ and $j$
inclusion of $K$ in $K'$. Since a nonempty simplex is contractible,
reduced Mayer–Vietoris gives the exact segment

$$
H_1(L)\xrightarrow{i_{\ast}} H_1(K)\xrightarrow{j_{\ast}} H_1(K')
\longrightarrow \widetilde H_0(L)\xrightarrow{i_{\ast}}\widetilde H_0(K).
$$

Thus **an old class dies exactly when it has a representative in
the intersection**. A cycle there that already bounds in $K$ costs
nothing. The new classes modulo surviving ones form the kernel of
the last arrow. If $L$ has $c$ components meeting $b$ components
of $K$, this gives $c-b$ independent additions. Within each old
component reached, one can connect a chosen component of $L$ to
each of the others by an old path and return across the new simplex.
The endpoint pairs form a basis of that kernel. An empty intersection
contributes zero. In particular,

$$
\beta_1(K')-\beta_1(K)=c-b-
\mathrm{rank}\bigl(H_1(L)\to H_1(K)\bigr).
$$

There is a sharper conclusion when **every pooled proof was available
on at least one side**, meaning $U=R(X)\cup R(Y)$. Two simplices
then cover the vertices of $L$. An empty row leaves the complex
unchanged. For two nonempty rows, an overlap or an old edge joining
them makes $L$ connected, so only losses are possible. In the
remaining case $L$ is exactly two disjoint simplices, so no old
class dies. **One loop appears precisely when an old path in $K$
connects those separated rows.** If they lie in different components
the merger merely joins them. Whenever the pool adds no support to
the union of the rows, an unchanged first Betti number therefore
guarantees an isomorphism on first homology.

### The route through Chalcedon

For the [Second Letter](../../sources/04-ephesus/README.md) the
catalog’s [indexed closing passage](../../sources/catalog.json#L96-L109)
concerns the denial that Mary gives divinity its origin. The argument
for the title comes from the fuller local mapping of “Cyril II, union
and birth”. The child’s identity with the Word transfers the birth
to the Word by `birth`, and `title` uses his divinity to give A.
The same identity joins the child’s human suffering in “Cyril II,
suffering” to give a proof of the Passion by `passion`. Call this
last support F. Only 431 supplies it. When the title is in play,
its supplier family lies inside A’s and drops out of the reduced
drawing.

For all three questions XII carries BC and 431 carries AF. Checking
all $2^{11}$ subsets of their combined direct grants gives just those
four minimal arguments. Neither passage supplies E. The remaining
title route, from the Word’s human birth and divinity, requires the
birth as a **direct** grant to count as that support. In 431 the
birth of the Word is already an inference. Treating it as a premise
would erase the distinction between that route and A.

No old witness carries an argument from BC together with one from
AF. By the sharper result above, we need only look for an old path
between the two rows. With the Passion and the title, AF is a
separate component. With the Passion and the mind, A drops out and
F stands alone. Each merger joins components and preserves the loop.

Allow both the title and the mind and a path opens. The
[final confession at Chalcedon](../../sources/05-chalcedon/case.json)
joins the argument for the title from the child’s birth to the
affirmation of a human mind, giving AE. The [record for 553](../../sources/06-one-nature/case.json)
joins that affirmation in Anathemas 4–5 to the crucifixion in
Anathema 10, giving EC. **The mind enters the comparison through
451 and 553.** Neither passage of Cyril needs to supply it. Their
merger closes A–E–C across CA, adding a loop independent of B–C–E.

In the reduced nerve the maximal faces are now ABC, AE, BDE and
CDE. Collapse AB with ABC, then repeat the earlier collapses of BD
with BDE, CD with CDE and D with DE. The remaining edges AC, AE,
BC, BE and CE trace two unfilled triangles sharing CE. The full
dual tells us which triangle the merger added.

Attaching the trial title from I to XII instead fills BCD whenever
the title counts. Its three edges come from XII, Gregory and 553.
Only XII carries BC and its row ends there, so the earlier edge
argument shows that BCD survives until the merger. With all three
questions in play, BCD and BCE represent the same class because
their difference is the sum of the boundaries of BDE and CDE.
With suffering and mind alone the title row is empty. None of these
groupings establishes what Cyril argued in a single passage.

### When the rank hides a change of argument

Could one merger both fill BCD and create ACE? By the merger
criterion this requires a proof neither party could supply alone.
In the [distributed birth argument](../studies/10-premises.md) the
speakers need each other to establish the Marian title. Suppose one
already grants the title but still needs the other to explain it
from the birth.

Add two hypothetical speakers to the 22 records. One grants the
Word’s human suffering and the child’s human birth. The other grants
the Word’s crucifixion in humanity, the identity of child and Word,
the Word’s divinity and the title itself. Their rows B and CD add
no faces on our three questions. Pooling lets the second speaker’s
identification of child and Word apply to the birth supplied by the
first. Together they gain A, a proof already available to 431 and
451 but new to both speakers.

The pooled row ABCD meets the old complex in the perimeter BCD and
the isolated point A. Filling the simplex kills BCD while the path through E
again closes across CA. The rank stays at one, yet the map on first homology is zero.
The new class is represented by ACE. Simply uniting the lists of
proofs would have predicted only the loss of BCD. The attachment
formula captures both changes because it uses the proofs of the
pooled premises.

## When one triangle replaces another

The same exchange of classes occurs among the 22 original records
without a merger. Keep Cyril’s two clauses intact and infer suffering
at 553 from crucifixion. Ask about the child’s human birth in place
of Mary’s title, retaining suffering and the human mind. On common
grounds the [original loop](#three-witnesses-three-grounds) survives
by the same edge argument, since XII supplies neither a human mind
nor the child’s birth. Accepting agreement on the Passion however
reached fills that triangle. The one remaining loop turns on what
a different passage by Cyril shares with each of two councils.

| Witnesses | Shared conclusion |
| --- | --- |
| Cyril’s Second Letter (431) and Chalcedon (451) | The child was born of Mary in his humanity. |
| Chalcedon and Constantinople II (553) | The Word has a human mind. |
| Constantinople II and the Second Letter | The Word suffered in his humanity. |

The last side closes the new loop. In the [mapping of the Second
Letter](../../sources/04-ephesus/case.json), the child’s suffering
and his identity with the Word together warrant the attribution to
the Word by the rule `passion`. [Anathema 10](../../sources/06-one-nature/case.json)
supplies crucifixion instead, so the council reaches the same conclusion
by `cross`. Our decision to accept a common conclusion reached by
different arguments admits the edge 431–553. Neither witness thereby
endorses the other’s argument.

To see why the new loop survives, look at the first row. Of the
three claims, 431 and [Chalcedon’s final confession](../../sources/05-chalcedon/case.json)
share only the **child’s** human birth. No third record affirms it,
so no triangle contains that edge. Anathemas 2–3 at 553 might seem
to supply the missing evidence. They give us the birth of the Word
and his identity with the child. To infer the child’s birth we would
have to run the editorial rule backwards.

For each triple of the 65 reachable signed claims we take the union
of its three complexes, first for common grounds $G$ and then for
common verdicts $V$. Every common proof gives a shared verdict. The
rank of the map on first homology induced by this inclusion counts
the independent classes that survive. Over the field of two elements
the [census](../../tests/test_agreement_topology.py) gives the following
distribution across 43,680 triples.

| First Betti number of G | First Betti number of V | Rank of the map | Triples |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 43,266 |
| 1 | 1 | 1 | 246 |
| 1 | 0 | 0 | 144 |
| 0 | 1 | 0 | 23 |
| 1 | 1 | 0 | 1 |

The second and last rows agree in both counts. In 246 cases the old
loop still generates the new group. Only for birth, mind and suffering
does its image vanish while a different loop takes its place. The
[comparison argument](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains how a common conclusion can outlive its grounds. To follow a
whole loop we also need to know which boundaries the comparison adds.

Write $Z_G$ for the cycles on the old edges and $B_G,B_V$ for the
spans of the triangle boundaries. A cycle dies precisely when it
belongs to $B_V$, so the kernel is $(Z_G\cap B_V)/B_G$. The census
projects $B_V$ onto the edges outside $G$. Its projection kernel is
$Z_G\cap B_V$, since any boundary confined to old edges is already
an old cycle. Subtracting that dimension from $\dim Z_G$ gives the
image rank. This argument applies to any inclusion, including the
merger above when we keep the support labels fixed.

The [inclusion calculation](../../casaubon/agreement.py) also recovers
representatives. Given the two lists of facets, `inclusion(G, V)`
first checks that every old facet lies in a new one. Even a triangle
with all three sides present can fail this test if its interior is
missing. Starting with a basis of old boundaries, we reduce the
remaining triangle boundaries by cancelling outside edges first.
In the resulting basis any sum using an outside pivot retains the
largest such pivot. The columns confined to old edges therefore span
the projection kernel, and those added after the old basis represent
independent losses modulo $B_G$. Subtracting their number from the
old Betti number yields `rank`. Each entry in `kernel` pairs a `cycle`
with its `filling`, the triangles used in those cancellations.

To recover the surviving arguments, `inclusion_basis(G, V)` keeps
both fields and adds `image`, a list of cycles given by their sorted
source edges. Clear the old pivot edges from any source cycle by adding
the corresponding boundary columns, largest pivot first. This preserves
its class in the target. The remainder is unique because every nonzero
sum of those columns contains its largest pivot. Thus the cycles on
the remaining edges represent the image exactly once. Reducing their
edge boundaries on vertices gives a basis of cycles. Each dependency
introduces a distinct last edge, and eliminating such edges from any
cycle leaves only independent columns, hence the zero chain.

For the historical loss the filling is just the face
{553, Cyril12, Gregory101}. The [independent check](../../tests/test_warrant_triangle_map.py)
applies the construction illustrated by John to a bare three-sided
loop. Joining a fourth vertex to all three sides fills the loop by
the same cancellation of spokes. Joining it to only one vertex leaves
the class intact. Looking for the original face alone would miss
the difference.

### Does the triangle fill if we keep the proofs distinct?

Cyril XII supplies both the direct attribution of suffering (B) and
the premise for our inference from crucifixion (C). If we replace both by a single
point for the Passion, the edge between them disappears. The other
two sides of BCE then trace the same edge twice and cancel over
$\mathbf F_2$. Can we exhibit a filling that still has all three sides?

Keep one vertex for each pair of conclusion and minimal premises
realised by a witness. Alongside B and C we have F, the Second
Letter’s argument from the child’s suffering and identity with the
Word, E for a human mind and H for the child’s human birth. For
each conclusion take the union of its supplier sets and assign that
union to each of its vertices. A witness that reaches the Passion now appears at
all three copies B, C and F, whichever argument it used. This
enlarges the incidence relation while leaving the individual
readings intact. On documents the new faces express agreement on
a verdict, so the [nested Dowker theorem](#which-proofs-travel-together)
gives the same inclusion ranks on the two sides.

On grounds the maximal faces are BC, BE, CE, EH and FH. The last
edge would be lost from the reduced drawing because the sole
supplier of F also supplies H. On verdicts the maximal faces become
BCEF, BCFH and EH. Gregory, for instance, reaches the Passion
directly and supplies a human mind, so BCE now bounds a single
triangle inside BCEF. Yet EH still lies in no triangle. The Second
Letter now joins H to B, completing the new rim HEB, and its edge
EH rules out any filling. This accounts for both dimensions being
one while the image has dimension zero.

The [labelled comparison](../../casaubon/agreement.py) `dowker_comparison`
keeps those pairs even in its cycles and fillings. To see why the
conclusion belongs in the pair, [ask also about crucifixion](../../tests/test_warrant_grounds_11.py).
Its direct proof uses exactly the premise of C. On verdicts H joins
C because the Second Letter reaches the Passion by F. H never joins
the direct proof of crucifixion, since neither 431 nor 451 supplies
that event in the selected passages. Erasing the conclusion would
make the edge HC look like evidence that a single passage supplies
both birth and crucifixion. A reading that found crucifixion explicitly in
either passage would change this test.

### How much of 553 belongs in one witness?

Anathema 10 gives Cyril XII a partner on crucifixion. Yet the
agreement with Gregory about the human mind comes from Anathemas
4–5. How much of the triangle could a reader recover by citing each
passage separately? Keep the Second Letter, Chalcedon, Gregory and
XII fixed, and treat the six groups in the [mapping of 553](../../sources/06-one-nature/case.json)
as separate witnesses. They cover Anathemas 1, 2–3, 4–5, 6, 7–8
and 10 respectively.

The [merger argument](#which-loops-survive-a-merger) gives an answer
for any grouping of these passages. On the side of labelled proofs
the four fixed witnesses give a path
F–H–E–B–C. The Second Letter joins its argument for suffering to
birth, Chalcedon joins birth to mind, Gregory joins mind to direct
suffering, and XII joins direct suffering to crucifixion. The
separate council passages add no edge. Reading the groups from
4–5 through 10 together supplies EC, closing the circuit E–B–C–E.
Only 4–5 and 10 need to travel together for this to happen.

Now grant the suffering described in [Anathema 3](#what-did-the-council-itself-say)
directly in the group 2–3. While that group stands apart, it adds
only another supplier of B. Joining it to either end of EC alone
would repeat an edge already supplied by Gregory or XII. Joining
it to both supplies the entire face EBC. Thus the grounds loop
exists exactly when 4–5 and 10 belong together and, on this fuller
reading, 2–3 remains outside their block. A reader seeking the
council’s teaching as a whole has good reason to include the
sufferings the council attributes to the same subject as the
miracles. That choice removes the loop even with XII intact.

We can see exactly what the last merger does by following the
[circuit of witnesses](../../tests/test_warrant_grounds_7.py) from
Gregory to XII, on to the block from 4–5 through 10, and back to
Gregory. Adding 2–3 to the block preserves all three sides on either
reading. In the registered record, mark just the side joining XII
to the enlarged block. Only those two witnesses supply crucifixion,
their sole common ground for the three questions. No triangle of
common grounds can therefore touch that side. The circuit crosses
the mark once, whereas any sum of triangle boundaries crosses it
an even number of times. On the fuller reading Gregory, XII and
the enlarged block all supply suffering directly. Their single
triangle now fills the very circuit we traced.

Even on the narrower reading all three reach the verdict that the
Word suffered, so passing to verdicts fills this circuit too. The
rank of one on verdicts at both mergers comes from a different
circuit. Gregory can take the council’s place in the triangle with
431 and 451, and the birth edge 431–451 still has no third supplier.
For this smaller drawing we identify F, B and C as one verdict,
leaving just the three sides between suffering, birth and mind.
The [full comparison](#does-the-triangle-fill-if-we-keep-the-proofs-distinct)
keeps all three copies when tracing the filling.

Why should following documents give the same ranks as following
proofs? Whenever each old row is contained in its image row, keep
both sets of witnesses temporarily, with distinct names. Adding
the new rows gives an inclusion to which the [Dowker comparison](#which-proofs-travel-together)
applies. On proofs this already gives the final complex, since the
old rows add no faces beyond their images. On documents we can
retract the enlarged complex onto the new witnesses by sending each
old witness to its image. Each face and its image together still
share a proof, so straight-line interpolation within that simplex
gives a homotopy to the identity. The retraction therefore preserves
image rank, and its restriction to the old witnesses is the merger.
The same argument works with verdicts as labels.

For a direct check, [`map_rank(source, target, vertex_map)`](../../casaubon/agreement.py)
requires the image of every source facet to lie in a target facet.
On binary chains an edge whose endpoints coincide goes to zero and
repeated image edges cancel. A triangle boundary therefore maps to
a triangle boundary or zero. Adding the images of a source cycle
basis to the target boundary columns increases their rank by exactly
the dimension of the image on first homology.

To follow one argument, `map_cycle(source, target, vertex_map, vertices)`
takes the vertices of a simple source circuit once in cyclic order.
Its image can be more complicated. Map six successive vertices to
$x,y,z,x,u,v$. Filling $xyz$ accounts for a cycle on the image edges,
but leaves the loop through $u,v$ unexplained. The same boundary
criterion used for inclusions applies to the **whole** pushed chain.
Reduce it against the target triangle boundaries, keeping track of
the triangles added. A zero remainder gives a filling, here the two
faces together once $xuv$ is available. Otherwise mark the leading
free edge of the remainder and no other free edge. Assign marks to
pivot edges in increasing order so each reduced boundary has even
parity. Its other edges are smaller, so each choice is forced. The
marks then pair evenly with every boundary and oddly with the
original image. A circuit that cancels completely already has the
empty filling. A missing source side instead gives `absent`.

### Which agreements connect birth to mind?

Gregory and 553 can travel by way of Cyril XII from one argument
for suffering to another. Yet at both ends of that path the claim
that takes us back is the same, the affirmation of a human mind.
To carry a loop over to the verdicts we need a path of agreements
about suffering that connects an affirmation of the mind at one end
to an affirmation of the child’s birth at the other.

The [component calculation](#how-the-calculation-works) explains this
test. Write $X$ for the complex of common grounds for suffering and
$Y,Z$ for those of mind and birth. Suppose $H_1(X)=0$ over $\mathbf F_2$
and $Y,Z$ are simplices. Require the three vertex sets to meet in
pairs with no vertex common to all three. Passing to verdicts then
replaces $X$ by the full simplex on its vertices and leaves $Y,Z$
alone. The union $Y\cup Z$ is contractible since any vertex they
share is a cone point.

Call each component of $X\cap(Y\cup Z)$ a contact. It lies wholly
on one side, $Y$ or $Z$, since no vertex of $X$ belongs to both.
By Mayer–Vietoris a class on grounds amounts to a selection of
contacts with even parity in each component of $X$. This already
ensures even parity in the connected union $Y\cup Z$. Thus a
component with $m>0$ contacts contributes $m-1$ independent pairs,
obtained by pairing one fixed contact with each of the others.

On verdicts there are exactly two contacts, one simplex on each
side, and their pair generates the sole class. By naturality of
the same sequence, inclusion sends each old contact to its side.
Pairs on the same side cancel. **A class survives precisely when
its selection has odd parity on each side.** In particular the map
has rank one exactly when some component of $X$ meets both sides.
The [function](../../casaubon/agreement.py) `component_map(X, Y, Z)`
checks these hypotheses on three facet families and records each
contact’s vertices, zero-based component index in $X$ and side.
Its `by_component` rows collect the contacts on each side for each
component of $X$, keeping a contact with several vertices together.

The rows also show why counting repeated contacts on the same side
can underestimate the kernel. In each nonempty row pair the first contact on
each occupied side with the others on that side. If both sides occur,
join their first contacts as well. These pairs form a tree on the
contacts of the row, hence a basis for its even selections. All the
crossings between sides map to **the same** verdict class. If there
are $r>0$ rows with crossings, adding the first crossing to each of
the other $r-1$ gives the remaining independent kernel generators.
If no row meets both sides, the verdict class has no preimage.

What if the arguments for suffering already form a loop before we
ask about mind or birth? The contacts still decide whether a class
crosses from mind to birth, but they can miss a loss within suffering
itself. The [merger argument](#which-loops-survive-a-merger) applies
again because $W=Y\cup Z$ is contractible. Put $L=X\cap W$ and let
$E$ be the space of contact selections even in each component of $X$.
The same exact sequence now gives

$$
0\longrightarrow H_1(X)/\operatorname{im}(H_1(L)\to H_1(X))
\longrightarrow H_1(X\cup W)\longrightarrow E\longrightarrow 0.
$$

Every even selection therefore lifts to a class on grounds. Two
lifts differ by a class from $X$, which bounds in the full simplex
on the vertices of $X$. Hence the crossing test gives the image
rank for **any** $X$ under the same intersection hypotheses. The
dimension of the left term adds equally to the source and the kernel.
The optional call `component_map(X, Y, Z, allow_internal=True)` reports
this contribution as `internal`. We subtract the rank of the map from
$H_1(L)$ because a loop in $L$ that already bounds in $X$ costs
nothing when we adjoin $W$.

To see the two stages of loss, let $Y$ be the simplex on $abce$
and $Z$ the edge $de$. Compare the graphs with edges $ab,bc,ac,cd$
and $ab,bc,cd,ad$. Each has a single component with one contact
on $a,b,c$ and another at $d$. In the first graph $Y$ fills the
triangle $abc$ as soon as we form the grounds complex. In the second,
the contact on $a,b,c$ is only a path. The circuit $abcda$ survives
on grounds and dies when verdicts fill $abcd$. Thus both graphs
supply one crossing, yet the second has two independent classes on
grounds where the first has one. Only the second loses a class in
the passage to verdicts.

In the [registered comparison](../../tests/test_warrant_grounds_1.py)
the suffering complex has no internal loop. Its filled simplex on
553, Cyril XII and Leo meets the edge from Cyril XII to Gregory
only at Cyril XII, while 431 stands alone and meets birth. Gregory
and 553 give the larger component two separate contacts with mind.
Their pair dies, and the isolated birth contact has no partner.
This accounts for both the one-dimensional kernel and the
one-dimensional cokernel.

How much of this argument depends on the council of 553? Keep just
the five witnesses of the two triangles. Removing 431 or 451 breaks
the verdict loop at the birth edge, while removing any of the other
three breaks the loop on common grounds. Yet without 553 we can
still go from 431 through 451 to Gregory and back to 431. Gregory’s
Letter 101 supplies both [the mind and, on the registered reading,
the Passion](../../sources/12-gregory/case.json). His agreement with
431 on suffering closes the loop only when conclusions suffice.

Even before the deletion, this route represents the same verdict
class as the route through 553. Chalcedon and Constantinople II
share the mind with Gregory, while 431 and 553 share suffering
with him. The boundaries of those two filled triangles add up to
the difference of the routes because the Gregory–553 edge cancels.
Thus 553 is indispensable to the lost argument in this
five-document comparison, though another witness can take its
place in the conclusion. If we grant only the capacity to suffer
on the strength of [Gregory’s adjective](../../sources/catalog.json#L176-L190)
and withhold the event, the substitute disappears.

Could Leo take Cyril XII’s place? The two affirm the crucifixion,
but only Cyril supplies the link to Gregory’s direct attribution
of suffering. To see why none of the other witnesses can supply
that link either, return to the [drawing with one point per proof](#does-the-triangle-fill-if-we-keep-the-proofs-distinct).
Deleting a witness removes just the faces for which it was the last
supplier. On common grounds the only possible circuit is BCE.
Gregory alone joins direct suffering to mind (BE), 553 alone joins
crucifixion to mind (CE), and XII alone joins the two arguments for
suffering (BC). The path from mind through birth to the Second
Letter’s argument (E–H–F) ends there.

On verdicts we can draw a single point for suffering because all
its remaining labels now have the same suppliers. The only possible circuit
joins suffering, mind and birth. It requires 431 for suffering with
birth, 451 for birth with mind, and either Gregory or 553 for mind
with suffering. No witness supplies all three. Whenever BCE exists
on grounds, it bounds on verdicts. In the drawing that retains the
separate labels, Gregory and 553 each supply the whole face BCE.
Thus **a selection loses one loop and gains another exactly when
it contains 431, 451, 553, Gregory and Cyril XII**.

This accounts for [every restriction](../../tests/test_warrant_grounds_12.py)
of the registered collection. Of the remaining witnesses, 382 and
681 carry only E, `Leo28` carries only C, and fourteen carry none of
these proofs. A single label adds no edge on grounds and represents
only one conclusion on verdicts. Restoring any combination of the
three therefore leaves both circuits and the fate of the first
unchanged, even when some of the five are missing.

Keep 431, 451, 553 and Gregory, but put Leo in place of XII.
The dimensions of grounds, verdicts and image in first homology
are then $(0,1,0)$. Suppose the [language of suffering in Letter 28,
V](../../sources/04-ephesus/README.md#L16-L21) itself attributes the
event to the Son, where our reading uses it only to identify the
human respect of the crucifixion. Leo already reaches that conclusion
by the editor’s rule `cross`, so his closure stays fixed. Giving him
both premises supplies BC and changes the dimensions to $(1,1,0)$.
On this reading either Leo or XII can supply BC, giving exactly two
minimal selections. Keeping both would hide the difference between
the readings, since XII already supplies the edge.

Neither reading of Leo lets us follow the route from 431 through
451 to Gregory and back on common grounds. What would close the
last side? Return to the full registered collection and try recording
the Word’s suffering in the flesh directly at 431. The
[local mapping of Cyril’s Second Letter, §2](../../sources/04-ephesus/case.json#L8-L19)
attributes suffering to the child and draws on the union passage to
identify him with the Word. To justify the extra grant we would need
to show that the suffering passage itself attributes the event to
the Word in that respect. The [catalogued Greek excerpt](../../sources/catalog.json#L96-L109)
concerns the origin of divinity in the closing discussion of Mary’s
title. It cannot settle how §2 names the sufferer.

In the trial, 431 now shares a premise with Gregory and Cyril XII.
All three contacts lie in one component of $X$, so pairing 431 with
Gregory adds a surviving class while the Gregory–553 pair still dies.
The dimensions of source, target and image become $(2,1,1)$ although
every individual conclusion stays fixed. Extending Gregory’s evidence
to include crucifixion would change a conclusion as well.

### What would we have to read differently?

In [Letter 101](https://www.apotre.org/livres/gregoire-nazianze-lettre-cledonius/grc)
Gregory anathematizes anyone who fails to worship *τὸν ἐσταυρωμένον*,
“the Crucified”. The title presupposes a crucifixion. Does it give
Gregory the premise he would need to argue alongside 553? To grant
K, `crucified(word,human)`, we would have to identify the object of
worship with the Word and carry over the distinction in
[`gregory-passion`](../../sources/catalog.json#L176-L190),
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. The contrast locates the capacity
to suffer in the flesh. Whether it also governs the event evoked by
the title depends on how the letter connects the two passages.
The [registered reading of Gregory101](../studies/12-gregory.md#who-suffered)
already grants P, `suffered(word,human)`, directly. It leaves K open.

Leo names the subject, but the force of the verb is in dispute.
In [Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
[`leo-cross`](../../sources/catalog.json#L142-L155) reads
*Et rursum Filius Dei crucifixus dicitur ac sepultus*. The Son of God
“is said” to have been crucified and buried. The mapping for `Leo28`
identifies the Son with the Word and takes *dicitur* to authorize
the attribution. For the human respect it relies on “in His weak
human nature” in the [case notes on the ensuing contrast](../../sources/04-ephesus/README.md#L16-L21).
Even if we accept that qualification, we can still hear *dicitur*
as a report alone. Withholding Leo’s sole premise then leaves both
K and P `OPEN` in this fragment. The [independent Leo exercise](../studies/04-ephesus.md#leo28--leo-i-letter-28-to-flavian)
turns on whether Leo adopts the language he reports. We have only
the local excerpts and notes here. The linked letters were not consulted.

Keeping K for Leo lets us [isolate a different choice](../../tests/test_warrant_control_gregory.py). Our rule
`cross` already yields P from K, so counting the following language
of suffering as a direct assertion of P preserves every conclusion,
even [after pooling with any other text](theory.md#which-distinctions-between-presentations-matter-under-which-operations).
Yet Leo and Gregory would now share P as a premise where previously
they reached it by different routes. Giving Gregory K instead would
change his own answer about crucifixion from `OPEN` to `SUPPORTED`.
On that hypothesis he could join Cyril XII and 553 in deriving P
from K, filling the first triangle on common grounds.

How much closer would that bring the witnesses to agreement? Count
the pairs in which both witnesses affirm P but cannot prove it from
premises they share. In the registered reading five witnesses affirm
P, and six of their ten pairs fall into this category.
[Comparing the pairs](../../tests/test_warrant_grounds_6.py)
after either of two changes brings the count down to four.

If *dicitur* merely reports the crucifixion, Leo ceases to agree
on P with the other four witnesses. Two of those pairs had lacked a
common proof, the ones linking Leo to 431 and to Gregory. The other
two **lose** a common proof, since Leo can no longer appeal to K
alongside Cyril XII or 553. If instead we keep Leo’s attribution
and grant Gregory K, all ten pairs still agree on P. Two **gain** a
common proof, Gregory with Leo and Gregory with 553. Gregory already
shared P itself with Cyril XII, so a second route adds no new pair.

That second route changes what an editor can see when shortening
Cyril. Keep Gregory’s hypothetical K and omit *παθόντα σαρκὶ*,
“having suffered in flesh”, from the summary of
[Anathema XII](../../sources/catalog.json#L126-L140). Gregory and
Cyril can still appeal to the crucifixion, as can Leo and 553.
Yet only Gregory now supplies P directly. **The pair loses the
one argument for suffering that required no appeal to the cross.**
Restoring the clause gives that argument back to precisely this pair.

Even a drawing that included every group would miss the loss.
By the [maximal group criterion](theory.md#a-criterion-for-a-fixed-selection),
each minimal set of premises gives a face consisting of all the
witnesses who supply it, together with every subgroup. The two
witnesses who supplied P already belonged to the four who supply K.
So when the group for P shrinks to Gregory alone, every one of its
former faces still occurs under K. In both summaries 431 stands
apart on its own grounds, all ten pairs agree on the conclusion,
and the first Betti number on grounds is zero. To recover which
premises the pair shared, we must [compare the supports](../../tests/test_warrant_grounds_6.py)
before forgetting their labels. On the registered reading Gregory
lacks K, so the same cut costs him his whole side with Cyril.

Would insisting that the passage name its subject cost us both
letters? Leo’s *Filius Dei* meets that demand if we keep the
identification of the Son with the Word. We still have to accept
Leo’s attribution and take its human respect from the ensuing
contrast. That gives us K in Leo, from which the editor’s rule
`cross` derives P. In Letter 101, however,
[Gregory’s two adjectives](../studies/12-gregory.md#who-suffered)
name no subject. If we decline to supply the Word for either,
both human and divine suffering remain `OPEN` in this fragment.
Only Gregory’s common proof of P with Cyril XII disappears. Leo,
Cyril XII and 553 still share K, and each agrees with 431 on P
without sharing its proof.

Withholding both event attributions requires a different judgment.
Read *dicitur* as a report alone, but allow that Gregory describes
the Word. Capacity in the flesh need never be exercised, whereas
incapacity in divinity rules out the event. On this reading we
withhold Gregory’s P but keep his denial `!suffered(word,divine)`,
so divine suffering is `OPPOSED`. The denial makes no difference to
the pairs who can prove P. What costs us two further pairs is the
loss of Leo’s K, his common ground with Cyril XII and with 553.

Of the four original pairs with a common proof, only Cyril XII
and 553 now retain one. Their separate agreements with 431 are
the only two left on conclusions alone, since neither shares
431’s argument from the suffering of Mary’s child and his identity
with the Word. The fall from three such agreements to two records
the loss of Leo’s agreement with 431. No one has acquired a new
reason to agree.

Could the identity that carries suffering from the child to the Word
at 431 also carry the attribution of a human mind?
In the [Second Letter, on the union](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml),
Cyril describes the flesh as *ἐμψυχωμένην ψυχῇ λογικῇ*, animated by
a rational soul. The [local gloss](../../sources/05-chalcedon/README.md#L10)
on [Chalcedon’s final confession](https://www.papalencyclicals.net/councils/ecum04.htm) takes Christ’s
rational human soul to warrant `mind(word)`. A reader who understands
the union to make the powers of the assumed flesh the Word’s own
could grant the same premise at 431. Yet the participle describes
the flesh, and the quoted words alone leave that step to the reader.
To decide between these readings we would need the full clauses in
both passages, especially how each connects the soul to the Son.
We have Cyril’s quoted phrase and an editorial gloss for 451 here.
Neither linked edition was consulted.

The [comparison of excerpt lengths](observations.md#does-a-rational-soul-warrant-a-human-mind)
shows why it matters whether both descriptions were selected. If both
are in scope, only withholding the premise at 431 and granting it at
451 preserves both registered answers. A uniform decision to withhold
it breaks the 451–553 side, while granting it in both places fills
the triangle. If the selection at 431 omits the description, a single
standard can recover both answers. Even with the wording in view,
however, a reader might reach the same conclusion in two steps.

To grant `mind(child)` we must first take the presence of a rational
soul to imply a human intellect. We must also attribute that faculty
to Mary’s child. Since the participle qualifies the flesh, translating
“flesh” as “child” would silently settle the second question.

The [record for 431](../../sources/04-ephesus/case.json#L8-L19) supplies
`sameperson(child,word)`. Our rules use it to carry birth and suffering
from one name to the other, but each rule specifies the predicate it
carries. For the [experiment](../../tests/test_warrant_control_cyril.py)
alone we allow a third inference, from that identity and `mind(child)`
to `mind(word)`. The last row retains this transfer and the child premise
while also granting the Word’s mind directly at 431.

| Reading | Word’s mind at 431 | 431–451–553 on grounds | 431–451–553 on conclusions |
| --- | --- | --- | --- |
| Registered | `OPEN` | `absent` | `nonzero` |
| Child alone | `OPEN` | `absent` | `nonzero` |
| Transfer alone | `OPEN` | `absent` | `nonzero` |
| Child and transfer | `SUPPORTED` | `absent` | `boundary` |
| Child, transfer and direct grant | `SUPPORTED` | `boundary` | `boundary` |

The two changes taken singly leave the question open for different
reasons. Granting the child a mind leaves us without a rule for
attributing it to the Word, while adopting the rule alone leaves us
without its second premise. Neither reading yields a denial.
Together they fill the triangle on conclusions, where the three sides
previously formed a nonzero loop. On grounds even the side 431–553
is still absent. Cyril’s argument for the Word’s suffering starts from
the child’s suffering, the council’s from crucifixion. Why does their new
agreement about the mind fail to connect them?

This is an instance of the [test for safe comparison](theory.md#when-is-a-particular-comparison-safe).
Take as the fixed comparison the premises common to [451](../../sources/05-chalcedon/case.json#L11-L24)
and [553, Anathemas 2–5](../../sources/06-one-nature/case.json#L12-L20).
Both grant the identity and the Word’s mind, but neither grants the
child’s mind. Comparing premises first therefore removes a necessary
step in Cyril’s trial argument. Only the direct grant survives as a
shared proof of the mind. It supplies the missing side and fills the
triangle in the same stroke, making its circuit a boundary.

Across all 22 witnesses the extra grant changes no individual conclusion.
Even the first Betti numbers agree. For the three questions of birth,
mind and suffering, the last two rows leave one independent loop on
grounds, represented by Gregory, Cyril XII and 553, and none on
conclusions. The **face on common grounds** distinguishes the readings.
Neither the child’s birth, absent at 553, nor the Word’s suffering,
absent at 451, can supply it. The direct attribution at 431 fills that
face without settling the separate dispute over Gregory’s title.

### What does Gregory’s title add if the council already affirms suffering?

If we take [Anathema 3](#what-did-the-council-itself-say) to warrant P
directly, Gregory, Cyril XII and 553 already share a premise. Counting
independent loops would obscure what “the Crucified” can still contribute.
Suppose we set aside the triangle itself, retaining all three agreements
in pairs. Could another witness join each pair in a common argument?

The [eight comparisons](../../tests/test_warrant_grounds_4.py) vary P
at 553, K at Gregory and the mind at 431 independently, keeping Leo’s
sole premise K fixed. Across the 22 records, the Gregory–XII–553 rim
generates the only independent loop on grounds of birth, mind and
suffering precisely when both P at 553 and K at Gregory are withheld.
Either addition fills the triangle. Only K at Gregory lets Leo join
each pair in inferring suffering from crucifixion. The three triangles
through Leo then fill the rim even with its own face removed. Without
K at Gregory no remaining triangle covers the Gregory–XII edge. And
if *dicitur* merely reports someone else’s words, Leo loses the one
premise that lets him supply this alternative.

With Anathema 3 entered, the first Betti number is zero on both
readings of Gregory. To see what the count misses, take any two
fillings of the same rim and keep the triangles used in exactly one
of them. The result is a binary 2-cycle. Every edge occurs
an even number of times, since the two copies of the rim cancel.
Conversely, adding any such collection to a filling toggles its
triangles without changing the rim. We can therefore dispense with
a triangle used in a filling exactly when some 2-cycle contains
it. Here the four faces of the tetrahedron with Leo do
exactly that. Without Gregory’s K, the uncovered Gregory–XII edge
rules out **every** such collection. The question about Letter 101
is thus whether its title warrants a second route to an agreement
already secured by the council’s language of suffering.

Can we dispense with both the original triangle and the one joining
Gregory and XII to Leo? Either can go on its own. Without the first
we have the three faces through Leo, and without the second we still
have the first. But the passage from one filling to the other exchanges
the two faces. To avoid a whole family of faces we need a single
2-cycle that agrees with our starting filling on every face in that
family. Adding the cycle then cancels exactly the unwanted faces
within the family. Conversely, the difference between our starting
filling and any filling that avoids the family gives just such a cycle.

Here the Gregory–XII edge shows why no such cycle exists. Across
the [22 records](../../tests/test_warrant_unfilled.py) only those two
triangles contain it. Mark that edge alone. Once we set both triangles
aside, every remaining triangle contains zero marks, yet the rim
contains one. No sum of their boundaries can give the rim. Restoring
either triangle defeats the certificate and restores a filling.
Throughout this test Gregory and Leo retain their crucifixion premises.
Withdrawing Gregory’s premise instead would still leave the original
triangle on the strength of the suffering affirmed by all three.

On verdicts the Passion triangle always bounds. The two routes from
431 through Chalcedon and back by 553 or Gregory represent the same
nonzero class until we grant the mind at 431. Each then gains its
missing return edge on grounds and becomes a filled mind triangle
on both comparisons. Each would still bound without its own face,
since [681, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
shares the mind premise with all three vertices. The verdict count
therefore falls from one to zero with this reading of Cyril alone.
Since the only possible generator on grounds always bounds on verdicts,
the inclusion has rank zero in every trial. Of the three
edits only the one at 553 leaves the edited witness’s full closure
unchanged.

Although the verdict count responds only to Cyril, **one circuit
on common grounds needs both readings**. The only new edge K gives Gregory is the one
to Leo, since he already shares P with XII and the mind with 553.
Every new edge supplied by Cyril’s reading touches 431. A triangle
requiring both additions would therefore need an edge between 431
and Leo, who have no common proof on these questions.

Four vertices suffice. Follow 431–Gregory–Leo–553–431. The mind at
431 supplies both edges incident to 431, while K at Gregory supplies
his edge with Leo. On verdicts all four already agree on suffering,
so the circuit bounds from the start. On grounds the four edges
alone carry a nonzero class, but the circuit bounds as soon as it
exists in the collection. The Gregory–553 diagonal divides it into
a mind triangle and a crucifixion triangle and cancels when we add
their boundaries over $\mathbf F_2$.

Unlike the two faces meeting along Gregory–XII, these two can go
together. The fourth-witness construction fills each half without
using either face. Join the three sides of the first to 681 and those
of the second to Cyril XII. The six triangles leave just the outer
rim. The [letter of 382 on full humanity](../../sources/03-constantinople/case.json#L32-L34)
supplies the same mind premise as 681, so either witness can fill
the first half while XII fills the second.

In the [named circuit checks](../../casaubon/agreement.py),
`cycle_filling`, `cycle_cocycle` and `verify_cocycle` take the same
unordered triples in `exclude`. The vertices trace the rim once in
order, with the last joined back to the first. If an edge is missing,
`cycle_filling` reports `absent`. Otherwise all three checks keep
every edge and list the triangles in all facets before striking
out the specified triples. This
matters for Leo, since discarding the whole tetrahedron would also
discard the three faces we need. The certificate checks use the
retained triangles to find or verify the edge marks.

The filling calculation starts from the bare rim. Its only
nonempty cycle is the entire rim, since
at each vertex taking one edge forces the other. Hence any nonzero
kernel generator gives a `boundary` with an explicit list of triangles.
If the kernel is zero the rim is `nonzero` under those exclusions.
The [tests](../../tests/test_warrant_grounds_4.py) check the list by
cancelling pairs of edges. Which of 382 and 681 appears in a filling
carries no implication about the historical priority of either proof.

### Can a change of reading remove just those two triangles?

The difficulty lies in Cyril’s **and**. If we keep both clauses of
[Anathema XII](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
Gregory can agree with the first while the council agrees with the
second. Could we keep all six agreements among Gregory, XII, 553
and Leo and remove just the two triangles that contain Gregory and XII?
Striking two columns from the filling calculation did exactly that.
An editor who withdraws a premise loses every use of it at once.
Require only the three sides of Gregory–XII–553 to survive and ask
which other sides we have to sacrifice.

Start with all four granting crucifixion (K), and all except Leo
granting suffering (P) directly. Keep K at 553 on the strength of
Anathema 10 and at Leo on the [attributive reading of Letter 28 V](#what-would-we-have-to-read-differently).
Reading *dicitur* as report alone would remove Leo from this comparison
at the outset. Let P and K vary independently at Gregory and XII, and
P alone at 553. These five choices range over possible summaries.
Withholding one of [Cyril’s two explicit clauses](../../sources/catalog.json#L126-L140)
tests an abridgment, whereas withholding Gregory’s P may express a
judgment that capacity alone fails to establish an event. Granting
him K asks whether “the Crucified” in Letter 101 carries the human
qualification of his contrast between flesh and divinity.

For suffering alone the [minimal support argument](common-ground.md#when-do-pairwise-proofs-suffice)
settles the question. None of the four supplies the suffering of
Mary’s child needed for the argument from identity. That leaves P
itself and K by the editor’s rule `cross`. If neither ground serves
all three on the rim, choose one witness lacking P and one lacking K.
They cannot share a proof. If they are the same witness, that witness
cannot agree on suffering with either neighbour. **Keeping the three
sides therefore forces the council triangle.**

Allow the mind and the child’s human birth as well. Only the mind
adds a way to sustain a side here, between Gregory and 553. Gregory
and XII must still share P, since sharing K would bring Leo into
their triangle. The council must then lack direct P, or it joins
them instead. So XII needs K to agree with the council, which in
turn rules out K at Gregory. The reasoning forces every choice.
It leaves Gregory and Leo affirming suffering on different grounds.

The [check of all 32 summaries](../../tests/test_warrant_unfilled.py)
closes the intersection of direct premises for each group of up to
three witnesses. It finds no solution for suffering alone and exactly
one for the three questions together, the registered reading of all
four. Of the six sides **only Gregory–Leo disappears**. Losing that
side also costs the triangle through Gregory, Leo and 553. In general
[the comparison](../../casaubon/agreement.py) (`minimal_edge_losses`)
keeps every feasible reading whose lost edges contain no strictly
smaller feasible loss. This lets us distinguish an impossible request
from one that costs no edges, even when several readings tie.

The price depends on the evidence allowed. On this last reading,
counting Leo’s language of suffering as a direct affirmation would
restore the side but bring back the triangle with XII through P.
An independent attribution of a human mind to the Word in Leo would
restore the side **and** the triangle with 553 through the mind,
leaving both unwanted triangles absent. The [local notes on V](../../sources/04-ephesus/README.md#L16-L21)
give a contrast of natures. To justify that second experiment as a
reading we would need language connecting a human intellect to the
Son. The linked editions were unconsulted. Likewise, if we accept
[Anathema 3’s account of what the Word endured](#what-did-the-council-itself-say)
as a direct grant, even the one surviving summary is unavailable.

### Why deleting witnesses cannot reopen the loop once 553 grants P

The [contact test](#which-agreements-connect-birth-to-mind) requires
that no witness belong to all three questions. Granting the mind at
431 breaks that hypothesis. The [simplex attachment argument](#which-loops-survive-a-merger)
still applies, now to simplices of witnesses. Whenever the next simplex
meets the preceding union in a simplex or the empty set, the intersection
has zero reduced zeroth homology, so no new first homology arises.
Restricting to any selection of witnesses simply restricts each such
intersection to a smaller simplex or the empty set.

With Anathema 3 entered, begin with the mind simplex and attach the
birth edge 431–451. They meet at 451 or along the whole edge. The
direct suffering triangle Gregory–XII–553 meets this union along
Gregory–553. Finally attach the simplex of witnesses who grant K.
Without Gregory it meets the preceding union along XII–553, and with
him it meets it in the entire direct suffering triangle. The remaining
proof of suffering at 431 contributes only a vertex already present.
This accounts for vanishing first homology on grounds under every
witness restriction. Withholding a face while keeping its witnesses,
as we did to isolate Leo’s contribution, need not preserve those
intersections.

### Whose birth does the council affirm?

If the child Mary bore is the Word, what could be lost by naming
him as the child in a summary of [Anathemas 2–3 at 553](../../sources/06-one-nature/case.json)?
The local record attributes human birth to the Word and identifies
him with the child. A reader who takes the two names to be interchangeable
in reporting this event could enter the child’s birth directly. A reader
concerned with how the council identifies the subject might preserve
the attribution to the Word and require a further inference to speak
of the child. Wording that independently predicates birth of the child
would favor the first account. The mapping alone cannot settle that
question, and the linked [edition](https://www.papalencyclicals.net/councils/ecum05.htm)
was unconsulted.

Return to the registered readings, including the inference of suffering
from crucifixion at 553. The [birth rule](../../casaubon/corpus.py)
carries the child’s human birth to the Word given their identity.
For the second reader we try the converse outside the rule set, only
after drawing the usual conclusions from the premises available.
Across 22 witnesses this transfer and the direct grant make exactly
the same change to individual verdicts. Both establish the child’s
human birth at 553 and so fill the [verdict triangle through Chalcedon](#when-one-triangle-replaces-another).

The same [test for safe comparison](theory.md#when-is-a-particular-comparison-safe)
explains this case and the earlier experiment with Cyril’s attribution
of a mind. To hold the inference policy fixed, allow transfer even
for the reader who grants the child’s birth at 553. It adds nothing
there, and every other witness able to make the transfer already
grants the conclusion. Both [Cyril’s Second Letter at 431](../../sources/04-ephesus/case.json)
and [Chalcedon’s final confession at 451](../../sources/05-chalcedon/case.json)
start with the child’s birth. Intersect either record with 553 before
drawing inferences and the Word’s birth drops out. Transfer has lost
its premise. A direct grant at 553 instead lets all three start with
the child, use their shared identification to reach the Word’s birth,
then appeal to his divinity to establish *Theotokos*. Exactly these
three claims gain the pairs 431–553 and 451–553 and the triple.
Only 431 and 451 already grant the child’s birth, so no larger group
can gain that premise.

For the child’s birth, mind and suffering the grant supplies the missing side
431–553 and fills the triangle at once. The number of independent
loops therefore tells us little here. Both readings leave one on
grounds and none on verdicts. To see how a new side can close a loop
that **survives**, follow the disagreement over Mary’s title.

In the [mappings of the two letters and the 1994 declaration](../../sources/04-ephesus/case.json),
431 and Nestorius both deny that the Word was born of Mary in his
divinity. Nestorius and 1994 share *Christotokos*, although the
declaration also grants *Theotokos*. From 1994 we can reach 553 by
their common attribution of human birth to the Word. Can we get back
to 431 on those same grounds? The direct grant lets 553 and 431 prove
the Word’s human birth together. Transfer leaves the path open.

The [calculation](../../tests/test_warrant_grounds_8.py) compares the
two circuits over the field of two elements. For the triangle through
Chalcedon, `absent` means a side is missing and `boundary` means the
circuit has a filling. The last three columns count independent loops
for the Word’s human birth, the denial of birth in divinity and
*Christotokos*. The image counts those that survive the passage from
common grounds to shared verdicts.

| Reading at 553 | Triangle on grounds | Triangle on verdicts | Grounds | Image | Verdicts |
| --- | --- | --- | --- | --- | --- |
| Transfer | `absent` | `boundary` | 0 | 0 | 1 |
| Direct grant | `boundary` | `boundary` | 1 | 1 | 1 |

Although both readings give the same verdict loop, only the second
lets us trace it all the way round on shared arguments. Even on
verdicts no triangle contains the edge from Nestorius to 1994.
Their only agreement among these questions is *Christotokos*, and
no third witness supplies it. Hence no sum of triangle boundaries
can include that edge.

The most vulnerable step may be the first. The [catalog excerpt from
Nestorius’s reply](../../sources/catalog.json#L112-L124) warns against
thinking the Son’s divinity recent or susceptible to bodily suffering.
A reader can accept its denial of divine suffering while questioning
whether the warning about recency expressly denies birth **of Mary**
in divinity. Withhold just that denial in the reply and even the
verdict circuit breaks. Yet if we ask instead about the denial of
divine suffering, which [both letters share](../../sources/04-ephesus/README.md),
the image rank again rises from zero to one. We can leave the disputed
birth denial out throughout this second comparison. Its force now
depends on which of the declaration’s two titles we follow.

### What changes if we compare both Marian titles?

The [1994 declaration](../../sources/04-ephesus/README.md#try-an-extra-premise)
gave us *Christotokos* to connect it with Nestorius. Why set aside
*Theotokos* in the same passage? Keep the Word’s human birth, the
denial of divine suffering and *Christotokos*, then admit *Theotokos*
as a fourth question. We can now return from 1994 to Cyril without
passing through 553. The declaration shares *Theotokos* with
[Gregory’s Letter 101](../../sources/12-gregory/case.json), and Gregory
shares the denial of divine suffering with Cyril. The uncovered edge
from Nestorius to 1994 still detects the loop, whichever way we return.

On common grounds the direct grant at 553 now raises the number of
independent loops from one to two. **The image rank stays one.** To
see why, trace both circuits and cancel the path they share through
Nestorius. What remains is 431–Gregory–1994–553–431. All four witnesses
affirm *Theotokos*, so on verdicts either diagonal divides this circuit
into two filled triangles. On grounds Cyril has to argue for the title
from the birth of the child, his identity with the Word and the Word’s
divinity. Mark the two edges where the new grant lets 553 share that
argument, 431–553 and 451–553. [Every grounds triangle](../../tests/test_warrant_grounds_8.py)
contains both marks or neither, while the circuit left after cancellation
contains just one. No sum of those triangles can fill it. The grant at
553 gives a second argument for the same verdict class.

The [excerpt on impassibility](../../sources/catalog.json#L176-L190)
alone says nothing about Mary’s title. If we withhold just *Theotokos*
from the editor’s record of Letter 101, we lose the return through
Gregory and the image rank again rises from zero to one. The choice
of how much of the letter to include thus matters even when we agree
on how to read the council’s account of the birth.

### What survives every exact presentation?

Under the registered readings and rules the loop through Chalcedon
survives on verdicts, yet one of its sides is missing on common
grounds. To follow a loop through every possible
record of the same conclusions, we must first find it on the sparsest
record. The [least presentation theorem](alternative-grants.md#when-is-a-shortest-record-unavoidable)
gives each witness indispensable premises $R_d$. Every set of direct
grants recovering the full signed closure $C_d$ lies between $R_d$ and
$C_d$, and every intermediate set works. Across the 22 witnesses this
leaves 66 independent choices about recording a consequence directly.

Fix the questions and the witness labels. Enlarging the grants retains
each common proof, so every old triangle remains available to fill a
cycle. At the full end, shared verdicts are themselves common premises.
This is where the [monotone observation argument](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title)
applies. Once the cycle is present, **having a filling** is monotone.
The number of independent loops can rise or fall.

More generally, let $h:X\to Z$ carry cycles to cycles and boundaries
to boundaries. A cycle $z$ in $X$ has nonboundary image in $Z$ **if
and only if** its image in $Y$ is a nonboundary for every factorization
$X\xrightarrow{f}Y\xrightarrow{g}Z$ of $h$ by such maps. Indeed, a
filling of $f(z)$ would make $g(f(z))=h(z)$ a boundary. A filling
of $z$ is ruled out for the same reason. For the converse take $Y=Z$,
$f=h$ and $g$ the identity. In our case the inclusion from the least
record to the full one factors through each intermediate complex by
keeping every edge of $z$ fixed. Since the full record itself is
admissible, this single inclusion tests all $2^{66}$ presentations.

The [Agda proof](../../agda/Agreement.agda) takes a boundary to be a
predicate on cycles. `Persistence.through` needs the two routes to agree
only on $z$, while `Persistence.criterion` quantifies over factorizations
and includes the endpoint. The proof assumes the maps preserve boundaries.
For our inclusions the same sum of triangles still supplies the filling.
Agda does not compute the historical complexes.

Omitting the endpoint would weaken the test. In a [control](../../tests/test_warrant_through.py)
two disjoint triangular rims both survive when we join them by a single
edge. Filling the first triangle at the last step kills its class, even
though the map from the start still has rank one. A positive rank tells
us that *some* old class survives. Which agreement does it preserve?

Consider what happens when we read [Cairo §§4–5 and §8](../../sources/07-wills/case.json)
alongside Constantinople II and III, Gregory and Cyril XII. Keep the questions
about the Word’s suffering and human mind, and ask also about two
natural wills and the denial of division (`!divided`). Cairo agrees
with [681](../../sources/07-wills/README.md) on the count of wills and
with [553, Anathemas 4–5](../../sources/06-one-nature/case.json) in
rejecting division. The councils agree on a human mind. Even on the
full record no third member of these five shares the count with Cairo
and 681, their only common answer among the four. No filling can
therefore cover that edge.

The [five-witness calculation](../../tests/test_warrant_grounds_2.py)
recovers this same circuit from both the least and the registered
grounds. The first Betti number rises from one to two and falls back
to one because the registered record also admits the Gregory–Cyril–553
loop. Abbreviating XII removes its side with Gregory, while recording
suffering directly at 553 fills it. The circuit through Cairo depends
on neither decision. Reading Gregory’s adjective as capacity alone
would change his conclusions and take us outside this interval, though
it would leave the three grounds for the Cairo circuit untouched.

Could a fuller reading of Cairo change the grounds of agreement even
when two editors give the same answers to our questions? According to
the [local account of §8, p. 5](../../sources/07-wills/README.md),
each nature has its own will and energy. A reader who takes the natural
wills to correspond one for one with the natures could count back from
two wills to two natures. The [mapping of §8](../../sources/07-wills/case.json#L34-L39)
counts two natural wills and one personal will. It leaves the proposed
correspondence and the count of natures unstated.

Keep Cairo (2014) and Constantinople III (681), but take Chalcedon
(451) as the third witness. Cairo and 681 share the count of two
natural wills, while Cairo §§4–5 and
[Chalcedon’s final confession](../../sources/05-chalcedon/README.md)
reject division. For the third side ask whether the councils rule out
*exactly one nature*. Both Chalcedon and [681, following the five
synods](../../sources/07-wills/case.json#L8-L15) grant two natures,
so the [exact count rule](../../casaubon/corpus.py#L94-L101) gives
them a common argument for the denial. Each pair shares just one of
the three answers. Drop any question and the corresponding side
disappears, even if we admit all 22 witnesses. A path through another
document cannot restore a missing agreement between the pair itself.

The [calculation](../../tests/test_warrant_grounds_3.py) follows those
same three edges first among the three witnesses alone and then in the
whole collection. Both give the results below. Each row starts afresh
from the registered grants. Where the rim bounds, a single triangle
suffices. Where it remains nonzero, even a patch of triangles fails.

| Grant added at Cairo | Common grounds | Verdicts |
| --- | --- | --- |
| None | nonzero | nonzero |
| `!count(natures,one)` | nonzero | boundary |
| `count(natures,two)` | boundary | boundary |
| `count(personalwills,one)` | nonzero | nonzero |

The two additions about natures agree on every selected verdict. If Cairo
merely denies one nature, however, the councils reach that denial
from a premise Cairo lacks. Neither council grants the denial directly,
so intersecting the three records before drawing inferences loses
both routes. Granting two natures instead lets all three use the
councils’ argument. Repeating the personal count changes nothing
because §8 already supplies it.

Among the other nineteen witnesses, [Constantinople II (553)](../../sources/06-one-nature/case.json)
could replace Chalcedon on the rim. Anathemas 4–5 reject division
and 7–8 supply the count of two natures. Yet only Cairo and 681
supply two natural wills. At baseline this is their sole agreement
among the three questions. It remains their only shared argument
when Cairo grants the denial alone. The same uncovered edge thus
rules out every filling in the surviving cases.

Both additions about natures are hypothetical. An explicit count of
two natures in Cairo or evidence that the authors intended the one-to-one
correspondence would strengthen the second reading. We used the local
summaries and mappings without consulting the linked editions. Either
addition changes Cairo’s closure, and the two new closures differ even
though our three questions cannot tell them apart. Ask whether Cairo
rules out *three* natures and only the exact count yields that denial.
Persistence within the original family of exact presentations cannot
decide between these readings.

Within a fixed family, the endpoint image consists precisely of the full classes
that admit a single representative throughout. Such a cycle must occur
at the least end, and the factorization argument keeps every nonzero
image nonbounding along the way. This says nothing about uniqueness
of the circuit. Nor does equality of endpoint counts guarantee survival.
In the birth comparison above, recording suffering directly at 553
alone already fills the old loop, while 431 still lacks a common proof
of suffering with 553. Between two counts of one the count falls to
zero. The image list for the registered inclusion into the full record
is empty.

### Can two editors trace the same loop through opposite edits?

Anathema 6 of [Constantinople II](../../sources/06-one-nature/case.json)
gives Mary the title *Theotokos*. An editor who leaves that clause
out of the record can still infer the title from the Word’s human
birth and divinity. Conversely, entering the sufferings described in
[Anathema 3](#what-did-the-council-itself-say) makes explicit what the
editor already infers from crucifixion. Both edits preserve every
individual conclusion. Does it matter which the editor makes first?

Restrict the comparison to four witnesses and follow the circuit
Gregory–Cyril XII–553–1994–Gregory, asking about suffering in the
flesh or the Marian title. Gregory and Cyril share
the attribution of suffering, while Cyril and the council share
crucifixion. The [1994 declaration, “Union and Marian titles”](../../sources/04-ephesus/case.json)
lets us return even when we omit Anathema 6. It shares the premises
for inferring the title with the council and the title itself with
Gregory. Those two grounds for the return become decisive because
Gregory lacks the premises for the inference.

Call the registered record $A$ and the result of both edits $B$.
Withdrawing the title first leaves just the four sides at $L$.
The inclusions $A\leftarrow L\rightarrow B$ restore the title on
the left and add suffering on the right. At $A$ the three direct
suppliers of the title fill the triangle through 1994. At $B$ the
three direct suppliers of suffering fill the triangle through Cyril.
Each filling lets us shorten the circuit across the Gregory–553
diagonal, but neither fills the whole circuit. Thus the one nonzero
class at $L$ gives the nonzero class at each end.

Enter suffering first and the arrows point into the fuller record
$A\rightarrow U\leftarrow B$. From $A$ we add suffering, from $B$
we restore the title. Now both triangles are available together.
Their common diagonal cancels, leaving exactly the four sides.
Even the pair consisting of the circuit at $A$ and zero at $B$
has equal images at $U$. No class at $L$ could give that pair.

The containment holds for any such square of inclusions. Write
$i,j$ for the maps out of $L$ on first homology and $p,q$ for
the maps into $U$, in endpoint order. Over the field of two elements
the relations satisfy

$$
\operatorname{im}\bigl(z\mapsto(i z,j z)\bigr)
\ \subseteq\ \ker\bigl((x,y)\mapsto p x+q y\bigr).
$$

Indeed, both composites carry the same edges into $U$, where
fillings persist. Equality asks more. Every pair whose images agree
must then come from a single lower class. The [calculation](../../tests/test_warrant_grounds_10.py)
finds only $(0,0)$ and $(1,1)$ on the left but all four pairs on
the right, writing $1$ for the circuit at each end. The dimensions
are **one and two**, a difference of **one**. Counting the lower
images separately would miss whether the same classes vanish on
both sides, just as counting the upper images separately would miss
their overlap.

Does the gap arise because the editor withdrew too much or because
the fuller record supplies a new filling? Suppose both endpoints
are the same unfilled triangle. With nothing below them and the
triangle still unfilled above, the pair of matching circuits has
no common source. Keep the whole rim below instead and fill it
above. Now the matching circuits have a common source, but the
filling lets a circuit agree with zero. Both differences are one.
Only the second depends on a filling unavailable in the union.

The [Mayer–Vietoris argument](#which-loops-survive-a-merger) separates
these effects in every inclusion square. Write $C(X)$ for the pairs
coming from a common class in $X$ and $E(Y)$ for those whose images
agree in $Y$. Then

$$
C(L)\subseteq C(A\cap B)=E(A\cup B)\subseteq E(U).
$$

Enlarging the lower complex carries each common cycle along with it,
and enlarging the upper complex preserves each filling. For the
middle equality, a common cycle already has equal images in the
union. Conversely, if cycles $x$ and $y$ agree there, split a filling
of $x+y$ into triangle chains $s$ in $A$ and $t$ in $B$, assigning
each shared triangle just once. Then $x+\partial s=y+\partial t$
is a cycle in the intersection representing both classes. Thus the
two successive increases in dimension are nonnegative and add to the
original difference. They count independent pairs gained at each
step, however many faces it takes to supply them.

At 553 the fuller record $U$ is exactly the union. Each endpoint
supplies one of its two fillings. The Gregory–553 edge lies in both
triangles and so belongs to the intersection, even though it is
maximal at neither end. Restoring that diagonal lets us trace the
triangle through Cyril in the intersection. Its rim survives at $A$
and bounds at $B$, giving precisely the missing pair $(1,0)$.
The dimensions rise from one to two and stay there, **one from below
and zero from above**. But if the council can still infer the title
after the withdrawal of Anathema 6, could the diagonal have survived
on a second argument for the same claim?

To test that possibility, keep the witnesses and inference rules fixed.
For each signed claim $q$ under study, take its minimal sets of direct
premises from the combined vocabulary of the two records. Write
$A(q,S)$ for the witnesses whose grants at $A$ contain every premise
in such a set $S$, and likewise for $B$. Any group within one such
supplier set shares an argument. Conversely, if the grants common to
a group yield $q$, we can discard premises until a minimal set remains.
This is why we must find a support for the whole group before we
forget which support it was.

Suppose $L$ records the intersection of the two grant lists at each
witness. A witness supplies $S$ there exactly when it supplies $S$ at
both ends. Thus the sets $A(q,S)\cap B(q,S)$ generate precisely $L$.
Allow the two supports to differ and the sets $A(q,S)\cap B(q,T)$
generate a complex $F$ in which each face keeps one signed claim
across the edit. Different faces may keep different claims. Finally,
allow even the claims to differ and we recover $A\cap B$, since every
common face has some warrant at each end.

The same inclusion argument now gives

$$
C(L)\subseteq C(F)\subseteq C(A\cap B).
$$

Indeed, a cycle carried forward at either step still represents the
same pair of endpoint classes. The two increases in dimension therefore
sum to the contribution from below. The first measures what a change
of premises alone can recover. The second counts the additional
independent pairs available only once we let faces change claims.
Two derivations from the same minimal premises have the same label
throughout.

Of the faces common to both ends in the
[four-witness comparison](../../tests/test_warrant_grounds_10.py),
only the Gregory–553 diagonal is missing from $L$.
Gregory lacks the premises for inferring the title at $B$, just as
he lacks the crucifixion grant from which the council infers suffering
at $A$. Although both witnesses can reach both conclusions, at $A$
they share grounds only for the title, which the council grants
in Anathema 6. At $B$ they share grounds only for suffering, which
the editor now records directly from Anathema 3.
The diagonal therefore remains absent from $F$. The dimensions are
**one, one, two**. The entire gain requires a change of claim.

To see what a second argument would change, imagine three witnesses
$a,b,c$. Keep the title on $ab$ and the affirmation of a human mind
on $bc$. On $ac$ both witnesses first affirm suffering directly and
then supply crucifixion instead, from which the editor infers suffering.
These are the only grants. Neither endpoint fills the triangle, and
the intersected lists leave just the two fixed sides. Yet $F$ already
recovers the rim because $a$ and $c$ share a proof of suffering at
each end. Here the dimensions are **zero, one, one**. The same gain
of one comes entirely from changing premises. If both witnesses keep
the direct affirmation alongside crucifixion, the rim is present
even at $L$ and the discrepancy disappears.

The two triangles at 553 also show why we should ask whose argument
a filling records. Each triangle was already available to one editor.
Suppose instead that neither editor could supply a particular triangle.
Would its appearance in the fuller record mean that someone had to
piece together an argument from the two readings?

There is a way to combine the editors’ evidence while leaving each
argument intact. For each signed claim $q$ and minimal support $S$,
gather everyone who supplies **all** of $S$ in at least one reading.
Let $D$ be the complex generated by these sets $A(q,S)\cup B(q,S)$.
Every face of either endpoint lies in such a set. In turn, each
member of the set still supplies $S$ when we pool that witness’s two
lists of grants to form $U$. Hence

$$
A\cup B\subseteq D\subseteq U,
\qquad E(A\cup B)\subseteq E(D)\subseteq E(U).
$$

The second chain follows because a filling continues to equate the
same endpoint classes under inclusion. The two dimension increases
therefore add to the gain from above. The first counts independent
pairs recovered by combining suppliers of intact arguments. For the
second, every filling of a pair outside $E(D)$ must use a triangle
outside $D$. Whatever common support we choose for that triangle in
$U$, at least one of its witnesses needs premises from both readings.
Different triangles may require different witnesses.

Consider two [hypothetical trials](../../tests/test_warrant_grounds_10.py)
outside the registered collection. In both, $a$ and $c$ affirm suffering
in the flesh throughout, while $b$ and $c$ affirm a human mind.
On the left, $a$ and $b$ also grant that Mary bore the child in his
humanity, that the child is the Word and that the Word is divine.
The [editor’s rules](../../casaubon/corpus.py) first identify the Word
as the one Mary bore and then yield the Marian title. On the right
both witnesses relinquish all three premises. Thus the left has a
circuit and the right has only the two fixed sides. The question is
when the circuit on the left first agrees with zero on the right.

Give $c$ all three premises on the right alone. Neither endpoint
fills the circuit, but $D$ does, since each witness supplies the whole
argument somewhere. The gains are **one, zero**. Now give $c$ divinity
only on the left and the birth and identity only on the right.
The union still has the rim and $U$ still fills it, yet $D$ lacks
the triangle. The gains are **zero, one**. Even granting $c$ the
title directly on the right leaves this result intact. That grant
allows $c$ to reach the conclusion without pooling, but the other
two witnesses never grant the title directly. What pooling supplies
is the argument they can share.

For Anathemas 3 and 6 the equality $A\cup B=U$ forces both gains
to vanish. The two editors can assemble the filling of the square
from triangles they already had, so the discrepancy still turns on
the change of claim along the Gregory–553 diagonal.

The historical example depends on how far we press
[Gregory’s adjective](#what-the-editor-can-change).
If we read it as capacity alone, keeping the denial of divine
suffering and the Marian title, the side with Cyril disappears.
All four loop counts fall to zero, so neither changing premises nor
changing claims recovers a pair. Agreement between the two paths
gives us no reason to prefer this reading. The same discrepancy
also disappears if we go further than the registered reading and
take [“the Crucified”](#what-would-we-have-to-read-differently) to
attribute crucifixion to the Word in his humanity. Now Gregory,
Cyril and the council share crucifixion throughout. Their triangle
is already filled at $A$, where the triangle through 1994 fills
the rest of the square. The decisive textual question is whether
the qualification “in the flesh” governs the event evoked by the
title. Only on the intervening reading tested here, which grants
suffering but leaves crucifixion open, does the count stay one
at both ends and at $L$ only to drop at $U$.

### When does a constant count suffice?

Suppose instead that the first Betti number is constant at **every**
exact presentation. Then every inclusion between comparable records
induces an isomorphism on first homology. The extra force of this
hypothesis comes from our freedom to add individual grants in reverse
prerequisite order. Starting at the least record, enter each consequence
at all witnesses that derive it before entering any of its prerequisites
as optional grants. Acyclicity permits this order.

When a witness gains a direct grant of $p$, any newly shared proof
using it to conclude a different sign must end downstream of $p$.
All its participants already grant that conclusion directly, since
each could derive it individually. Hence only a selected $p$ can
enlarge the complex, by extending the simplex of its direct suppliers
to include the new witness.

The intersection of this enlarged simplex with the old complex contains
the entire old supplier simplex. The only other possible vertex is the
new supplier. If the intersection is disconnected, that vertex is
isolated and the intersection has zero first homology. Mayer–Vietoris
then makes the inclusion injective on first homology. If the intersection
is connected or empty, its reduced zeroth homology vanishes, so the
inclusion is surjective. [Each step](../../tests/test_warrant_grounds_2.py)
therefore has rank equal to the smaller of the two dimensions.
Constant dimension makes either map an
isomorphism. Composing along this order gives an endpoint isomorphism.
It factors through any comparable pair of intermediate records, all
of the same dimension, so their map too must be an isomorphism.
Restricting the admissible records could exclude the order used here.

### Which triples preserve a particular argument?

Does Cyril explicitly say that the Word was born of Mary in his
humanity, or must we first identify Mary’s child with the Word?
For the [1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
we record that attribution directly under “Union and Marian titles”.
For [Cyril’s second letter (431), on union and birth](../../sources/04-ephesus/case.json#L4-L23),
we infer it from the identity and the child’s human birth. The difference
matters even when we can name exactly who agrees with whom.

In the [letters at Ephesus](../../sources/04-ephesus/README.md),
Cyril and Nestorius deny that the Word was born of Mary in his divinity.
In his reply Nestorius prefers *Christotokos*, a title the
[1994 declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
also accepts. To close the circuit, ask first whether
Cyril and the declaration exclude three subjects. Each grants one
subject, so the editor’s rule for exact counts gives them the same
argument. This use of Cyril’s confession of one Son attributes no
count to Nestorius.

Now replace the denial of three subjects with the Word’s human birth.
Among all 22 witnesses the pairwise intersections of the three supplier
sets are still the same singletons. Nestorius supplies the first two
answers, 431 the first and third, and 1994 the second and third.
Yet on both the least and the registered grounds the only birth edges
join 431 to [451, final confession](../../sources/05-chalcedon/case.json)
and 1994 to [553, Anathemas 2–3](../../sources/06-one-nature/case.json).
The first pair shares the premises of the birth inference and the
second shares its conclusion directly. Since no path of birth agreements
joins the two pairs, only the count gives a circuit that survives from
the least record.

An editor who reads Cyril as explicitly attributing human birth to
the Word could enter that premise directly. In that
[trial](../../tests/test_warrant_control_persistence.py) the edge from
431 to 1994 appears and the circuit survives from the enlarged record,
although Cyril’s conclusions stay fixed. To decide between the records
we would need to check the subject and qualification of the birth
clause in [the letter](https://www.papalencyclicals.net/councils/ecum03.htm).
We used the local mappings and source notes. We did not consult the
linked editions.

How can we detect such a circuit when all three questions admit
several routes to agreement? The [component test](#which-agreements-connect-birth-to-mind)
assumed that two families already formed simplices. For the image
alone we can drop that restriction. Write $A,B,C$ for the three sets
of suppliers. On verdicts each spans a simplex, and every nonempty
intersection is itself a simplex. By the nerve theorem the union has
first homology of dimension one exactly when all three pairs meet
but the triple intersection is empty. Otherwise the dimension is zero.

In the one-dimensional case mark every edge in $A$ joining
$A\cap B$ to $A\setminus B$. A triangle in $A$ crosses this cut
twice or never. Neither $B$ nor $C$ contains a marked edge, since
one endpoint lies outside $B$ and the other lies outside $C$.
Thus parity vanishes on every verdict boundary. Choosing one vertex
from each pairwise intersection gives a verdict rim with exactly
one marked edge, so parity detects the sole nonzero class over
$\mathbf F_2$. **A grounds cycle survives exactly when it uses an
odd number of marked edges.**

The [function `triple_parity`](../../casaubon/agreement.py) takes three
families of grounds facets, including isolated suppliers, and tests
a basis of cycles in their combined graph. By linearity, if all
basis cycles have even parity, no combination can survive. Otherwise
the returned cycle and marks witness rank one. In the two comparisons
of Marian titles the sole mark falls on 431–Nestorius. The count gives
a way back from Nestorius through 1994, while the two separate birth
agreements leave that way blocked.

The same test explains how one loop can replace another. With the
child’s birth first, mind second and suffering third, the cut marks
only 431–451. On grounds 431 has no other edge, so no cycle can use
the mark, even though Gregory, Cyril XII and 553 form a loop. On
verdicts the new edge 431–553 closes a circuit through the mark.

### Which agreement about the Spirit survives?

Does *a Patre et Filio* give the *Quicumque* a premise in common
with the [creed of 381](../../sources/catalog.json#L79-L94)? The Greek
clause names the Father as the source of the Spirit’s procession.
Reading the [Latin complements](../../sources/catalog.json#L222-L237)
distributively gives us two assertions, one of which the Greek creed
also makes. That shared premise closes a circuit through the
[synodal letter of 382](../../sources/03-constantinople/case.json).
The letter agrees with 381 that the Word is consubstantial with the
Father and with the *Quicumque* that the Spirit is uncreated.

All three edges occur on the least record. Even when we admit every
conclusion as a premise, only 382 and the *Quicumque* deny that the
Spirit was created, and they share neither of the other two claims.
Their edge occurs once in the circuit and in no triangle boundary.
No sum of boundaries can therefore fill the circuit. By the
[persistence criterion](#what-survives-every-exact-presentation)
it survives every exact presentation of these readings.

Across all 22 witnesses, [213 triples of signed claims](../../tests/test_agreement_topology.py)
have a nonzero image from the least to the full presentation.
Grouping them by the three sets of witnesses supplying each pair
of signs, regardless of order, gives six patterns with frequencies
120, 78, 6, 4, 4 and 1. Only here does a single witness occupy each
corner. How much does that distinction owe to the limits of the
[excerpt](../../sources/13-procession/README.md)?

The excerpt concerns the Spirit alone. Our local account of the
[wider creed](https://www.ccel.org/creeds/athanasian.creed.html)
describes the Son as begotten **of the Father’s substance**.
Recording only `begotten(word,father)` loses the qualification about
substance, which this vocabulary cannot express separately. In the
[comparison across all 22 records](../../tests/test_warrant_control_scope.py),
generation adds exactly one conclusion to the creed’s closure.
Yet every vertex, edge and triangle for each of our three questions
stays fixed on the least, direct and full records. The same circuit
still accounts for an image of rank one.

An editor might take the qualification itself to warrant a direct
grant of `sameessence(word,father)`. The [Nicene profession](../../sources/catalog.json#L34-L47)
names shared essence explicitly alongside generation. Here no rule
takes us from generation alone to that conclusion. With the editor’s
additional grant, all three witnesses share a premise even on the
least record. Their own triangle fills the circuit, and the filling
persists through every larger record. The image has rank zero.
To judge the proposed bridge we would need to check how the wider
creed relates the substance from which the Son is begotten to the
essence shared by Father and Son. The linked editions were unconsulted.

The [collective reading](../studies/13-procession.md#does-the-quicumque-rule-out-the-father-as-sole-origin)
also gives rank zero, but here the difficulty comes before any
question of filling. Keep *nec creatus* and replace the two procession
grants with joint origin. Our [rule `jointfather`](../../casaubon/corpus.py)
recovers procession from the Father, yet 381 supplies no joint origin.
Without shared essence, whether or not we include generation, the
edge joining the creeds disappears on least and direct grounds.
The full record still contains the original unfilled circuit, but
the least record has no circuit to send there. Adding shared essence
now supplies the missing side and fills the triangle in a single step.
All three witnesses share that premise even while 381 and the *Quicumque*
still lack common grounds for procession from the Father.
Separate attributions of procession to each source in the creed
itself would favor the distributive reading.

Exactness requires recovering **all** the conclusions of the chosen
reading. Even the collective reading, which preserves all three
selected verdicts, adds joint origin and the denial of an exclusive
paternal origin to the closure. Each trial thus has its own family
of exact presentations. The persistence criterion applies within
each family and leaves the choice of reading to the editor.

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

For the opening questions about suffering, title and mind the maximal faces give a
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
$|E|-\mathrm{rank}(\partial_1)-\mathrm{rank}(\partial_2)$.
Adjoining the three-edge cycle to the triangle boundaries raises
their rank precisely when the cycle survives. An
[independent test](../../tests/test_agreement_topology.py) reconstructs
the faces by closing intersections of actual grants, then repeats
the calculation for every pair under all 64 combinations of the
four withdrawals and two additions. The John experiments in the
[documentary scale check](../../tests/test_presentations.py) each
start with the unmodified collection.

The same elimination yields a short certificate a reader can check
without computing ranks. For a simple perimeter listed once in cyclic
order, `cycle_cocycle(facets, vertices)` reduces its edge set by
triangle boundaries, cancelling the largest edge whenever it leads
a basis column. An absent perimeter or a zero remainder gives `None`.
Otherwise mark the largest remaining edge. It leads no column.
Visit the leading edges in increasing order, marking each if its
column so far has odd parity. All other edges of that column are
smaller, so its parity stays even thereafter. Only the initial mark
meets the remainder, and adding back boundaries preserves that odd
parity. The list need not be shortest.

To replay a proposed list, `verify_cocycle(facets, vertices, marks)`
checks that the perimeter exists and the marks are distinct edges.
It requires an odd number on the perimeter and an even number on
every triangle in every facet. In particular a reader can check the
two marks for IV.7 without accepting the choice of basis.

Why does pairing the title with the human mind give no loop?
Our [reading of Letter 101](../../sources/12-gregory/case.json) takes
the human mind from Gregory’s answer to his opponent and the Marian
title from an earlier passage. Reading only the maxim about healing
would lose Gregory’s explicit affirmation of the mind. The [record for
553](../../sources/06-one-nature/case.json) likewise draws on different
passages, Anathemas 4–5 for the mind and 6 for the title. Keeping
both passages in each document gives us the same edge between Gregory
and 553 on both questions. Even if we list the
suppliers of the mind claim in reverse order, that edge occurs only
once in the union. It survives on its own when we select just these
two witnesses. In the full intersection, 681 joins them in a filled
triangle, while 451 stands alone. These two components meet different
title components, so their columns are independent. The first Betti
number is zero both locally and globally.

The functions `betti1`, `comparison`, `triangle_class` and `incidence` accept
finite iterables of facets, each a finite iterable of hashable,
mutually sortable document labels. Either level
may be read just once. To count edges and triangle boundaries from
the same evidence, `betti1` saves both levels before either calculation.
Otherwise reading the edges could exhaust the input and turn even the
[single shared-essence triangle](../../tests/test_warrant_control_scope.py)
into an apparently unfilled circuit.

Before comparing components or computing
boundaries, `comparison` retains the maximal nonempty sets on each
side and sorts their labels. Sorting gives each edge a single ordered
pair of endpoints in the boundary calculation.

Keeping only maximal sets has a different purpose. Under the
[title rule](../../casaubon/corpus.py), 553 and [1994](../../sources/04-ephesus/case.json)
can derive the title because both identify the Word as divine and
affirm that Mary bore him in his humanity. Their edge already
belongs to the larger group that
grants the title directly. Omitting the smaller set from the table
preserves the edge, though the table alone can no longer tell us
about that second proof.

Every discarded nonempty set lies in a retained facet, so the two
complexes and hence their union and intersection keep exactly the
same nonempty faces. In the [Passion and title example](../../tests/test_warrant_triangle_map.py),
the three isolated witnesses in the intersection still give one
relation, even when both collections arrive as iterators.

What remains of that relation if we read only Gregory, Cyril XII,
553 and Leo? A shared proof still belongs to every smaller group of
its suppliers. Thus for a selection $W$, a nonempty family survives
exactly when it lies in $F \cap W$ for some original facet $F$.
If $F \subseteq G$, then $F \cap W \subseteq G \cap W$, so removing
contained sets before selection preserves every such restriction.
We must intersect **every** facet on both sides with the same $W$.
For instance, the title facet also contains 681 and 1994. Dropping
the whole facet would erase the agreement between Gregory and 553
that closes the loop. The function `comparison` collects the witness
keys once, even from an iterator, and keeps the maximal nonempty
intersections for each question.

The four witnesses retain the loop, giving a first Betti number of
one both locally and in the collection. Leave Gregory out of the
selection and the title contributes only 553, already a vertex of
the filled Passion triangle on Cyril, 553 and Leo. The local count
falls to zero while the full count stays at one. Abbreviating Cyril’s
Twelfth Anathema would instead remove the shared premise with Gregory
even in the full collection. Restricting our attention leaves the
reading of each passage intact.

```sh
python3.12 -B -m casaubon visualize topology -o cycles.html
python3.12 -B -m unittest tests.test_agreement_topology
python3.12 -B -m unittest tests.test_warrant_triangle_map
python3.12 -B -m unittest tests.test_grounds_coalescence
```

The [offline atlas](../visualize.md#what-fills-the-triangle) separates
the pictured witnesses from the full count. The eight combinations
of redundant grants are indistinguishable in an inventory of verdicts.
A history of the grounds on which the witnesses agree would have to
tell them apart. A [proposed independent reading test](reading-test.md)
asks how well such distinctions travel to a different passage.
