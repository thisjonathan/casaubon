# When the Son prays that others may be one

“That they may be one, just as we are one.” In John’s Gospel the
Son asks the Father for unity among believers. Athanasius takes
the Son’s unity with the Father to mean that they share the same
divine nature. If “just as” carries that meaning over to believers,
has the Son asked that they too share the Father’s nature?

## Which way does the comparison run?

In [III §17](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L789-L820)
of *Against the Arians*, Athanasius introduces an objection with
the words *οἱ Ἀρειανοί φασιν* (“the Arians say”). We hear the
[opponents’ voice](countervoice.md) only through Athanasius’s
polemic and have no independent record here of their words.

The speakers quote Christ twice. The edition marks the first
quotation “John xvii. 11.” in the margin and the next “Ib. 20—23”.
In the second, Christ asks
*ἵνα ὦσιν ἓν, καθὼς καὶ ἡμεῖς ἕν ἐσμεν* (“that they may be one,
just as we are one”).

The speakers have more to go on than the repetition of “one.”
Earlier in the second quotation Christ speaks of the Father
being in him and of himself being in the Father, then asks that
believers may be one **in him and the Father**. Athanasius takes
the Son’s words about being one with the Father and being in him
as evidence that the Son belongs to the Father’s very being, or
essence. If believers too can be in the Father, why withhold the
same conclusion about them?

On Athanasius’s reading, the prayer takes the Son’s unity with the
Father as the model for believers. The speakers turn the comparison round.
They take the way believers become one in the Father as the measure
of the Son’s own unity with him. On that assumption, if the Son’s
words show that he belongs to the Father’s essence, they must
show that believers do too. The speakers take believers to be
alien to that essence and press the other alternative,
*ἢ κἀκεῖνον ἀλλότριον εἶναι* (“or he too must be alien”).

In [III §20](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L919-L955)
Athanasius seems to make his own difficulty worse. The Word, his
name for the Son, is *φύσει καὶ ἀληθείᾳ ἓν* (“one by nature and in truth”)
with the Father. Yet of us too he says, in a parenthesis,
*μία πάντων ἀνθρώπων ἡ φύσις* (“the nature of all human beings is one”).
If we already share a nature, what unity is left to ask for?

The Corinthians whom Athanasius mentions could quarrel without
ceasing to share their human nature. What they could lose was
their agreement with one another. When Athanasius resumes his
sentence after the parenthesis, the change of verb brings out
the difference. Where the Word **is** one with his Father by
nature, believers **become**
*ἓν πρὸς ἀλλήλους τῇ διαθέσει* (“one towards one another in disposition”).
For Athanasius, then, the prayer that believers may be one in
the Son and the Father asks for agreement **among believers**.

Why should a unity the Son can never lose serve as a model for
an agreement the Corinthians may break? Towards the end of §20
Athanasius explains that what belongs to nature stays the same,
whereas our disposition towards one another can change. Because
the Son is one with the Father by nature, the Corinthians have
in him a model of constancy even though they may quarrel again.

On this reading “just as” tells the Corinthians how firmly to
hold together. The speakers in §17 need the comparison to tell
us what makes the Son one with the Father. But the Corinthians
can imitate the constancy of that unity without sharing the
nature that accounts for it. Even if believers are alien to the
Father’s essence, it no longer follows that the Son is too.

## Could the numbers settle the dispute?

In [the earlier argument in §§3–4](../studies/06-one-nature.md#what-does-athanasius-count)
Athanasius names the Father and the Son as the two who share
one nature. How much of that claim could we recover if we knew
only how many persons and how many essences to count?

The [local account of the *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md)
explains how the parties at Alexandria could agree on one essence
and three persons, or personal subsistences. The [Alexandrian study](../studies/02-hypostasis.md#what-did-the-parties-agree-to-count)
varies which counts we credit to the synod while holding fixed
the claim that the Word shares the Father’s essence. Here we
keep both counts and ask whether they commit us to that claim.
We make no assumption about how the speakers of §17 would count.

Neither count names the Word or the Father.
Casaubon’s [rules for exact counts](../../casaubon/corpus.py#L94-L103)
exclude rival totals for the same thing, but no [rule](../../casaubon/corpus.py#L65-L103)
establishes or denies that the Word shares the Father’s essence.
Even a complete list of counts leaves that question `OPEN` in
this fragment.

If we take the second alternative in §17 as an explicit denial
that the Word shares the Father’s essence, the answer becomes
`OPPOSED`. If we withdraw the denial and accept the [mapping under `362`](../../sources/02-hypostasis/case.json#L7-L11),
the answer becomes `SUPPORTED`. The editor supplies
`sameessence(word,father)` directly alongside the two counts.
All answers about the counts stay fixed.

I would use `sameessence(word,father)` alone for the Son’s natural
unity with the Father in §20. It names the two who share an
essence but leaves out the Corinthians. Even `concord` has no
place to name believers and [describes Christ’s wills](../../sources/07-wills/case.json#L16-L21)
in its registered use. To see what the Corinthians can learn
from the Son we need the rest of §20, where the very constancy of
his nature teaches them to preserve an agreement they can lose.

## Reading and checking offline

The short Greek excerpts are unchanged from William Bright’s edition
(1884) as transcribed by Open Greek and Latin,
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)
explains why the reader omits marginal notes. English renderings
are my tentative local glosses. Only local files were consulted,
including the summary for the *Tomus*. The comparison implies no
historical dependence.

```sh
python3.12 -B -m casaubon.patristics arians-3 17
python3.12 -B -m casaubon.patristics arians-3 20
```

`arians-3` is a reader key and supplies no grants. In a fresh
`python3.12 -B dialogue.py` session from the repository root, R
begins without documents, commitments, or readings. R assumes both
counts before `push`. The two assumptions survive `pop`, which
discharges R’s denial that the Word shares the Father’s essence.
R then accepts `362`, which supplies both counts again and affirms
what R had denied.

```dialogue
R + count(essences,one)
R + count(hypostases,three)
R ? sameessence(word,father)
push
R - sameessence(word,father)
R ? sameessence(word,father)
pop
R uses 362
R ? sameessence(word,father)
```
