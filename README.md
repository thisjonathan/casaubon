# Casaubon

Casaubon brings the methods of analytic philosophy to the study of
theological arguments from late antiquity and the early Middle Ages.
It takes no position on the truth of the doctrines it examines.

In his [Twelfth Anathema](sources/catalog.json#L125-L140), Cyril of
Alexandria asks his readers to confess that the
[Word of God](docs/glossary/theology.md#the-word) suffered in the flesh
**and** was crucified in the flesh. Why say both? A historian preparing
a short account of Cyril’s teaching might reasonably omit the first
clause. Anyone who takes crucifixion to entail suffering can supply
what the historian has left out.

Yet the same historian might want to know **on what grounds two
writers agree**. If the second writer speaks of suffering without
mentioning the cross, the very clause we left out of the summary
would have allowed us to cite the two writers together.

We use formal logic to trace what a reader has to supply in order
to follow an argument. We begin with the cost of leaving out a few
words of Cyril’s confession. Then we turn to a difficulty with the
opposite editorial choice. In an ancient commentary on Genesis,
what happens when we put two replies together that the speaker
addressed to different audiences?

The [five introductory studies](docs/research/first-reading.md)
trace these choices through a series of historical disputes. The
[mathematical guide](docs/research/what-survives.md) asks what a
summary must preserve if we want to use it to compare arguments.

[Interactive atlas](docs/atlas.html) · [Reader’s glossary](docs/glossary/theology.md) · [Who is the “we” in Genesis?](#who-is-the-we-in-genesis) · [Further reading](#where-to-start) · [All guides and tools](docs/README.md)

## A triangle of agreements

The difficulty in finding a second witness for Cyril begins with a
single adjective. Gregory of Nazianzus calls Christ
[*capable of suffering* in the flesh](sources/_editions/passages.json#L101-L109).
Does Gregory also say that Christ *did* suffer? In Casaubon’s
**reference edition**, we take the [wider letter](docs/studies/12-gregory.md)
to warrant that reading. On this understanding, both Gregory and Cyril
affirm the suffering itself.

The Second Council of Constantinople gives us a different reason
to cite Cyril. Like Cyril, the council speaks of crucifixion in the
flesh, so we can argue from the cross to suffering on the authority
of either witness. Gregory’s testimony, as we have understood it,
gives us no premise for that inference. Yet Gregory and the council
agree on a further point. Both call Mary
[*Theotokos*](docs/glossary/theology.md#theotokos), Mother of God.

```mermaid
graph TD
    C["Cyril · Anathema XII"]
    G["Gregory · Letter 101"]
    K["Constantinople II · 553"]
    C ---|"Suffering in the flesh"| G
    C ---|"Crucifixion in the flesh"| K
    G ---|"Mary is Theotokos"| K
```

Each side of the triangle stands for an argument available to both
witnesses at its ends. The interior remains empty because no single
argument for suffering or for Mary’s title is available to all three.
If we shorten Cyril’s confession, **every conclusion we can draw
from his testimony alone stays the same**. We can still infer
suffering from crucifixion. But since we cannot make that inference
on the strength of Gregory’s testimony, the side joining him to
Cyril disappears.

Other witnesses might fill the triangle indirectly by supplying
several smaller triangles that cover its interior. In the reference
edition, the loop survives even when we include all 22 documents.
Of the [2,080 pairs of claims](docs/research/agreement-topology.md)
we examined, only one other pair gives rise to a loop. It too involves
suffering, this time alongside Christ’s possession of a human mind.
[Neither loop survives in the parallel edition](docs/research/editorial-invariance.md#two-ways-to-lose-the-same-agreement).

Two quite different editorial decisions can account for that loss.
If we take Gregory’s adjective to establish only the capacity to suffer,
we lose the link with Cyril even when we quote him in full. But the
council’s [third anathema](sources/_editions/passages.json#L65-L73)
also speaks of sufferings that “he” underwent in the flesh. If “he”
refers to the Word, we have reason to count the suffering itself among
the council’s premises. With the wider reading of Gregory still in
place, [all three witnesses now share that premise](sources/_editions/evidence.md#two-ways-around-one-triangle).
One reading removes a side of the triangle. The other fills it in.

<details>
<summary>How the two editions differ</summary>

The [reference edition](sources/README.md) records 114 associations
between documents and premises. The [parallel edition](sources/_editions/alternative.json)
offers alternative readings of [four documents](sources/_editions/index.md).
We can vary each reading independently to find out which choice changes
an argument. When we adopt all four alternatives together, only
[one of 150 dialogue judgments](docs/research/editorial-invariance.md)
changes. The claim that Christ suffered in his humanity, previously
`SUPPORTED` on [Gregory’s testimony](sources/12-gregory/dialogue.txt#L18),
becomes `OPEN` because the selected evidence now warrants neither the
claim nor its denial. The [masked readings](sources/_editions/comparison.md)
are model reconstructions. They cannot establish a consensus among
historians.

</details>

<details>
<summary>How the triangle changes in the interactive atlas</summary>

The [interactive atlas](docs/atlas.html) opens with Cyril’s Greek.
Choosing **Record only crucifixion** and then **Follow this reading
into the triangle** shows which side disappears. **Reset** restores
that side, and **553 · Anathema 3** fills the triangle. On GitHub,
**Download raw file** saves the whole experiment for a browser.
The [guide](docs/visualize.md) explains how to reproduce the edition.

</details>

## Selected studies

So far we have asked what two writers can establish on grounds they
share. What if one writer supplies a premise the other leaves unstated?
Gregory calls Mary the Mother of God, and Vincent of Lérins describes
the union of the Word with humanity. Could we infer from these two
claims that the divine and human acts of Christ belong to one person?

Of the 231 pairs of documents, only [Gregory and Vincent](docs/history/gregory-and-vincent.md)
gain that conclusion when we allow this particular inference in either
edition. We found them by looking for inferences with many precedents
in individual documents but few effects on pairs. In the reference
edition, every inference that ranks first by those criteria singles
out the same two writers. In the [parallel comparison](docs/research/editorial-invariance.md#what-can-a-pool-still-reveal),
inferences involving Vincent and Cyril’s Second Letter tie for first.

The [account of Vincent’s next chapter](sources/_editions/evidence.md#can-marys-title-supply-a-missing-count)
shows that Vincent reasons in the opposite direction. Mary bears
the title *because* Christ was one person **from conception**. Our
proposed inference gives us a count without a date. It leaves open
precisely the question on which Vincent’s argument turns.

## Who is the “we” in Genesis?

With Gregory and Vincent we brought together two statements by
different writers. A conversation reported in *Genesis Rabbah*
raises a subtler question. When one teacher gives two answers to
different audiences, what licenses us to treat them as parts of
one argument?

In [Genesis 1:26–27](docs/history/divine-plurals.md), God says
“Let **us** make,” but the narrator says “**he** created.” According
to the [paraphrase of *Genesis Rabbah* 8.9](docs/history/divine-plurals.md#what-did-the-visitors-hear)
used here, visitors ask Rabbi Samlai whether the plural implies
several gods. Samlai points to the singular verb in the next verse.
His reply gives the visitors a reason to abandon their inference,
but it leaves a question for anyone reading the passage. Why did
God speak in the plural in the first place?

Only after the visitors have gone does Samlai offer his students
an account of human generation. A man, a woman, and the divine
presence all take part in later births. How far this explains the
plural depends on [how we read the invitation](sources/_editions/evidence.md#when-two-replies-make-one-argument).
If “let us make” looks ahead to those births, the two replies together
both answer the objection and explain the wording that prompted it.
If the invitation concerns the creation of Adam alone, an account of
later births leaves that question unresolved.
Even on the more generous reading, **neither reply by itself does
both jobs**. A summary of Samlai’s teaching can thus make his answer
to the visitors seem more complete than it was.

A different explanation of the plural begins in a sculptor’s workshop.
In [a passage preserved by Eusebius](docs/history/divine-plurals.md#the-sculptors-self-address),
the sculptor has worked out the proportions of a statue and prepared
the bronze when he says, “Come, let us make.” He is addressing his
own reason. The analogy turns on the double sense of the Greek
*logos*. As the sculptor addresses his reason, God addresses his Word.

The sculptor’s words take the form of an invitation, although he
needs no second worker. [Philo](docs/history/divine-plurals.md#why-would-a-creator-employ-help)
allows other makers a share in the work, yet
[denies that God needs their help](docs/laws/Patterns.md#does-a-maker-need-the-powers-he-employs).
We can now distinguish three questions that a plural verb alone
cannot settle. Whom does the speaker address, who acts, and whose
help is necessary? All three arise again [at Babel](docs/history/babel.md),
when God says “let us descend.”

## When a theologian says “one,” what is being counted?

A plural can leave us uncertain how many people acted. A singular
can leave us equally uncertain about how many actions to count.
When Christ [commands a girl to rise and takes her hand](docs/history/command-and-touch.md),
Cyril speaks of *one operation*. Maximus the Confessor, reading
Cyril two centuries later, had to explain what made the operation
one. Was Cyril naming the divine power at work in both the command
and the touch, or the union of divine and human activities? We can
agree that the touch gives life and still disagree about which
reading the early works of Maximus support.

The bishops who met at Alexandria in 362 had an advantage over
readers trying to reconstruct such a debate centuries later.
They could ask the speakers themselves what they were counting.
One party spoke of one [*hypostasis*](docs/glossary/theology.md#hypostasis)
and the other of three. According to the
[account of Athanasius’s report](docs/studies/02-hypostasis.md)
used here, those who said “one” meant the divine essence shared by
Father, Son, and Spirit, while those who said “three” were counting
the persons themselves.

Each party [accepted the other’s explanation](sources/_editions/evidence.md#what-did-the-parties-accept-at-alexandria).
That leaves open whether either would have adopted the other’s
formula. Casaubon’s [type system](docs/language.md) gives us a way
to express their distinction. Before two counts can contradict each
other, we have to establish that they count the same kind of thing
in the same respect. When the speakers leave that point unsettled,
we can try each reading in turn and return to the texts to judge
which fits the exchange.

The [reader’s glossary](docs/glossary/theology.md) introduces the
terms behind these debates, from *Theotokos* to the difference
between union and [fusion](docs/glossary/theology.md#fusion).

## One question, four answers

How much can we settle by clarifying a term, and when do we need
another witness? The [study of Constantinople III and Cairo](docs/studies/07-wills.md)
separates those steps in a [dialogue about Christ’s will](sources/07-wills/dialogue.txt).
Both speakers begin with the [same clauses from the council of 681](sources/07-wills/README.md).
For A, “one will” means a single faculty of willing, whereas B
understands it to mean one will belonging to the person who acts. We can see what difference
that choice makes before B brings in the Cairo agreement of 2014.

| Evidence and reading | Response to “one will” | Reason |
| --- | --- | --- |
| Constantinople III, sense unspecified | `AMBIGUOUS` | The question admits more than one count. |
| A counts natural wills | `OPPOSED` | The text supplies a count of two. |
| B counts personal wills | `OPEN` | The selected clauses supply no such count. |
| B also accepts the 2014 agreement | `SUPPORTED` | The additional text supplies a count of one on B’s axis. |

The clauses that settle A’s question leave B’s unanswered. The
verdict `OPEN` tells us how far the selected evidence takes us.
What the council taught elsewhere remains a historical question.

At the end of the dialogue, the speakers combine their evidence
while each keeps the same understanding of “will.” Does it matter
how fully we record that evidence? The [parallel edition](docs/research/parallel-passages.md)
credits both the council and the Catholic–Assyrian declaration
of 1994 with four additional denials, including a denial of division.
The [answers about the wills stay the same](docs/research/editorial-invariance.md#why-the-price-of-losing-a-witness-rises),
yet the council, Chalcedon, and Cairo now share a premise that only
two of them supplied before.

## Three ways to compare

Here again, as with Cyril’s confession, a list of conclusions can
conceal a difference in the grounds for agreement. Whether we need
to recover those grounds depends on the comparison we have in mind.

* **Common consequences.** If we ask whether two writers agree that
  Christ suffered, we can look for that conclusion in each writer’s
  account. We need to know how they reached it only when we ask
  whether they could have made the same argument.
* **Pooled premises.** In the [dialogue about Mary’s title](docs/studies/10-premises.md),
  each speaker supplies part of an argument that neither can complete
  alone. The [mathematical argument](docs/research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
  explains why we can use a complete list of each speaker’s conclusions
  in place of the original premises here. Each list includes the
  premises, so we lose nothing. Nor do we gain anything, since we
  could already derive every item on either list from the combined
  premises.
* **Shared patterns.** Sometimes we recognize the same relation in
  two accounts even though different people stand in that relation.
  The [fork and chain experiment](docs/patterns/README.md) asks how
  small a model can be while still exhibiting all the patterns the
  two accounts share. In one example, representing the relations
  among three names requires four vertices.

<details>
<summary>What makes the product universal?</summary>

The construction begins with a *product*. Once we specify the
sorts, relations, names, and allowed maps, each pair of maps from
a common source to the two models determines exactly one map from
that source to their product. This is the sense in which the product
is universal.

We can often shrink the product to a *core* without changing which
conjunctions of relations have witnesses. But the smaller model may
identify choices that the product kept distinct. A diagonal, for
instance, can repeat a choice of recipient but cannot pair two
different recipients. With the inherited projections, such a pair
[may have no mediator](docs/laws/Patterns.md#can-the-diagonal-still-pair-the-two-assignments).
If a mediator exists, the pair still determines its values uniquely.

</details>

## Where to start

The [five investigations](docs/research/first-reading.md) offer a
route through the historical examples. For readers interested in
what they have in common, the [mathematical guide](docs/research/what-survives.md)
begins with a way to tell when we need more evidence. If two readings
give the same summary but different answers to our question, no
amount of scrutiny of the summary alone can decide between them.
The studies below ask where the missing evidence might lie.

* [Which witnesses distinguish the readings?](docs/research/witnesses.md)
  Two documents suffice for seven disputed phrases in either edition,
  though [only one of the two original pairs still works](docs/research/editorial-invariance.md#what-survives-the-four-replacements).
  To keep every distinction after losing any one document, the minimum
  [rises from five to six](docs/research/editorial-invariance.md#why-the-price-of-losing-a-witness-rises)
  because the council of 681 no longer distinguishes fusion from a count
  of one nature.
* [Where should a quotation begin?](docs/history/where-to-begin.md)
  Reading one paragraph further back breaks a loop of agreement.
  Reading further still restores it through a different writer.
  [Historical essays](docs/history/README.md) · [From Nicaea to Cairo](docs/history.md)
* [What can a proof tell a historian?](docs/laws/Healing.md)
  An objection to Gregory brings the assumptions of his argument into view.
  [Proofs by question](docs/laws/README.md) · [Agda development](agda/README.md)
* [Can pooling teach us more?](docs/research/theory.md#one-theorem-about-all-selections)
  In [both complete editions](docs/research/editorial-invariance.md#what-can-a-pool-still-reveal)
  every conclusion from whole documents already follows from one of them.
  The invented readers above divide individual premises between them.

[Research findings](docs/research/README.md) · [Studies by question](docs/studies/README.md) · [Augustine’s Latin and its proof](docs/README.md#how-does-evidence-travel-from-a-passage-to-a-proof) · [Changelog](CHANGELOG.md)

<details>
<summary>Further studies and three routes from a passage to a proof</summary>

How much evidence can a handful of answers conceal? In one experiment,
96 different combinations of proofs yield the same five affirmations. The
[Quotient view](docs/visualize.md#what-can-another-question-distinguish)
shows how further questions separate them. Even a count of loops can
hide [a change of argument](docs/research/agreement-topology.md#when-the-rank-hides-a-change-of-argument).

* [What is restored in the universal return?](docs/studies/14-restoration.md)
  Does restoring human nature heal each individual will? This exploratory
  study compares three translated passages with a constructed position
  outside the registered dialogues.

| Study | Finding | From text to proof |
| --- | --- | --- |
| [Nicaea and Arius](docs/studies/01-nicaea.md) | A proposition in Arius’s letter reappears under condemnation. A word search alone cannot establish who endorses it. | [What does οὐ ποιηθέντα deny?](docs/studies/README.md#route-1-from-greek-to-a-certificate) |
| [Ephesus](docs/studies/04-ephesus.md) | Cyril can deny that Mary gave divinity its beginning while calling her *Theotokos*. The inference depends on whom she bore. | [Who can prove the title?](docs/studies/README.md#route-2-who-can-prove-the-title) |
| [John, the Quicumque and Augustine](docs/studies/13-procession.md) | Two accounts support procession from Father and Son. Only one of the two readings rules out two principles. | [What does *unum principium* count?](docs/studies/README.md#route-3-what-does-the-latin-count) |

</details>

## Evidence and reproducibility

A reader who doubts a conclusion can often locate the disagreement
by tracing it back to a particular sentence. The [passage guide](sources/_editions/evidence.md)
explains which words we have quoted, what an editor has supplied
from the context, and which premises depend on that interpretation.
The comparisons here draw on the local records. The
[historical catalog](sources/README.md#historical-catalog) links
Greek and Latin excerpts to editorial glosses and to the claims
the editor takes each passage to affirm or deny.

The repository also includes texts of [Gregory, Athanasius, and Eusebius](sources/_texts/first1k/README.md)
and [John in Greek and Latin](sources/_texts/README.md) for offline
reading. The Greek text of Westcott and Hort and the Clementine
Vulgate have their own publication histories. Individual catalog
entries may cite different editions.

The following commands run offline from the repository root with Python
3.10 or newer and the standard library. The [tested inventory](tests/test_passion_sources.py)
covers 13 cases and 22 document keys.

<details>
<summary>Commands for the dialogues, source texts, and further investigations</summary>

### The wills dialogue and the two letters

The readings command compares the two meanings against each text
separately. Running case 07 replays the speakers’ choices in sequence.

```sh
python3 -m casaubon list
python3 -m casaubon.readings 'one will' 681 2014
python3 -m casaubon run 07
python3 -m casaubon source 431 'theotokos(mary)'
python3 -m casaubon source Nestorius 'theotokos(mary)'
python3 dialogue.py --common 431 Nestorius
python3 -m casaubon source Cyril12 'suffered(word,human)'
python3 -m casaubon source Leo28 'suffered(word,human)'
```

### Greek and Latin witnesses

```sh
python3 -m casaubon.library 15:26
python3 -m casaubon catalog ομοουσιον
python3 -m casaubon catalog --document 325 --language la
python3 -m casaubon catalog --case 13
python3 -m casaubon source Quicumque 'proceeds(spirit,word)'
python3 -m casaubon source Augustine5 'proceeds(spirit,word)'
```

### Further investigations

To explore the five affirmations in the Quotient view, save a local page
with `python3 -m casaubon visualize quotient -o positions.html`.

| Question | Evidence or tool |
| --- | --- |
| Which premise is responsible for a conflict? | [Counterpositions](docs/studies/11-counterpositions.md) · `python3 -m casaubon run 11` |
| What can a signed denial establish? | [Gregory on healing](docs/studies/12-gregory.md) · `python3 -m casaubon run 12` |
| How do different readings of procession compare? | [Case 13 source notes](sources/13-procession/README.md) · `python3 -m casaubon run 13` |
| How can two proofs be inspected together? | [Offline atlas](docs/atlas/README.md) |
| How does an objection change the available premises? | [Dialogue language](docs/dialogues/README.md) · `python3 dialogue.py` |
| Which patterns survive a change of witnesses? | [Casaubon’s fourth witness](docs/patterns/README.md) · `python3 -m casaubon explore` |
| Where are sources and interpretations defined? | [Case format and workflow](sources/README.md#add-a-case) |

### Verification

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
python3 -m unittest -v
(cd agda && agda --no-libraries All.agda)
```

The first command replays the dialogues and reports the judgment count.
The second validates catalog links to direct grants and checks generated
Agda text against its inputs. The final command type-checks the proofs
using Agda built-ins. The [proof boundary](agda/README.md#what-the-check-establishes)
describes which claims the certificates cover.

With Make installed, `make test` runs the Python checks and `make verify`
adds Agda. The `make dist` target builds `dist/Casaubon.zip` with the
studies, proof notes, sources, and executable examples.

</details>
