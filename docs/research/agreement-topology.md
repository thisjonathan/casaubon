# The geometry of agreement

Why does Mary’s title enter a comparison of three accounts of
Christ’s suffering? In his Twelfth Anathema, Cyril of Alexandria
asks readers to confess that the [Word of God](../glossary/theology.md#the-word),
the Son, suffered in the flesh **and** was crucified in the flesh.

In Letter 101 Gregory of Nazianzus calls Christ *capable* of
suffering in the flesh. Suppose we take the wider letter to affirm
that the Word *did* suffer in the flesh, but leave open whether
Gregory also attributes crucifixion in the flesh to the Word.
Of Cyril’s two premises we then credit Gregory with suffering alone
and the Second Council of Constantinople (553) with crucifixion
alone, on the strength of Anathema 10.

If crucifixion implies suffering, all three agree that the Word
suffered. We can cite Cyril alongside either of the others on
grounds they share. Gregory and the council, however, have no
argument for suffering in common. Their agreement on Mary’s title,
Mother of God, completes the [triangle](#three-witnesses-three-grounds).
No single argument for suffering or for the title unites all three.

If we [keep only Cyril’s second clause](#what-the-editor-can-change),
the triangle loses a side. If instead we [read Anathema 3 of the council](#what-did-the-council-itself-say)
as attributing suffering directly to the Word, all three share a
premise and the triangle fills. Neither edit changes what any
witness can establish alone.

On the initial reading, the [other nineteen witnesses](#why-the-other-nineteen-witnesses-cannot-fill-the-triangle)
leave the gap open. [John of Damascus](#a-fourth-witness) shows how
one more witness could fill it. Once we can tell what fills a circuit,
we can see how [merging records](#when-the-rank-hides-a-change-of-argument)
or [accepting agreement on conclusions alone](#when-one-triangle-replaces-another)
can replace one circuit with another while [the count of independent loops](#how-the-calculation-works)
stays the same.

## Three witnesses, three grounds

What lets us cite Cyril of Alexandria alongside two witnesses
who give different grounds for Christ’s suffering? The
[local Greek catalog](../../sources/catalog.json) gives the words
of the confession Cyril requires in [Anathema XII](../../sources/04-ephesus/case.json)
(`Cyril12`), the twelfth of his formal condemnations. The entry
`cyril-cross` credits Early Church Texts.

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

Both participles describe the Word of God as having suffered and
having been crucified. Reading σαρκί, “in flesh”, as “in his humanity”
both times, we enter two premises in Cyril’s record.
Casaubon calls a premise the editor takes from a passage
a **grant**. The inference from crucifixion to suffering belongs
to our [rules of inference](../../casaubon/corpus.py). The wording
alone cannot tell us why Cyril included both clauses.

A **witness** here is a passage or group of passages as the editor
reads them. We treat Gregory of Nazianzus’s [Letter 101](../studies/12-gregory.md) as one
witness and the [anathemas of Constantinople II](../../sources/06-one-nature/case.json)
in 553 as another. On our initial reading, the Word’s suffering in
his humanity, traditionally called the *Passion*, is a grant in
Gregory’s record and an inference from crucifixion in the council’s.
We credit Gregory with the event on our reading of the wider
letter. His adjective alone describes only a capacity to suffer.

Can we cite Gregory and the council together for the Passion on
the strength of the same argument? For a **common proof**
we must first set aside every premise that only one grants. We
lose crucifixion because Gregory’s record lacks it, and suffering
itself because the council’s record gives it only as a conclusion.
Neither starting point survives.

Both records do, however, give Mary the title *Theotokos*, Mother
of God. A direct affirmation counts as a proof in its own right.
Each row below gives us a side of the triangle because the pair’s
common premises establish **either** the Passion **or** the title.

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

Cyril’s **and** lets us go from Gregory to the council without
changing the question. We change proofs halfway, at the one
witness who supplies both. To return to Gregory we change the
question as well, from what the Word endured to whom Mary bore.

**The three witnesses fill their own triangle only if they share
one argument for one of the selected claims.** Gregory and the
council lack a common proof of the Passion, and XII supplies no
title. Substituting Christ’s human mind for the title gives the
same empty triangle, since Gregory and the council affirm it and
XII is silent. Before we [shorten Cyril’s record](#what-the-editor-can-change) or
[read the council more fully](#what-did-the-council-itself-say),
we need to know whether other witnesses can fill the gap.

## Why the other nineteen witnesses cannot fill the triangle

Could a fourth witness fill the triangle formed by Gregory’s
Letter 101, Cyril’s Twelfth Anathema, and Constantinople II (553)?
Suppose a passage shared each pair’s grounds for affirming the
Word’s suffering or Mary’s title, Mother of God. It would form a
filled triangle with each pair. Each new edge would occur twice,
once in each of two triangles. Cancelling those pairs leaves only
the original perimeter. We count a circuit as a **loop**
when no collection of filled triangles can account for it this way.

In the full collection of 22 fragments, mark the Gregory–Cyril edge.
Only these two records attribute the Word’s suffering directly.
Gregory lacks Cyril’s other ground for suffering, crucifixion,
and Cyril’s anathema (XII) supplies neither Mary’s title nor a
human mind for Christ. No filled triangle on these questions
can contain the mark.
Any sum of triangle boundaries therefore contains it zero times,
whereas our circuit contains it once. The loop survives even when
we allow all three assertions together.

Cancelling in pairs is arithmetic over the field of two elements,
$\mathbf F_2$. In cohomological language, assigning 1 to the marked
edge and 0 to every other edge gives a cocycle whose value on the
loop is 1. Two circuits represent the same class in first homology
if together they bound a collection of triangles after cancellation.
The number of independent classes, the **first Betti number**, is
also the dimension of first cohomology here.

How unusual is this gap? The 22 fragments establish 65 distinct
signed assertions, counting an affirmation and a denial separately.
For any one assertion the drawing of witnesses and their shared
proofs, called an agreement complex, has zero first cohomology.
Of the $\binom{65}{2}=2{,}080$ unordered pairs, exactly two have
nonzero first cohomology. Write $P$ for the Passion (the Word’s
suffering in his humanity), $T$ for the Marian title, and $M$ for
the human mind.

| Assertions allowed | Dimension of $H^1$ over $\mathbf F_2$ | Gregory–Cyril–553 loop |
| --- | ---: | --- |
| $P$ or $T$ | 1 | Generates first homology |
| $P$ or $M$ | 1 | Generates first homology |
| $T$ or $M$ | 0 | Missing two sides |
| $P$, $T$ or $M$ | 1 | Generates first homology |

The title and the mind give two reasons to draw the same side
between Gregory and 553. Once we allow both, the generators in the
first two rows trace exactly the same three edges. The mark proves
that their common image survives. Only the separate rank calculation
in the last row shows that it accounts for all of first homology.

## What the editor can change

What do we lose by shortening Cyril’s account of the Passion,
the Word’s suffering in his humanity? In
[the Twelfth Anathema](../../sources/04-ephesus/README.md#god-suffered),
Cyril affirms both suffering and crucifixion. If we retain only
crucifixion, the rule `cross` still gives us suffering. But the
premise we have dropped is the only one of the two we attribute
to Gregory in Letter 101. We can still cite each writer for the
Passion, though we can no longer cite them on the same grounds.

Cyril still shares crucifixion with Constantinople II (553). The
council and Gregory agree on Mary’s title, Mother of God, and on
Christ’s human mind. Whichever agreement we follow back to Gregory,
the missing side breaks the circuit. Both this cut and
[a fuller reading of the council](#what-did-the-council-itself-say)
preserve every individual affirmation and denial. Extending the
excerpt beyond XII can give Cyril a new conclusion.

Suppose we add just the affirmation of *Theotokos* from
[Cyril’s First Anathema](https://www.newadvent.org/fathers/3810.htm)
to the intact record for XII. Gregory, Cyril, and the council now
share the title, filling the triangle whenever the title counts.
The loop on suffering and mind is untouched. We can cite the
enlarged excerpt for the title, but we still cannot cite XII alone.

Even with XII intact we could lose the Gregory–Cyril side.
In the catalog’s `gregory-passion`, from the Early Church Texts
extract of PG 37, cols. 177–189, Gregory writes
παθητὸν σαρκί, ἀπαθῆ θεότητι. The adjectives contrast capacity for
suffering as a human being with inability to suffer as God. The
[registered reading](../../sources/12-gregory/case.json) goes further
in taking the letter to attribute an actual passion. Withholding that
attribution costs Gregory the conclusion itself and removes both loops.
To defend the side we would need to show where the argument of
[Letter 101](https://www.newadvent.org/fathers/3103a.htm) warrants
moving from capacity to event. The topology cannot settle that
question or establish literary dependence.

## What did the council itself say?

Did the Second Council of Constantinople say that the Word suffered
in the flesh, or do we infer his suffering from his crucifixion?
Our [record for 553](../../sources/06-one-nature/case.json) takes the
second route, starting from Anathema 10. It uses Anathemas 2–3 for
the Word’s human birth and his identity with the child, yet it passes
over a clause in [Anathema 3](https://www.papalencyclicals.net/councils/ecum05.htm)
itself. The council condemns the separation of the miracle worker
from the sufferer. The [Greek wording, session 8, canon 3, quoted in note 97](https://malankaralibrary.com/ImageUpload/edb185d65b3a26d221b958413e5ead5e.pdf#page=92),
*τὰ πάθη, ἅπερ ἑκουσίως ὑπέμεινε σαρκί*, means “the sufferings
which he willingly endured in the flesh.”

Gregory of Nazianzus describes a capacity to suffer in Letter 101.
The council’s verb describes an event. I take “he” to be the
incarnate Word, to whom the council assigns both the miracles
and the sufferings. For a study of the council’s teaching I would
grant the event directly on the strength of what its refusal to
divide the subject presupposes.
The narrower record lets us isolate what Anathema 10 contributes
to the proof of suffering.

On our initial reading of the wider letter, Gregory shares the
direct affirmation of suffering (the Passion) in Cyril’s Twelfth
Anathema. Cyril and the council share the inference from crucifixion.
Gregory and the council agree both on Mary’s title, Mother of God,
and on Christ’s human mind. Either agreement gives us a third side.
The [atlas](../visualize.md) counts independent loops over the field
of two elements after each of two separate edits to this reading.

| Direct record | Passion and title | Passion and mind | What happens to the three witnesses? |
| --- | ---: | ---: | --- |
| Registered | 1 | 1 | All sides present, interior empty |
| Withhold suffering from Cyril XII | 0 | 0 | The Gregory–Cyril side disappears |
| Add suffering from Anathema 3 at 553 | 0 | 0 | The three share the affirmation itself |

The two rows of zeros have opposite implications for citation.
After the cut we can still cite Gregory and Cyril separately for
the Passion, but they have lost their common ground. After the
addition we can cite all three together on that very ground.
Accepting conclusions alone would admit the council on the strength
of crucifixion, a choice that also closes [a new circuit through
Cyril’s Second Letter](#when-one-triangle-replaces-another).

## A fourth witness

Could another passage supply the grounds that Gregory’s Letter 101,
Cyril’s Twelfth Anathema, and Constantinople II (553) share only
in pairs, without changing our reading of any of the three?

John of Damascus asks whether the Mother of God bore two natures and
whether two natures hung on the cross. In [*Exposition of the Orthodox
Faith* IV.7](https://www.newadvent.org/fathers/33044.htm) his answer
turns on whom we name as the subject of birth and suffering. He
applies the title to Mary and says of the incarnate Word that he
“was crucified in the flesh, suffered in the flesh.”

We can now cite John alongside each pair. Like Gregory and Cyril,
he attributes suffering directly to the Word. With Cyril and the
council he supplies the crucifixion from which we infer suffering.
With the council and Gregory he gives Mary the title Mother of God.
These three triangles fill the gap. Each new edge to John occurs
twice, so cancelling pairs leaves just the original rim.

Gregory and the council also agree that Christ had a human mind.
Can John still join all three pairs if we substitute the mind for
Mary’s title? In [III.6](https://www.newadvent.org/fathers/33043.htm)
John argues that the Word took on the whole of humanity. Since we
take complete humanity to include a human mind, we enter the
Word’s human mind as a premise in our reading of III.6. John
closes by attributing suffering to Christ in his human nature.
We limit the trial to five attributions, two from III.6 and three
from IV.7. The columns count independent loops when we pair the
Passion, the Word’s suffering in the flesh, with the title or the mind.

| Addition to the 22 fragments | Passion and title | Passion and mind |
| --- | ---: | ---: |
| None | 1 | 1 |
| IV.7 | 0 | 1 |
| IV.7 and III.6 separately | 0 | 1 |
| The two chapters as one witness | 0 | 0 |

The last two rows attribute the same claims to John. What changes
is whether we can cite a single witness for both the mind in III.6
and the crucifixion in IV.7. Together the chapters give us a centre
for the second filling just as IV.7 alone did for the first. Could
we build it piecemeal from triangles through two separate centres?

### When the marked edge belongs to a triangle

With IV.7 alone, the triangle on Gregory, Cyril, and IV.7 contains
our marked Gregory–Cyril edge. On suffering and mind we can repair
the proof by marking **Gregory–IV.7** as well. The only argument
Gregory shares with IV.7 here is the direct attribution of suffering,
and Cyril alone joins them in it. Thus the only triangle containing
either mark contains both. The old perimeter still crosses just one.
Since cancelling edges in pairs preserves parity, no collection of
triangles can fill that perimeter.

Keeping IV.7 alone but changing the second question back to the
title gives exactly as many triangles, fifteen in each comparison.
What changes is where they meet the marks. Gregory and IV.7 now
share the title with each of 553, 681, and 1994. Each of those three
triangles contains just the second mark. A failed certificate alone
would leave the question open. Here the three faces through IV.7
described above supply the positive proof of a filling.

Return to suffering and mind and add III.6 as a separate witness.
It joins Gregory and Cyril on suffering, and it joins Gregory and
IV.7 on the same ground. Each of these two triangles contains just
one mark. Mark **III.6–Cyril** and **III.6–IV.7** as well.

To see why four marks suffice, group Gregory with III.6 and Cyril
with IV.7. The marks run exactly between the two groups. All four
witnesses grant suffering directly, so any three of them form a
triangle with two marks. Among the four, only the first group grants
the mind and only the second grants crucifixion. A triangle on a
marked edge must therefore rest on direct suffering, which no
other witness grants. That accounts for every triangle, while the
old rim still has just one mark.

Join the chapters and John can now share the mind with Gregory
and 553, crucifixion with 553 and Cyril, and suffering with Cyril
and Gregory. Each edge to John occurs twice. Cancelling those
edges leaves the very rim that the four marks protected.

What mattered in the two trials with a single new witness was
whether it could supply all three grounds. This gives a criterion
for **any one additional witness** under the
registered readings and rules. The three faces through that witness
suffice if it grants suffering, crucifixion, and the chosen third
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

The [replay](../../tests/test_warrant_unfilled.py) checks the two
marks for IV.7 alone against every triangle, including faces of
larger groups. The
[independent calculation](../../tests/test_agreement_topology.py)
tests all 512 subsets of the nine premises in minimal proofs of
the three conclusions. Requiring three grants leaves six free
choices, accounting for the 64 subsets per pair that allow a filling.

An explicit attribution of a human mind in IV.7 would give that
chapter all three grants and warrant reconsidering
the [local chapter mappings](../../tests/test_presentations.py)
used with the excerpts above. The linked editions were not consulted.

### Must a fourth witness say that the Word suffered?

Cyril’s Second Letter, accepted at Ephesus in 431, gives us a reason
to hesitate. In [our reading](../../sources/04-ephesus/case.json),
Mary’s child suffered in his humanity, and that child is the Word.
The editor can therefore attribute suffering to the Word without
finding the two clauses of Anathema XII in the letter. How far could
a fourth witness take us by this route?

Keep all 22 records and ask about the child’s human birth from Mary
(B), the Word’s human mind (M), and his suffering in the flesh (P).
On **grounds**, adding birth leaves the marking proof intact.
Neither Gregory nor XII supplies B, so birth adds no triangle
on Gregory–XII or on a second mark joining either to a newcomer.
A fourth witness must still grant MPK directly, where K is the
Word’s crucifixion in the flesh. Those three grants still suffice.

On **verdicts**, where each witness may reach the conclusion by its
own argument, the [other perimeter](#when-one-triangle-replaces-another)
runs from 431 to Chalcedon (451) by birth, from 451 to 553 by mind,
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
exhaust the possibilities. Thus **BMP, BMK, and BMIS** are exactly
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

BM touches all three corners but cannot join 431 and 553 on
suffering. Adding K supplies that conclusion. Why then does BMPK
fill both loops where BMK fills only one? Their consequences agree
on **every** question, yet Gregory lacks K. Only BMPK lets him
share P itself with the newcomer and XII. This
[failure of safe comparison](theory.md#when-is-a-particular-comparison-safe)
for `cross` at Gregory leaves a marked edge that defeats every
attempt to fill the grounds loop with BMK.

A fourth witness might even be superfluous. In the [Second
Letter](#what-would-we-have-to-read-differently) *ἐμψυχωμένην ψυχῇ
λογικῇ* describes the flesh as animated by a rational soul. If
the union makes its intellect the Word’s own, by analogy with the
[gloss on Chalcedon’s final confession](../../sources/05-chalcedon/README.md#L10),
431 supplies M alongside B, I, and S. The three witnesses then agree
on the mind. The phrase and gloss leave open how each text connects
the soul to the Son. Withholding M preserves Cyril’s argument for
suffering but changes what we can conclude about his teaching on
the mind. The contrast between BMK and BMPK raises a narrower
question about edits that preserve *every* conclusion.

## A census with every individual verdict held fixed

Which agreements depend on a premise the witness could recover
by inference? In the registered records exactly three direct grants
can each be removed without changing the document’s **closure**,
the full set of affirmations and denials it establishes. Besides
suffering in Cyril’s Twelfth Anathema, we can omit the Marian title
at Constantinople II (553) and in the Catholic–Assyrian declaration
of 1994. Both recover it from the Word’s human birth and divinity.
Since the grants belong to different witnesses, all eight choices
preserve individual closures. The middle columns give dimensions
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

Withholding the title at 553 leaves the two Passion counts unchanged
but forces a detour on the way back from the council to Gregory.
The council can still argue for the title from birth and divinity
alongside 1994. The declaration in turn shares the title itself
with Gregory. Withhold it there as well and the return path breaks.
Four further pairs exhibit loops when only 553 loses the title,
pairing it with a human mind, two natures, the denial of one nature,
or the denial of three natures.

## Which proofs travel together?

The Catholic–Assyrian declaration of 1994 calls Mary *Theotokos*,
Mother of God. It also gives us grounds to infer the title. The Word
is God, and Mary gave birth to him in his humanity. Cyril’s Twelfth
Anathema offers a similar choice of arguments for a different claim.
It says that the Word suffered in the flesh **and** that he was
crucified in the flesh. Either clause suffices for suffering under
our rules.

To see which arguments occur together, we can draw **a point for
each proof**. Cyril’s anathema, previously a corner of the triangle
of witnesses, now forms the side joining the two proofs of suffering.
The declaration joins the two proofs of the title. A witness supplying
several proofs gives us a **simplex**, the whole group filled in
along with all its smaller faces.

For each signed assertion $q$, a **minimal support** is a set of
direct grants sufficient for $q$ from which no grant can be dropped.
Write $\mathcal M_q$ for all such sets and $D_d$ for the grants of
witness $d$. Imagine a table with a row for each witness and a
column for each proof. For the selected questions $Q$, we mark
the entries where the witness supplies every premise of the proof.

$$
d\mathrel{R}(q,S)\quad\Longleftrightarrow\quad
q\in Q,\quad S\in\mathcal M_q,\quad S\subseteq D_d.
$$

We keep the label $q$ because the same premises can prove different
claims. Reading down a column gives the witnesses who share a proof.
These groups and their subgroups form our original drawing, the union
$\bigcup_{q\in Q}K_q$ of the document complexes. Reading across a row
gives the proofs we can cite together. Unused columns supply no vertices.

The two drawings are the **Dowker complexes** of this relation.
Their realizations are homotopy equivalent, so we can count
independent loops in either.
For nested relations the equivalences respect inclusion up to
homotopy, as shown by [Chowdhury and Mémoli, Theorem 3](https://samirchowdhury.github.io/assets/2018-dowker.pdf#page=6).
A change of documentary unit can change the vertex set itself, so
comparisons across scales require a separate argument.

Why keep track of two arguments for the same title? In the
registered reading only Constantinople II (553) and the declaration
of 1994 supply the Word’s human birth and divinity directly. Both
already appear together in the larger column of witnesses granting
the title directly. Dropping the smaller column leaves every
document face intact. Once we withhold the title at 553, that
very column still joins the council to the declaration, which
shares the title itself with Gregory’s Letter 101.

For a fixed reading we can therefore keep one proof for each
maximal family of suppliers, one contained in no larger family.
The reduced drawing is the **nerve** of these families, with a face
wherever they share a witness. The [atlas](../visualize.md#what-fills-the-triangle)
also keeps the full list of labelled supports.

### A certificate for the shape of the loop

How can we tell whether the agreements form a circle or fill it in?
For the Word’s suffering in the flesh ($P$), Mary’s title Mother of
God ($T$), and Christ’s human mind ($M$), we draw one point for each
maximal group of witnesses sharing a proof. We join points whenever
the groups have a witness in common, filling in a triangle if one
witness belongs to all three groups. Five points suffice. A through
E label their arguments, so B here means the direct attribution of
suffering. The numbers identify documents by date. In particular,
431 denotes Cyril’s Second Letter, 451 Chalcedon, and 553 Constantinople
II. Gregory stands for Letter 101, Cyril XII for the Twelfth
Anathema, and Leo for Letter 28.

| Family | Sufficient argument | Documents |
| --- | --- | --- |
| A | The child’s birth, his identity with the Word and the Word’s divinity establish the title | 431, 451 |
| B | Direct attribution of suffering | Gregory, Cyril XII |
| C | Crucifixion establishes suffering | Cyril XII, Leo, 553 |
| D | Direct Marian title | Gregory, 553, 681, 1994 |
| E | Direct affirmation of a human mind | Gregory, 382, 451, 553, 681 |

For $P$ and $T$, trace the triangle through the last column.
Cyril XII joins B to C, 553 joins C to D, and Gregory joins D back
to B. No document appears in all three rows and A stands apart,
leaving a circle and an isolated point.

For $P$ and $M$, E replaces D on the circle. Dropping A along
with the title brings a different isolated point into view.
Only Cyril’s Second Letter (431) attributes the child’s suffering
to the Word by identifying the two. Its proof was hidden while
the larger family A included 431.

With all three questions the maximal faces are AE, BC, BDE, and CDE.
Chalcedon (451) supplies AE and Gregory supplies BDE. To see the
circle here, remove A with AE, the only larger face containing it.
We can likewise remove BD with BDE, CD with CDE, then D with DE.
At each step the smaller face has exactly one proper coface, so
the removal is an elementary collapse. Only BC, BE, and CE remain.

These collapses and the incidence relation give the homotopy types
$S^1\sqcup\lbrace\ast\rbrace$ for each exceptional pair and $S^1$
for the triple. They rule out higher homology and integral torsion,
which the first Betti number alone cannot do. The [test](../../tests/test_presentations.py)
reconstructs the co-occurrences and replays every collapse.

## What counts as one witness?

In his Twelfth Anathema (XII) Cyril says that the Word suffered in the
flesh **and** was crucified in the flesh. The first clause gives
us suffering directly (B), the second by inference (C). If we
record the clauses separately, we can still cite the first alongside
Gregory’s Letter 101 and the second alongside Constantinople II
(553). Yet the path from Gregory now ends at one clause and the
path from the council at the other. We have kept every word and
lost the edge BC joining the proofs.

To isolate the effect of grouping, we keep the premises fixed
within each comparison. Both trials with Anathema I include its
affirmation that Mary is Mother of God. The last three columns
count independent loops over $\mathbf F_2$ for combinations of
Passion ($P$), title ($T$), and human mind ($M$).

| Unit chosen for Cyril | Witnesses | $P,T$ | $P,M$ | $P,T,M$ |
| --- | ---: | ---: | ---: | ---: |
| Each clause of XII separately | 23 | 0 | 0 | 0 |
| XII intact, the registered reading | 22 | 1 | 1 | 1 |
| Title from I and intact XII as two witnesses | 23 | 1 | 1 | 1 |
| Title from I attached to XII | 22 | 0 | 1 | 0 |
| Second letter (431) and XII as one witness | 21 | 1 | 1 | 2 |

Finding the title in Cyril settles only part of the question.
If we cite Anathema I separately, it joins Gregory and the council
on the title, but XII still stands outside that agreement. Attaching
the title to XII keeps BC and fills the triangle whenever the title
counts. The loop on suffering and mind survives either way.

The last row is harder to explain. Joining Cyril’s Second Letter
to XII gives us a *second* loop when we ask all three questions,
although both texts already establish the Passion. By the
[supplier theorem](theory.md#one-theorem-about-all-selections),
pooling registered documents adds no signed conclusion beyond those
available separately. What the merger can add is a way of moving
between proofs.

### Which loops survive a merger?

When we cite two passages as one witness, we can draw an edge
between any two proofs the combined passage supplies. If the only
way between them used to be a path through other witnesses, that
edge closes a circuit. But the merger might also fill an old
circuit. To distinguish the two effects we need to know which
groups of proofs we could already cite together.

We fix the questions, the vocabulary of direct grants, and the
accepted rules. For a record of premises $D$, let $R(D)$ list
each selected conclusion $q$ with each minimal set $S\subseteq D$
sufficient to prove it. In the **full dual** $K$ the pairs $(q,S)$
are vertices. Each witness contributes the simplex on its row
$R(D)$, including every subset of that row. Keeping the labels
lets us follow a proof even when its supplier family ceases to be
maximal. Indices in two independently reduced nerves need not
identify the same proof.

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

In the reduced nerve the maximal faces are now ABC, AE, BDE, and
CDE. Collapse AB with ABC, then repeat the earlier collapses of BD
with BDE, CD with CDE, and D with DE. The remaining edges AC, AE,
BC, BE, and CE trace two unfilled triangles sharing CE. The full
dual tells us which triangle the merger added.

Attaching the trial title from I to XII instead fills BCD whenever
the title counts. Its three edges come from XII, Gregory, and 553.
Only XII carries BC and its row ends there, so the earlier edge
argument shows that BCD survives until the merger. With all three
questions in play, BCD and BCE represent the same class because
their difference is the sum of the boundaries of BDE and CDE.
With suffering and mind alone the title row is empty. None of these
groupings establishes what Cyril argued in a single passage.

### When the rank hides a change of argument

Could merging two records fill one circuit of proofs and create
another, leaving the number of independent loops unchanged? The
merger criterion shows that the two speakers would have to gain
a proof neither could supply alone. In the [distributed birth argument](../studies/10-premises.md)
they need each other to establish Mary’s title, Mother of God.
Suppose one already grants the title but still needs the other
to explain it from the birth.

We add two hypothetical speakers to the 22 records and compare
their proofs of the Word’s suffering in the flesh, Mary’s title,
and Christ’s human mind. We draw a point for each proof of any
of these three conclusions and join the points a single witness
supplies. The child’s birth from Mary serves only as a premise
in the argument for the title. It has no point of its own.

The first speaker grants the Word’s human suffering (B) and the
child’s human birth. The second grants the Word’s crucifixion in
humanity, from which we infer suffering (C), and also grants the
identity of child and Word, the Word’s divinity, and the title
itself (D). The first speaker supplies B alone and the second
joins C to D. Neither adds a new face. Cyril’s Twelfth Anathema
already joins B to C, Constantinople II (553) joins C to D, and
Gregory’s Letter 101 joins D to B.

Pooling the premises lets us identify the child in the first
speaker’s account of the birth with the divine Word. Together the
speakers gain a proof of the title (A) already available to Cyril’s
Second Letter (431) and Chalcedon (451). Chalcedon joins A to the
affirmation of a human mind (E), and 553 joins E to C.

The four proofs in the pooled row ABCD form a simplex.
It meets the old complex in the perimeter BCD
and the isolated point A. Filling the simplex kills BCD while the
path through E again closes across CA. The rank stays at one, yet
the map on first homology is zero. The new class is represented by
ACE. Simply uniting the speakers’ lists of proofs would have missed
A and predicted only the loss of BCD.

## When one triangle replaces another

Two witnesses can reach the same conclusion by different arguments.
If we count that as agreement, we gain connections between witnesses.
Can the new connections close one hole and open another, leaving the
number of holes unchanged? This time we keep all 22 registered
documents separate and change only what counts as agreement.

We start with the [triangle of shared grounds](#three-witnesses-three-grounds).
Gregory of Nazianzus and the Second Council of Constantinople (553)
agree that Christ had a human mind. Cyril’s Twelfth Anathema shares
with Gregory a direct affirmation of the Word’s suffering and with
the council a proof of suffering from crucifixion.
For a third question we ask about the child’s human birth from
Mary. Cyril’s Second Letter and Chalcedon share that premise.
The edge between Gregory and Cyril’s anathema (XII) lies in no filled
triangle, since XII supplies neither birth nor mind, and no third
witness grants suffering directly.

Once a shared **verdict** suffices, we can cite 553 twice on the
strength of its inference from crucifixion. The council’s agreement
with Gregory and XII on the Passion fills the old triangle. Its
agreement with Cyril’s Second Letter on that same event completes
a different triangle.

| Witnesses | Shared conclusion |
| --- | --- |
| Cyril’s Second Letter (431) and Chalcedon (451) | The child was born of Mary in his humanity. |
| Chalcedon and Constantinople II (553) | The Word has a human mind. |
| Constantinople II and the Second Letter | The Word suffered in his humanity. |

The first two sides already meet at Chalcedon on common grounds.
The last depends on accepting two different proofs. In the
[mapping of the Second Letter](../../sources/04-ephesus/case.json),
`passion` carries the child’s suffering to the Word because Cyril
identifies the two. At 553 `cross` starts from the crucifixion in
[Anathema 10](../../sources/06-one-nature/case.json). Joining 431
to 553 on their conclusion commits neither to the other’s argument.

Why does this new circuit survive? Of the three claims, 431 and
[Chalcedon’s final confession](../../sources/05-chalcedon/case.json)
share only the **child’s** human birth. Anathemas 2–3 at 553 give
us the Word’s birth and identify him with the child, but our rule
transfers birth only from child to Word. No third record supplies
the child’s birth, so no triangle contains the edge 431–451.

Every common proof gives a shared verdict, so the complex of
grounds $G$ lies inside the complex of verdicts $V$. The map this
inclusion induces on first homology takes a circuit on grounds and
follows **the same edges** on verdicts. Here it sends the loop
through Gregory, XII, and 553 to zero because those edges now bound
the Passion triangle. The loop through Chalcedon uses a new edge,
431–553. Could some other circuit on the old edges represent it?

Each drawing has just one independent loop. Since the old generator
maps to zero, no old circuit can represent the new class. The
**rank of the map** counts how many old classes remain independent
in $V$. The [census](../../tests/test_agreement_topology.py)
takes the union of the three complexes for each triple of the 65
reachable signed claims, first on grounds and then on verdicts.
It covers 43,680 triples over the field of two elements.

| First Betti number of G | First Betti number of V | Rank of the map | Triples |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 43,266 |
| 1 | 1 | 1 | 246 |
| 1 | 0 | 0 | 144 |
| 0 | 1 | 0 | 23 |
| 1 | 1 | 0 | 1 |

Read the two rows with a single loop on each side together.
In 246 cases the old loop survives. Only birth, mind, and suffering
give the last row, where the map has rank zero. The [comparison
argument](theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains how verdicts can agree despite different grounds. To
measure survival we must also find the boundaries that agreement adds.

Write $Z_G$ for the cycles on the old edges and $B_G,B_V$ for the
spans of the triangle boundaries. A cycle dies precisely when it
belongs to $B_V$, so the kernel is $(Z_G\cap B_V)/B_G$. The census
projects $B_V$ onto the edges outside $G$. Its projection kernel is
$Z_G\cap B_V$, since any boundary confined to old edges is already
an old cycle. Subtracting that dimension from $\dim Z_G$ gives the
image rank. This argument applies to any inclusion, including the
merger above when we keep the support labels fixed.

A rank alone cannot tell us which old circuit acquired a filling.
The [inclusion calculation](../../casaubon/agreement.py) recovers
both the circuit and its filling. Given the two lists of facets,
`inclusion(G, V)` checks containment of whole facets, since three
sides can survive without the triangle they enclose. Starting with
a basis of old boundaries, reduce the remaining triangle boundaries
by cancelling outside edges first. Any sum using an outside pivot
retains the largest such pivot. The columns confined to old edges
therefore span the projection kernel. Those added after the old
basis represent independent losses modulo $B_G$. Subtracting their
number from the old Betti number yields `rank`. Each entry in
`kernel` pairs a `cycle` with its `filling`, the triangles used in
those cancellations.

For the surviving classes, `inclusion_basis(G, V)` adds `image`,
a list of cycles given by their sorted source edges. Clear the old
pivot edges from any source cycle by adding
the corresponding boundary columns, largest pivot first. This preserves
its class in the target. The remainder is unique because every nonzero
sum of those columns contains its largest pivot. Thus the cycles on
the remaining edges represent the image exactly once. Reducing their
edge boundaries on vertices gives a basis of cycles. Each dependency
introduces a distinct last edge, and eliminating such edges from any
cycle leaves only independent columns, hence the zero chain.

For the historical loss the filling is just the face
{553, Cyril12, Gregory101}. The [independent check](../../tests/test_warrant_triangle_map.py)
shows why we must also look beyond that face. As in John’s example,
joining a fourth vertex to all three sides of a bare three-sided loop fills it
by cancellation of the spokes. Joining it to only one vertex leaves
the class intact.

### Does the triangle fill if we keep the proofs distinct?

On our reading, Gregory’s Letter 101, Cyril’s Twelfth Anathema,
and Constantinople II (553) all establish the Word’s suffering.
If we count agreement on that conclusion alone, their triangle
fills and all three sides remain. Can we see the same filling
in a drawing with one point for each proof?

Cyril joins a direct attribution of suffering (B) to the inference
from crucifixion (C). Gregory joins B to the affirmation of a human
mind (E), and the council joins C to E. If we identify B with C,
the edge BC disappears. The other two sides of BCE trace the same
edge twice and cancel over $\mathbf F_2$.

Instead we keep a separate vertex for each conclusion paired with
a minimal set of premises that a witness supplies. Cyril’s Second
Letter (431) adds two more points. F is the argument for suffering
from the child’s suffering and identity with the Word, and H is
the child’s human birth from Mary. Chalcedon (451) joins H to E.

To count agreement on conclusions, we gather all the witnesses
who reach each conclusion and assign that whole group to each
proof of it. A witness that reaches the Passion now appears at
all three copies B, C, and F, whichever argument it used. This
enlarges the incidence relation while leaving the individual
readings intact. On documents the new faces express agreement on
a verdict, so the [nested Dowker theorem](#which-proofs-travel-together)
gives the same inclusion ranks on the two sides.

On grounds the maximal faces are BC, BE, CE, EH, and FH. The last
edge would be lost if we kept only maximal groups of suppliers,
since the sole supplier of F also supplies H. On verdicts the
maximal faces become BCEF, BCFH, and EH. Gregory, for instance,
reaches the Passion directly and supplies a human mind, so BCE
now bounds a single triangle inside BCEF. The Second Letter now
joins H to B, completing the new rim HEB. Its edge EH still lies
in no triangle, which rules out any filling. This accounts for
both dimensions being one while the image has dimension zero.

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

Citing 553 for both sides of the triangle takes us from the
human mind in Anathemas 4–5 to crucifixion in Anathema 10. Keep
the Second Letter, Chalcedon, Gregory, and XII fixed, but divide
the [mapping of 553](../../sources/06-one-nature/case.json) into six
witnesses covering Anathemas 1, 2–3, 4–5, 6, 7–8, and 10. Which
passages must a reader cite together to recover the circuit?

In the [drawing used for mergers](#which-loops-survive-a-merger)
the four fixed witnesses trace the path F–H–E–B–C. The Second
Letter joins its argument for suffering to birth, Chalcedon joins
birth to mind, Gregory joins mind to direct suffering, and XII joins
direct suffering to crucifixion. The separate council passages add
no edge. Of the groups from 4–5 through 10, only 4–5 and 10 need
to travel together to supply EC and close E–B–C–E.

Now grant the suffering described in [Anathema 3](#what-did-the-council-itself-say)
directly in the group 2–3. While that group stands apart, it adds
only another supplier of B. Joining it to either end of EC alone
would repeat an edge already supplied by Gregory or XII. Joining
it to both supplies the entire face EBC. Thus the grounds loop
exists exactly when 4–5 and 10 belong together and, on this fuller
reading, 2–3 remains outside their block. Reading the council as a
whole gives us good reason to include what the miracle worker
endured, removing the loop even with XII intact.

Follow the [circuit of witnesses](../../tests/test_warrant_grounds_7.py)
from Gregory to XII to the block from 4–5 through 10 and back.
Adding 2–3 preserves all three sides on either reading. In the
registered record only XII and the enlarged block supply crucifixion,
their sole common ground here. Their edge occurs once on the rim
and in no triangle, ruling out every filling. On the fuller reading
all three grant suffering directly, so one triangle fills that
same rim.

Even on the narrower reading all three reach the verdict that the
Word suffered, so passing to verdicts fills this circuit too. The
rank of one on verdicts at both mergers comes from a different
circuit. Gregory can take the council’s place in the triangle with
431 and 451, and the birth edge 431–451 still has no third supplier.
For this smaller drawing we identify F, B, and C as one verdict,
leaving just the three sides between suffering, birth, and mind.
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

A single circuit can have a more complicated image. Map six
successive vertices to $x,y,z,x,u,v$. Filling $xyz$ leaves the
loop through $u,v$ unexplained. Given a simple circuit once in
cyclic order, `map_cycle(source, target, vertex_map, vertices)`
therefore reduces the **whole** image chain against the target
triangle boundaries. A zero remainder gives a filling by the
triangles used, here both faces once $xuv$ is available. Complete
cancellation gives the empty filling. A missing source side gives
`absent`.

For a nonzero remainder mark its leading free edge and no other
free edge. Assign marks to pivot edges in increasing order so each
reduced boundary has even parity. Its other edges are smaller, so
each choice is forced. The marks then pair evenly with every
boundary and oddly with the original image.

### Which agreements connect birth to mind?

Chalcedon (451) shares the child’s human birth from Mary with
Cyril’s Second Letter (431) and the Word’s human mind with
Constantinople II (553). Can we get back from the council to the
letter by a chain of shared arguments for suffering?

From 553 we can reach Cyril’s Twelfth Anathema (XII) by the
inference from crucifixion, then Gregory’s Letter 101 by the direct
attribution of suffering. But Gregory, like the council, affirms
the mind. Once agreement on conclusions suffices, those three
witnesses form a filled triangle on suffering. For a class to
survive that change, some chain of shared proofs of suffering
must connect a witness to the mind with a witness to the child’s
birth.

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
contact’s vertices, zero-based component index in $X$, and side.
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
we can see where the return path breaks. On suffering, the filled
simplex on 553, Cyril XII, and Leo meets the edge from Cyril XII
to Gregory only at XII. This component has no internal loop.
Its two contacts, Gregory and 553, both lie on the mind side.
The only witness to both suffering and the child’s birth is 431,
isolated on its own proof of suffering. The two mind contacts pair
off to give the class that dies, while the birth contact has no
partner until we pass to verdicts. This accounts for both the
one-dimensional kernel and the one-dimensional cokernel.

Of the five witnesses on the two rims, losing 431 or 451 breaks
the verdict loop at the birth edge. Losing any of the other three
breaks the grounds loop. Yet we can dispense with 553 on verdicts
because Gregory’s Letter 101 supplies both [the mind and, on the
registered reading, the Passion](../../sources/12-gregory/case.json).
The route 431–451–Gregory–431 closes on suffering only when
conclusions suffice.

Even before the deletion the routes through Gregory and 553 represent
the same verdict class. Gregory shares the mind with 451 and 553
and suffering with 431 and 553. Adding those triangle boundaries
cancels Gregory–553 and leaves exactly the difference of the routes.
Reading [Gregory’s adjective](../../sources/catalog.json#L176-L190)
as capacity alone removes the substitute by withholding the event.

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
joins suffering, mind, and birth. It requires 431 for suffering with
birth, 451 for birth with mind, and either Gregory or 553 for mind
with suffering. No witness supplies all three. Whenever BCE exists
on grounds, it bounds on verdicts. In the drawing that retains the
separate labels, Gregory and 553 each supply the whole face BCE.
Thus **a selection loses one loop and gains another exactly when
it contains 431, 451, 553, Gregory, and Cyril XII**.

This accounts for [every restriction](../../tests/test_warrant_grounds_12.py)
of the registered collection. Of the remaining witnesses, 382 and
681 carry only E, `Leo28` carries only C, and fourteen carry none of
these proofs. A single label adds no edge on grounds and represents
only one conclusion on verdicts. Restoring any combination of the
three therefore leaves both circuits and the fate of the first
unchanged, even when some of the five are missing.

Keep 431, 451, 553, and Gregory, but put Leo in place of XII.
The dimensions of grounds, verdicts, and image in first homology
are then $(0,1,0)$. Suppose the [language of suffering in Letter 28,
V](../../sources/04-ephesus/README.md#L16-L21) itself attributes the
event to the Son, where our reading uses it only to identify the
human respect of the crucifixion. Leo already reaches that conclusion
by the editor’s rule `cross`, so his closure stays fixed. Giving him
both premises supplies BC and changes the dimensions to $(1,1,0)$.
On this reading either Leo or XII can supply BC, giving exactly two
minimal selections. Keeping both would hide the difference between
the readings, since XII already supplies the edge.

Even on the fuller reading of Leo, the path through him connects
Gregory to 553, two witnesses to the mind. It still leaves 431
isolated on suffering. What would let us cite the Second Letter
and Gregory for the Passion on the same grounds?

We return to all 22 registered records and change only 431. Suppose
we grant the Word’s suffering in the flesh directly there. The
[local mapping of Cyril’s Second Letter, §2](../../sources/04-ephesus/case.json#L8-L19)
attributes suffering to the child and draws on the union passage to
identify him with the Word. To justify the extra grant we would need
to show that the suffering passage itself attributes the event to
the Word in that respect. The [catalogued Greek excerpt](../../sources/catalog.json#L96-L109)
concerns the origin of divinity in the closing discussion of Mary’s
title. It cannot settle how §2 names the sufferer.

On that reading 431 shares a direct premise with Gregory and Cyril XII.
All three contacts now lie in one component of $X$. We can go from
431 to 451 on birth, from 451 to Gregory on mind, and back to 431
on suffering, each time on common grounds. Pairing 431 with Gregory
thus gives a class that survives, while the Gregory–553 pair still
dies. The dimensions of source, target, and image become $(2,1,1)$
although every individual conclusion stays fixed.

### What would we have to read differently?

Even if we credit Cyril’s Second Letter (431) with a direct
attribution of the Word’s suffering, can we cite Gregory’s Letter
101 on the same ground? Gregory’s adjective describes Christ as
capable of suffering in the flesh. To credit him with the event
we need more than the adjective.

We now set aside the extra premise at 431. The same difficulty
arises when we cite Gregory alongside Cyril’s Twelfth Anathema
(XII). Cyril also affirms that the Word was crucified in the flesh.
Could we cite Gregory alongside Leo’s Letter 28 and the Second
Council of Constantinople (553) for that argument?

In the Apôtre extract from [Letter 101](https://www.apotre.org/livres/gregoire-nazianze-lettre-cledonius/grc)
Gregory anathematizes anyone who fails to worship *τὸν ἐσταυρωμένον*,
“the Crucified”. The title presupposes a crucifixion. To grant
K, `crucified(word,human)`, we would have to identify the object of
worship with the Word and carry over the distinction in
[`gregory-passion`](../../sources/catalog.json#L176-L190),
*παθητὸν σαρκί, ἀπαθῆ θεότητι*. The contrast locates the capacity
to suffer in the flesh. Whether it also governs the event evoked by
the title depends on how the letter connects the two passages.
The [registered reading of Gregory101](../studies/12-gregory.md#who-suffered)
already grants P, `suffered(word,human)`, directly. It leaves K open.

Leo names the subject, but the force of the verb is in dispute.
In Latin Wikisource’s [Letter 28 to Flavian, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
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

Keeping K for Leo lets us [isolate a different choice](../../tests/test_warrant_control_gregory.py).
Since `cross` already yields P, granting P directly from the ensuing
language of suffering preserves every conclusion, even
[after pooling with any other text](theory.md#which-distinctions-between-presentations-matter-under-which-operations).
We can now cite both Leo and Gregory for P directly. Giving Gregory K instead
changes his answer about crucifixion from `OPEN` to `SUPPORTED` and
lets him join Cyril XII and 553 in deriving P from K.

In the registered reading five witnesses affirm P. Six of their ten
pairs lack a common proof. [Comparing the pairs](../../tests/test_warrant_grounds_6.py)
shows how that number can fall to four either by losing agreements
or by gaining arguments.

If *dicitur* merely reports the crucifixion, Leo ceases to agree
on P with the other four witnesses. Two of those pairs had lacked a
common proof, the ones linking Leo to 431 and to Gregory. The other
two **lose** a common proof, since Leo can no longer appeal to K
alongside Cyril XII or 553. If instead we keep Leo’s attribution
and grant Gregory K, all ten pairs still agree on P. Two **gain** a
common proof, Gregory with Leo and Gregory with 553. Gregory already
shared P itself with Cyril XII, so a second route adds no new pair.

With Gregory’s hypothetical K in place, omit *παθόντα σαρκὶ*,
“having suffered in flesh”, from the summary of
[Anathema XII](../../sources/catalog.json#L126-L140). Gregory, Cyril,
Leo, and 553 can still appeal to crucifixion. But Gregory alone now
grants P. Restoring the clause gives exactly one pair, Gregory and
Cyril, a shared proof independent of the cross.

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

A demand that the passage name its subject bears differently on
the two letters. Leo’s *Filius Dei* meets it if we identify the Son
with the Word. Accept *dicitur* as an attribution and take its
human respect from the ensuing contrast, and Leo retains K, hence
P by `cross`. [Gregory’s two adjectives](../studies/12-gregory.md#who-suffered)
name no subject. If we decline to supply the Word for either,
both human and divine suffering remain `OPEN` in this fragment.
Of the four pairs sharing a proof of P, only Gregory and Cyril XII
lose theirs. Leo, Cyril XII, and 553 still share K, and each agrees
with 431 on P without sharing its proof.

Even if we take Gregory to be describing the Word, capacity in
the flesh need never be exercised, whereas incapacity in divinity
rules out the event. On this reading we still withhold P but
restore the denial `!suffered(word,divine)`. Divine suffering is
now `OPPOSED`. Restoring that denial alone leaves every comparison
about human suffering unchanged.

Now read Leo’s *dicitur* as a report alone. Withdrawing K costs
two further pairs their common proof, Leo with Cyril XII and Leo
with 553. Only XII and 553 retain one. Their separate agreements
with 431 are the only two left on conclusions alone, since neither
shares the Second Letter’s argument from the suffering of Mary’s
child and his identity with the Word. The fall from three such
agreements to two records the loss of Leo’s agreement with 431.
No one has acquired a new reason to agree.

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

Granting the child a mind leaves us without a rule for attributing
it to the Word, while adopting the rule alone leaves us without
its second premise. Neither omission yields a denial. Together
the premise and rule fill the triangle on conclusions. Yet on
grounds even the side 431–553 is still absent. Cyril and the
council already reached the Passion by different routes, one from
the child’s suffering and the other from crucifixion. Their new
agreement about the mind repeats that difficulty.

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
mind, and suffering, the last two rows leave one independent loop on
grounds, represented by Gregory, Cyril XII, and 553, and none on
conclusions. The **face on common grounds** distinguishes the readings.
Neither the child’s birth, absent at 553, nor the Word’s suffering,
absent at 451, can supply it. The direct attribution at 431 fills that
face without settling the separate dispute over Gregory’s title.

### What does Gregory’s title add if the council already affirms suffering?

If [Anathema 3](#what-did-the-council-itself-say) warrants suffering
(P) directly, the Gregory–XII–553 triangle already fills. To see
what “the Crucified” could still contribute, set aside that face
but keep all three sides. Can we fill the rim another way?

The [eight comparisons](../../tests/test_warrant_grounds_4.py) vary P
at 553, crucifixion (K) at Gregory, and the mind at 431 independently,
keeping Leo’s sole premise K fixed. Across the 22 records the rim
generates the only independent loop on grounds of birth, mind, and
suffering precisely when both P at 553 and K at Gregory are withheld.
Either addition fills the triangle, but only Gregory’s K lets Leo
join each pair on crucifixion. Those three faces through Leo can
replace the original face. Without Gregory’s K no remaining triangle
covers Gregory–XII. Reading *dicitur* as report alone would deprive
Leo of his one premise for this alternative.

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

The distinction between setting aside a face and losing a witness
matters especially for Leo. Discarding the tetrahedron would also
remove the three faces we need. In the [named circuit checks](../../casaubon/agreement.py),
`cycle_filling`, `cycle_cocycle`, and `verify_cocycle` exclude only
the unordered triples in `exclude`, keeping every edge and all
other triangles from every facet. The last two checks find or
verify marks against the retained triangles.

For `cycle_filling` the vertices trace the rim once in order, the
last joined back to the first. A missing edge gives `absent`.
Otherwise the bare rim has just one nonempty cycle, since taking
one edge forces the other at each vertex. Any nonzero kernel
generator therefore gives a `boundary` with an explicit filling.
A zero kernel gives `nonzero` under those exclusions. The
[tests](../../tests/test_warrant_grounds_4.py) verify the filling by
cancelling pairs of edges. Whether 382 or 681 appears in it tells
us nothing about the historical priority of either proof.

### Can a change of reading remove just those two triangles?

We could set aside both triangles on Gregory–XII while keeping
all six agreements among Gregory, XII, 553, and Leo. An editor who
withdraws a premise loses every use of it. If the three sides
through [Anathema XII](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
Gregory, and 553 must remain, which other sides would that cost?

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
side also costs the triangle through Gregory, Leo, and 553. In general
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

Withdrawing a whole witness takes away every face containing it.
We might expect the loss of so many possible fillings to reopen
the loop. The [contact test](#which-agreements-connect-birth-to-mind)
cannot settle every case, since granting the mind at 431 puts one
witness on all three questions. The [simplex attachment argument](#which-loops-survive-a-merger)
still applies, now to simplices of witnesses. Whenever the next
simplex meets the preceding union in a simplex or the empty set,
the intersection has zero reduced zeroth homology, so no new first
homology arises. Restricting the witnesses leaves each such
intersection a smaller simplex or the empty set.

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

For the child’s birth, mind, and suffering the grant supplies the missing side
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
for the Word’s human birth, the denial of birth in divinity, and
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
denial of divine suffering, and *Christotokos*, then admit *Theotokos*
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
from the birth of the child, his identity with the Word, and the Word’s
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

If we omit Mary’s title, *Theotokos*, from the record of Gregory’s
Letter 101, we lose one of the letter’s conclusions. Omitting the
Word’s suffering from Cyril’s Twelfth Anathema has a different
effect. We can still infer suffering from crucifixion, so we keep
all of Cyril’s conclusions. But Gregory’s record lacks crucifixion.
On our reading of the wider letter, Gregory shares Cyril’s direct
attribution of suffering. Losing that side breaks their circuit
with Constantinople II (553), which shares crucifixion with Cyril
and Mary’s title with Gregory. Can we name a circuit that survives
**every** way of recording the same conclusions?

An exact presentation gives each witness $d$ a set of direct
premises from which we recover exactly its signed closure $C_d$,
the full set of affirmations and denials it establishes. Under
the registered readings and rules the [least presentation theorem](alternative-grants.md#when-is-a-shortest-record-unavoidable)
gives each witness indispensable premises $R_d$. Every exact record
lies between $R_d$ and $C_d$, and every intermediate set works.
Across the 22 witnesses that leaves 66 independent choices.

Fix the questions and witness labels. Look for the circuit at the
least end, where it is hardest to supply all its sides. Look for
a filling at the full end, where every shared verdict counts as a
common premise. These two checks suffice because enlarging the
grants preserves every proof and hence every triangle in a filling.
In the terms of the [monotone observation argument](theory.md#can-we-still-tell-whether-the-witnesses-share-a-proof-of-the-title),
once the circuit exists, **having a filling** is monotone even
though the number of independent loops can rise or fall.

More generally, let $h:X\to Z$ carry cycles to cycles and boundaries
to boundaries. A cycle $z$ in $X$ has nonboundary image in $Z$ **if
and only if** its image in $Y$ is a nonboundary for every factorization
$X\xrightarrow{f}Y\xrightarrow{g}Z$ of $h$ by such maps. Indeed, a
filling of $f(z)$ would make $g(f(z))=h(z)$ a boundary. A filling
of $z$ is ruled out for the same reason. For the converse take $Y=Z$,
$f=h$, and $g$ the identity. In our case the inclusion from the least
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
alongside Constantinople II and III, Gregory, and Cyril XII. Keep the questions
about the Word’s suffering and human mind, and ask also about two
natural wills and the denial of division (`!divided`). Cairo agrees
with [681](../../sources/07-wills/README.md) on the count of wills and
with [553, Anathemas 4–5](../../sources/06-one-nature/case.json) in
rejecting division. The councils agree on a human mind. Even on the
full record no third member of these five shares the count with Cairo
and 681, their only common answer among the four. No filling can
therefore cover that edge.

The [five-witness calculation](../../tests/test_warrant_grounds_2.py)
finds the Cairo circuit on the least and registered grounds alike.
The count rises from one to two and falls back to one because the
Gregory–Cyril–553 circuit lacks a side at the least end, survives
in the registered record, and fills at the full end. Reading Gregory’s
adjective as capacity alone would change his conclusions and take
us outside this interval while leaving the Cairo circuit intact.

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

When the full closures stay fixed, the endpoint image consists
precisely of the full classes that admit a single representative
throughout. Such a cycle must occur at the least end, and the
factorization argument keeps every nonzero image nonbounding along
the way. Several circuits can represent that class.

Equal counts at two stages offer no such assurance. In the birth
comparison, recording suffering directly at 553 fills the old loop
while 431 still lacks a common proof of suffering with 553. Between
two counts of one the count falls to zero. The image list for the
registered inclusion into the full record is empty. That inclusion
only adds premises. An editor revising a summary may also withdraw
one in the course of the same revision.

### Can two editors trace the same loop through opposite edits?

Consider two changes at [Constantinople II](../../sources/06-one-nature/case.json).
Omit the title *Theotokos* from Anathema 6 and the Word’s human
birth and divinity still establish it. Enter the sufferings described
in [Anathema 3](#what-did-the-council-itself-say) and we make explicit
what we already infer from crucifixion. Neither edit changes an
individual conclusion. Their order determines which agreements we
can follow through the intervening record.

Restrict the comparison to Gregory–Cyril XII–553–1994–Gregory on
suffering and the Marian title. The outward path through XII uses
Cyril’s two clauses. The return through the [1994 declaration,
“Union and Marian titles”](../../sources/04-ephesus/case.json)
is the detour that survives the loss of Anathema 6. The declaration
shares the argument from birth and divinity with 553 and the title
itself with Gregory, who lacks the premises for that inference.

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

In the [four-witness comparison](../../tests/test_warrant_grounds_10.py)
only the Gregory–553 diagonal belongs to both ends but is missing
from $L$. At $A$ Gregory lacks crucifixion, so the pair share only
the title from Anathema 6 as grounds for agreement. At $B$ Gregory
lacks the premises for inferring the title, so the pair share only
suffering from Anathema 3. Both reach both conclusions throughout,
yet the diagonal remains absent from $F$. The dimensions are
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
humanity, that the child is the Word, and that the Word is divine.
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

Both rival readings of Gregory remove the discrepancy. Read
[Gregory’s adjective](#what-the-editor-can-change) as capacity alone
and keep the denial of divine suffering and the Marian title.
We lose his side with Cyril. All four loop counts fall to zero and
neither change of premises nor change of claim recovers a pair.
If the event evoked by [“the Crucified”](#what-would-we-have-to-read-differently)
also carries the qualification “in the flesh”, Gregory,
Cyril, and the council share crucifixion throughout. Their triangle
already fills at $A$, where the triangle through 1994 fills the rest
of the square. Only the intervening reading tested here, granting
suffering but leaving crucifixion open, gives one loop at both ends
and at $L$ and none at $U$. Agreement between the two paths cannot
decide how far the qualification extends.

### When does a constant count suffice?

In the four-witness comparison the endpoint counts agreed, but
the fuller record exposed the loss. Suppose the first Betti number
is constant at **every** exact presentation. Then every inclusion
between comparable records induces an isomorphism on first homology.

The proof uses the freedom to add individual grants in any order
within the full interval of exact presentations. Starting at the
least record, enter each consequence at all witnesses that derive
it before entering any of its prerequisites as optional grants.
Acyclicity permits this reverse order.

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

When counts vary we can still follow a particular argument.
Consider the closing side of a circuit involving two witnesses
who agree that the Word was born of Mary in his humanity. For the
[1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
we record that attribution directly under “Union and Marian titles”.
For [Cyril’s second letter (431), on union and birth](../../sources/04-ephesus/case.json#L4-L23),
we infer it from the child’s human birth and his identity with
the Word. We can isolate the effect of that inference by keeping
two sides fixed and changing the question that closes the circuit.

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
child’s birth first, mind second, and suffering third, the cut marks
only 431–451. On grounds 431 has no other edge, so no cycle can use
the mark, even though Gregory, Cyril XII, and 553 form a loop. On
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
120, 78, 6, 4, 4, and 1. Only here does a single witness occupy each
corner. How much does that distinction owe to the limits of the
[excerpt](../../sources/13-procession/README.md)?

The excerpt concerns the Spirit alone. Our local account of the
[wider creed](https://www.ccel.org/creeds/athanasian.creed.html)
describes the Son as begotten **of the Father’s substance**.
Recording only `begotten(word,father)` loses the qualification about
substance, which this vocabulary cannot express separately. In the
[comparison across all 22 records](../../tests/test_warrant_control_scope.py),
generation adds exactly one conclusion to the creed’s closure.
Yet every vertex, edge, and triangle for each of our three questions
stays fixed on the least, direct, and full records. The same circuit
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

When can we cite a group of passages for the same assertion on
the same grounds? For each witness $d$, let $D_d$ be the premises
we attribute to it directly. Write $C$ for deductive closure, which
adds everything the rules let us infer. We first take the premises
common to a nonempty family $\sigma$ of witnesses, then ask whether
they establish the affirmation or denial $q$. This gives the following
criterion for membership in the agreement complex $K_q$.

$$
\sigma\in K_q \quad\Longleftrightarrow\quad
q\in C\left(\bigcap_{d\in\sigma}D_d\right).
$$

A proof here means a sufficient set of common premises under the
shared rules. It may consist of a single direct assertion. Each
minimal sufficient set yields a simplex on its suppliers. Taking
their union gives $K_q$. For two assertions $p$ and $q$ we use
$K_p\cup K_q$, where each face must have a common proof of at least
one question. The intersection $K_p\cap K_q$ requires both.

For the Word’s suffering in the flesh ($P$), Mary’s title Mother
of God ($T$), and Christ’s human mind ($M$), the maximal families,
or **facets**, describe the entire calculation. Each set in braces
includes the filled simplex and all its faces. The numbers identify
documents by date. In particular, 431 denotes Cyril’s Second
Letter, 451 Chalcedon, and 553 Constantinople II.

| Assertion | Maximal families with a common proof |
| --- | --- |
| $P$ | {431}, {Gregory101, Cyril12}, {Cyril12, Leo28, 553} |
| $T$ | {431, 451}, {Gregory101, 553, 681, 1994} |
| $M$ | {382, 451, Gregory101, 553, 681} |

For $P$ the edge and the filled triangle meet only at Cyril12,
and 431 stands alone. For $T$ the two simplices are disjoint,
and for $M$ there is just one simplex. None of these complexes
has a loop. For any two of these assertions $p,q$, both individual
first homology groups therefore vanish. Exactness of the
Mayer–Vietoris sequence over $\mathbf F_2$ gives

$$
H_1(K_p\cup K_q)\cong
\ker\left[H_0(K_p\cap K_q)\longrightarrow
H_0(K_p)\oplus H_0(K_q)\right].
$$

Each component of the intersection maps to the two components
containing it. For $P$ and $T$ the intersection consists of three
isolated vertices, Gregory, 553, and 431. The first two belong to the
same component on each side, so their columns coincide. The column
for 431 is independent. For $P$ and $M$ only Gregory and 553 occur,
again with identical columns. In either case there is exactly one
relation. The witnesses can travel between Gregory and 553 by a chain
of agreements on either question separately, yet no chain preserves
both agreements at once.

The [implementation](../../casaubon/agreement.py) also computes the
rank directly. Write $E$ for the edges, $\partial_1$ for the map
sending each edge to its endpoints, and $\partial_2$ for the map
sending each triangle to its three edges. Over the field of two
elements, the common dimension of first homology and cohomology is
$|E|-\mathrm{rank}(\partial_1)-\mathrm{rank}(\partial_2)$.
Adjoining the three-edge cycle to the triangle boundaries raises
their rank precisely when the cycle survives. An
[independent test](../../tests/test_agreement_topology.py) reconstructs
the faces by closing intersections of actual grants, then repeats
the calculation for every pair under all 64 combinations of four
withdrawals and two additions. We can withhold the title at 553
or 1994 and suffering from Cyril XII or Gregory. We can add the
title to Cyril XII and suffering at 553. The trials with John of
Damascus in the [documentary scale check](../../tests/test_presentations.py)
each start with the unmodified collection.

For a simple perimeter given once in cyclic order,
`cycle_cocycle(facets, vertices)` uses the marking argument for
mapped circuits. Reduce by triangle boundaries, cancelling the
largest edge whenever it leads a basis column. An absent perimeter
or a zero remainder gives `None`. Otherwise mark the largest
remaining edge, which leads no column. Visit leading edges in
increasing order, marking each if its column so far has odd parity.
All other edges in that column are smaller, so its parity stays
even thereafter. Only the initial mark meets the remainder, and
adding back boundaries preserves that odd parity.

The list need not be shortest. To check the two marks for IV.7
alone or the four for both chapters separately, we can dispense
with the basis entirely. `verify_cocycle(facets, vertices, marks)`
checks that the perimeter exists, the marks are distinct edges, and
their number is odd on the perimeter and even on every triangle
in every facet.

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

The order and form in which we list witnesses should make no
difference to this argument. The functions `betti1`, `comparison`,
`triangle_class`, and `incidence` accept finite iterables of facets,
each a finite iterable of hashable, mutually sortable document
labels. Either level may be read just once. By saving both levels,
`betti1` counts edges and triangle boundaries from the same evidence.
Otherwise counting edges could exhaust the input and leave even the
[single shared-essence triangle](../../tests/test_warrant_control_scope.py)
apparently unfilled.

Sorting the labels in `comparison` gives each edge a single ordered
pair of endpoints. Keeping only maximal nonempty sets on each side
also preserves every nonempty face of the two complexes, hence of
their union and intersection, since every discarded nonempty set
lies in a retained facet. For example, the [title rule](../../casaubon/corpus.py)
lets 553 and [1994](../../sources/04-ephesus/case.json) infer the title
from the Word’s divinity and human birth from Mary. Their edge
remains among the direct suppliers even when the table omits the
second proof. In the [Passion and title example](../../tests/test_warrant_triangle_map.py)
the three isolated witnesses in the intersection still give one
relation, even when both collections arrive as iterators.

What remains of that relation if we read only Gregory, Cyril XII,
553, and Leo? A shared proof still belongs to every smaller group of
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
the filled Passion triangle on Cyril, 553, and Leo. The local count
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
the pictured witnesses from the full count. All eight choices of
redundant grants leave the same inventory of verdicts. Imagine
having only that inventory when we come back to Cyril’s **and**.
We could still say that Cyril and Gregory agree that Christ suffered.
We could no longer tell whether the summary gave us the same grounds
to cite in both. A [proposed independent reading test](reading-test.md)
asks how well that distinction travels to a different passage.
