# Casaubon

Casaubon applies the methods of analytic philosophy to theological
arguments from late antiquity and the early Middle Ages. It takes
no position on the truth of the doctrines it examines.

Writers often count on their readers to recognize the sense of a
word or supply a missing step in an argument. Centuries later, we
may have several plausible ways of doing so. We use formal logic
to trace what follows from each reading and to see where a few
words make all the difference.

Cyril of Alexandria, for example, says that the
[Word of God](docs/glossary/theology.md#the-word) suffered in the flesh
and was crucified in the flesh. If crucifixion implies suffering,
why keep the first clause?

Even without it, we can infer that Cyril believed Christ suffered.
What we risk losing is a way to see where his argument overlaps
with that of Gregory of Nazianzus.

[Where to start](#where-to-start) · [Who is the “we” in Genesis?](#who-is-the-we-in-genesis) · [Historical readings](docs/history/README.md) · [Research findings](docs/research/README.md) · [Interactive atlas](docs/atlas.html) · [Glossary](docs/glossary/theology.md)

## A triangle of agreements

In [Letter 101](docs/studies/12-gregory.md), Gregory describes Christ
as *capable of suffering* in the flesh. If the wider letter warrants
the stronger reading that Christ *did suffer*, we can cite both
Gregory and Cyril directly for the event. This is where Cyril’s
first clause matters. Without it we would have to infer suffering
from the crucifixion, which Gregory’s selected passage leaves
unmentioned.

The second clause of Cyril’s [Twelfth Anathema](docs/research/agreement-topology.md#three-witnesses-three-grounds)
connects him to a third witness. Both Cyril and the Second Council
of Constantinople affirm the crucifixion. If we take this as our
only evidence for suffering in the council’s text, Cyril shares
one argument with Gregory and another with the council.

Gregory and the council reach the same conclusion by different
routes. To see what they share directly, we can turn to the
question of who was born of Mary. Both call her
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

Each side represents a shared argument, yet no single argument
for either doctrine unites all three witnesses. Even the other
nineteen documents in the collection cannot fill the gap with
smaller triangles.

Of the 2,080 pairs of claims we examined, **only two leave a hole**.
The same triangle appears when we replace Mary’s title with the
claim that Christ had a human mind. In both cases, cutting Cyril’s
first clause erases the side joining him to Gregory.

But were we right to leave suffering implicit in our account of
the council? In [Anathema 3](docs/research/agreement-topology.md#what-did-the-council-itself-say)
the council speaks of the sufferings Christ willingly endured in the
flesh. If we record that affirmation directly, all three witnesses
share it. **Shortening Cyril erases a side, while reading the council
more fully fills the triangle.** Neither edit changes a single
conclusion we draw from any one text.

[The geometry of agreement](docs/research/agreement-topology.md)
explores what happens if we read Gregory more cautiously or include
Cyril’s affirmation of Mary’s title in his First Anathema. In one
[experiment with combining texts](docs/research/agreement-topology.md#when-the-rank-hides-a-change-of-argument),
a loop disappears and a different one forms. Counting loops alone
would miss the change.

<details>
<summary>Try both edits in the interactive atlas</summary>

The [interactive atlas](docs/atlas.html) opens with Cyril’s Greek.
Choosing **Record only crucifixion** and then **Follow this reading
into the triangle** shows the effect of the edit. **Reset** restores
the missing side, and **553 · Anathema 3** fills the triangle.
On GitHub, **Download raw file** saves the whole experiment for a browser.
The [guide](docs/visualize.md) explains how to reproduce the edition.

</details>

## Who is the “we” in Genesis?

A short quotation can hide an argument two authors share. Putting
more of a text into a summary carries a risk of its own, especially
when a speaker answers two different audiences.

In [Genesis 1:26](docs/history/divine-plurals.md), God says “Let **us**
make a human being.” One verse later the narrator switches to the
singular, “and **he** created.” Whatever the history of the wording,
we can trace a second history in the arguments readers built around
those two verbs.

In [*Genesis Rabbah* 8.9](docs/history/divine-plurals.md#what-did-the-visitors-hear),
visitors ask Rabbi Samlai whether the plural implies several gods.
He points to the singular in the next verse. Yet a reader quite
satisfied that one God created humanity might still wonder why God
said *us*.

After the visitors leave, Samlai’s students press him for an answer
of their own. This time he distinguishes the creation of Adam and
Eve from the birth of their descendants, in which a man, a woman
and the divine presence all take part. Does that account of later births
explain the plural in the creation story?

We can [try the reading both ways](tests/test_warrant_adequacy.py).
Only if “let us make” looks ahead to later generations can we
combine Samlai’s replies into an argument that both answers the
visitors’ objection and explains the wording that prompted it.
**Neither reply by itself does both.**

What if the invitation concerns the making of the first human being
alone? Even then, a speaker who says *us* need have no second worker
in mind. In [a passage preserved by Eusebius](docs/history/divine-plurals.md#the-sculptors-self-address),
a sculptor has worked out the proportions of a statue and prepared
the bronze when he says, “Come, let us make.” He is addressing his
own reason. The analogy turns on the double sense of the Greek
*logos*. As the sculptor addresses his reason, God addresses his Word.

[Philo gives other makers a share of the work](docs/history/divine-plurals.md#why-would-a-creator-employ-help),
yet [denies that God needs help](docs/laws/Patterns.md#does-a-maker-need-the-powers-he-employs).
Who is addressed, who acts and whose help is needed turn out to be
three separate questions. They arise again [at Babel](docs/history/babel.md),
when God says “let us descend.”

## When a theologian says “one,” what is being counted?

Readers of Genesis had to decide how many makers a plural implied.
At Alexandria in 362, the bishops faced the reverse problem. They
knew the numbers but had to establish what each party was counting.

One party spoke of one [*hypostasis*](docs/glossary/theology.md#hypostasis)
and another of three. According to [Athanasius’s account](docs/studies/02-hypostasis.md),
each accepted the other’s explanation. Those who said “one” meant
the divine essence shared by Father, Son and Spirit, while those who
said “three” were counting the persons themselves.

The bishops could ask the speakers what they meant. When no such
explanation survives, Casaubon’s [type system](docs/language.md) lets
us try each reading in turn. We can see exactly when the two counts
contradict each other, though we still need the texts to decide
which reading fits the exchange.

The [reader’s glossary](docs/glossary/theology.md) introduces the
terms behind these debates, from *Theotokos* to the difference
between union and [fusion](docs/glossary/theology.md#fusion).

## Where to start

The essays and worked examples can be read on GitHub. Each guide
below follows a different question through the collection.

| A question to start with | One investigation | Where to look next |
| --- | --- | --- |
| What counts as a witness? | [Where should a quotation begin?](docs/history/where-to-begin.md) Reading one paragraph further back breaks a loop of agreement. Reading further still restores it through a different writer. | [The historical question](docs/history/README.md#what-counts-as-a-witness) · [How arguments overlap](docs/research/agreement-topology.md#what-counts-as-one-witness) |
| How does a text acquire a new meaning? | [Why did Christ take the girl’s hand?](docs/history/command-and-touch.md) A passage about the Eucharist becomes evidence in a dispute over how Christ acts. | [Historical readings](docs/history/README.md) · [From Nicaea to Cairo](docs/history.md) |
| When do two speakers disagree? | [One nature or two?](docs/language.md#what-does-one-nature-mean) Three readings of the same phrase put three different questions to a council. | [Studies by question](docs/studies/README.md) · [Glossary](docs/glossary/theology.md) |
| What survives a change of reading? | [When editors disagree](docs/research/observations.md), the two documents that once distinguished every reading may no longer suffice. | [Research findings](docs/research/README.md) · [The mathematics](docs/research/theory.md) |
| What can a proof tell a historian? | [Gregory on healing](docs/laws/Healing.md) shows how the same apparent contradiction can arise from different assumptions. | [Proofs by question](docs/laws/README.md) · [Agda development](agda/README.md) |
| How can I check a claim? | [Augustine’s Latin](docs/README.md#how-does-evidence-travel-from-a-passage-to-a-proof) leads from a phrase about one principle to a particular step in a proof. | [Source index](sources/README.md) · [Python package](casaubon/README.md) |

[All guides and tools](docs/README.md) · [Changelog](CHANGELOG.md)

## Selected studies

Sometimes a calculation suggests **where to read next**. Could Mary’s
title “Mother of God”, together with the union of the Word and humanity,
establish that Christ was one person? Of 231 pairs of excerpts, only the
pairing of Gregory and Vincent yields a new conclusion under that rule.
In [the next chapter of Vincent](docs/history/gregory-and-vincent.md)
we find the argument running the other way. Vincent starts from the
unity of Christ’s person to explain Mary’s title.

How much evidence can a handful of answers conceal? In one experiment,
96 different combinations of proofs yield the same five affirmations. The
[Quotient view](docs/visualize.md#what-can-another-question-distinguish)
shows how further questions separate them.

```sh
python3.12 -B -m casaubon visualize quotient -o positions.html
```

Three further questions from the [research series](docs/research/README.md)
and the case studies illustrate how the choice of evidence matters.

* [Which witnesses distinguish the readings?](docs/research/witnesses.md)
  Two of the 22 fragments suffice for all seven disputed phrases. Keeping
  every distinction after the loss of any one fragment takes five.
* [Can we prove more by reading documents together?](docs/research/theory.md)
  Under the current rules every conclusion already follows from one
  fragment. A proposed inference about the Spirit changes that result
  while leaving each fragment’s answers intact.
* [What is restored in the universal return?](docs/studies/14-restoration.md)
  Does restoring human nature heal each individual will? This exploratory
  study compares three translated passages with a constructed position
  outside the registered dialogues.

| Study | Finding | From text to proof |
| --- | --- | --- |
| [Nicaea and Arius](docs/studies/01-nicaea.md) | A proposition in Arius’s letter reappears under condemnation. A word search alone cannot establish who endorses it. | [What does οὐ ποιηθέντα deny?](docs/studies/README.md#route-1-from-greek-to-a-certificate) |
| [Ephesus](docs/studies/04-ephesus.md) | Cyril can deny that Mary gave divinity its beginning while calling her *Theotokos*. The inference depends on whom she bore. | [Who can prove the title?](docs/studies/README.md#route-2-who-can-prove-the-title) |
| [John, the Quicumque and Augustine](docs/studies/13-procession.md) | Two accounts support procession from Father and Son. Only one of the two readings rules out two principles. | [What does *unum principium* count?](docs/studies/README.md#route-3-what-does-the-latin-count) |

## One question, four answers

The [study of Constantinople III and Cairo](docs/studies/07-wills.md)
illustrates the difference between changing the sense of a word and
introducing new evidence. In the [wills dialogue](sources/07-wills/dialogue.txt),
A and B begin with the same [council clauses](sources/07-wills/README.md).
A takes “one will” to count natural faculties, whereas B understands the
phrase to refer to the will of the acting subject. Only after the two
readings have yielded different answers does B introduce the agreement
of 2014.

| Evidence and reading | Response to “one will” | Reason |
| --- | --- | --- |
| Constantinople III, sense unspecified | `AMBIGUOUS` | The question admits more than one count. |
| A counts natural wills | `OPPOSED` | The text supplies a count of two. |
| B counts personal wills | `OPEN` | The selected clauses supply no such count. |
| B also accepts the 2014 agreement | `SUPPORTED` | The additional text supplies a count of one on B’s axis. |

The council’s silence on B’s question is significant precisely because
the same clauses settle A’s. An answer of `OPEN` describes the limits of
the selected evidence and rules, leaving the writer’s views beyond
those passages undecided.

The first command compares the two meanings against each document
separately, while the second replays the exchange in which the speakers
choose a reading and add evidence. Both run offline with Python 3.10 or
later.

```sh
python3 -m casaubon.readings 'one will' 681 2014
python3 -m casaubon run 07
```

## Three ways to compare

The [mathematical argument](docs/research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains why a complete list of conclusions suffices when we pool
what two texts teach, yet can fail us when we ask what grounds
they share.

* **Common consequences.** A comparison of two documents retains the signed
  conclusions that each supports independently.
* **Pooled premises.** In the [constructed dialogue on the title](docs/studies/10-premises.md),
  the speakers supply different parts of an argument. Together they can
  derive a conclusion that neither reaches alone.
* **Shared patterns.** A relation can hold in two models with different
  witnesses. The [fork and chain experiment](docs/patterns/README.md) studies
  how far a product can be compressed while preserving the existence of
  solutions. In one alignment, three names require four vertices.

<details>
<summary>What makes the product universal?</summary>

The last operation supplies one precise sense of “universal.” For fixed
sorts, relations, names and allowed maps, maps into a product correspond
to pairs of maps into its factors. Passing to the core preserves common
existential conjunctions and can merge distinct assignments. For example,
the diagonal can repeat the choice of one recipient, but it cannot pair
two different recipients. With the inherited projections, a given pair
[may have no mediator](docs/laws/Patterns.md#can-the-diagonal-still-pair-the-two-assignments).
Whenever a mediator exists, its values are uniquely determined by the pair.

</details>

## Evidence and reproducibility

The [historical catalog](sources/README.md#historical-catalog) links Greek
and Latin excerpts to editorial glosses and signed premises.
[Gregory, Athanasius and Eusebius](sources/_texts/first1k/README.md)
can be read alongside the [Greek and Latin texts of John](sources/_texts/README.md)
offline. The Westcott–Hort text and the Clementine Vulgate have
their own provenance, distinct from the editions cited by individual
catalog entries.

The following commands run offline from the repository root with Python
3.10 or newer and the standard library. The [tested inventory](tests/test_passion_sources.py)
covers 13 cases and 22 document keys.

<details>
<summary>Commands for the dialogues, source texts and further investigations</summary>

### The wills dialogue and the two letters

```sh
python3 -m casaubon list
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

| Question | Evidence or tool |
| --- | --- |
| Which premise is responsible for a conflict? | [Counterpositions](docs/studies/11-counterpositions.md) · `python3 -m casaubon run 11` |
| What can a signed denial establish? | [Gregory on healing](docs/studies/12-gregory.md) · `python3 -m casaubon run 12` |
| How do different readings of procession compare? | [Case 13 source notes](sources/13-procession/README.md) · `python3 -m casaubon run 13` |
| How can two proofs be inspected together? | [Offline atlas](docs/atlas/README.md) |
| How does an objection change the available premises? | [Dialogue language](docs/dialogues/README.md) · `python3 dialogue.py` |
| Which patterns survive a change of witnesses? | [Casaubon’s fourth witness](docs/patterns/README.md) · `python3 -m casaubon explore` |
| Where are sources and interpretations defined? | [Case format and workflow](sources/README.md#add-a-case) |

</details>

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
studies, proof notes, sources and executable examples.
