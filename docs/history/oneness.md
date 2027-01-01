# When the Son prays that others may be one

“That they may be one, just as we are one.” In John’s Gospel the
Son asks the Father for unity among believers. Athanasius takes
the Son’s unity with the Father to mean that they share the same
divine nature. If “just as” carries that meaning over to believers,
has the Son asked that they too share the Father’s nature?

## Which way does the comparison run?

In [III §17](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L789-L820)
of *Against the Arians*, the words *οἱ Ἀρειανοί φασιν*
(“the Arians say”) introduce speakers who themselves quote Christ
twice. The edition marks the first quotation “John xvii. 11.” in
the margin and the next “Ib. 20—23”. In the second, Christ asks
*ἵνα ὦσιν ἓν, καθὼς καὶ ἡμεῖς ἕν ἐσμεν* (“that they may be one,
just as we are one”).

The speakers have more to go on than the repetition of “one.”
Earlier in the second quotation Christ speaks of the Father
being in him and of himself being in the Father, then asks that
believers may be one **in him and the Father**. If believers too
can be in the Father, why take such language as evidence that
the Son belongs to the Father’s very being, or essence, and
withhold the same conclusion about believers?

The speakers turn the comparison round. They take the way
believers become one in the Father as the measure of the Son’s
own unity with him. On that assumption, if the Son’s words show
that he belongs to the Father’s essence, they must show that
believers do too. If believers are alien to that essence, the
speakers give the other alternative,
*ἢ κἀκεῖνον ἀλλότριον εἶναι* (“or he too must be alien”).
We hear the [opponents’ voice](countervoice.md) only through
Athanasius’s polemic and have no independent record here of their words.

In [III §20](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L919-L955)
Athanasius seems to make his own difficulty worse. The Word, his
name for the Son, is *φύσει καὶ ἀληθείᾳ ἓν* (“one by nature and in truth”)
with the Father. Yet of us too he says, in a parenthesis,
*μία πάντων ἀνθρώπων ἡ φύσις* (“the nature of all human beings is one”).
If we already share a nature, what unity is left to ask for?

The Corinthians he mentions could quarrel without ceasing to
share their human nature. Athanasius explains what they could
lose when he resumes the sentence after the parenthesis. Where
the Word **is** one with his Father by nature, believers **become**
*ἓν πρὸς ἀλλήλους τῇ διαθέσει* (“one towards one another in disposition”).
For Athanasius, then, the prayer that believers may be one in
the Son and the Father asks for agreement **among believers**.
It is their disposition towards one another that can change.

What makes the Son’s unity with the Father such a good model
for the Corinthians also explains why the comparison fails in
reverse. For Athanasius that unity is constant because it belongs
to their nature. The Corinthians can imitate that constancy
even though they may quarrel again. On this reading “just as” tells
believers how firmly to hold together, but the way they come to
agree cannot tell us what makes the Son one with the Father.
Even if believers are alien to the Father’s essence, it no longer
follows that the Son is too.

## Could the numbers settle the dispute?

In [the earlier argument in §§3–4](../studies/06-one-nature.md#what-does-athanasius-count)
Athanasius distinguishes two who share one nature. Could we recover
that relation from counts alone? The [Alexandrian study](../studies/02-hypostasis.md#what-did-the-parties-agree-to-count)
varies the counts while keeping the relation fixed. Here we can
reverse the experiment.

The [local account of the *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md)
explains how the parties could agree on one essence and three
persons, or personal subsistences. Neither count names anyone.
Casaubon’s [rules for exact counts](../../casaubon/corpus.py#L94-L103)
exclude rival totals for the same thing, but no [rule](../../casaubon/corpus.py#L65-L103)
establishes or denies that the Word shares the Father’s essence.
Even a complete list of counts leaves that question `OPEN` in
this fragment.

Taking the second alternative in §17 as an explicit denial gives
`OPPOSED`. Withdrawing it and accepting the [mapping under `362`](../../sources/02-hypostasis/case.json#L7-L11)
gives `SUPPORTED` because the editor supplies `sameessence(word,father)`
directly. All answers about the counts stay fixed. The trial
attributes neither count to the speakers of §17.

I would use that last claim alone for the Son’s natural unity
with the Father in §20. It names the two who share an essence
but leaves out the Corinthians. Even `concord` has no place to
name believers and [describes Christ’s wills](../../sources/07-wills/case.json#L16-L21)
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
begins without documents, commitments or readings. The two initial
assumptions survive `pop`, which discharges the denial. The final
document supplies both counts again along with the relation.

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
