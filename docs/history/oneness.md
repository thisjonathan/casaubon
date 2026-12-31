# When the Son prays that others may be one

“That they may be one, just as we are one.” In John’s Gospel the
Son asks the Father for unity among believers. For Athanasius,
the Son’s own unity with the Father means that they share the
same divine nature. How much of that claim carries over to the
people for whom he prays?

## Which way does the comparison run?

In [III §17](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L789-L820)
of *Against the Arians*, the words *οἱ Ἀρειανοί φασιν*
(“the Arians say”) introduce speakers who themselves quote Christ
twice. The edition marks the first quotation “John xvii. 11.” in
the margin and the next “Ib. 20—23”. In the second, Christ asks
*ἵνα ὦσιν ἓν, καθὼς καὶ ἡμεῖς ἕν ἐσμεν* (“that they may be one,
just as we are one”).

Christ also asks that believers may be one in him and the Father.
His words give the speakers grounds for pressing the comparison
in both directions. The dilemma is theirs. If believers are united
to the Father in the same way as the Son, whatever shows that the
Son belongs to the Father’s very being, or essence, must show that
believers do too. Conversely, if believers are
alien to that essence, *ἢ κἀκεῖνον ἀλλότριον εἶναι* (“or he too must be alien”).
We hear the [opponents’ voice](countervoice.md) only through
Athanasius’s polemic and have no independent record here of their words.

In [III §20](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L919-L955)
Athanasius seems to make his own difficulty worse. The Word, his
name for the Son, is *φύσει καὶ ἀληθείᾳ ἓν* (“one by nature and in truth”)
with the Father. Yet of us too he says, in a parenthesis,
*μία πάντων ἀνθρώπων ἡ φύσις* (“the nature of all human beings is one”).
If we already share a nature, what unity is left to ask for?

The Corinthians he mentions could quarrel without ceasing to
share their human nature. What they risk losing is the agreement
Christ asks the Father to foster **among them**. That explains the shift
from what the Son **is** with his Father to what believers
**become**, *ἓν πρὸς ἀλλήλους τῇ διαθέσει* (“one towards one
another in disposition”).

For Athanasius the Son’s unity with the Father is constant because
it belongs to their nature. People whose dispositions can change
need just such a model. On this reading “just as” tells believers
how firmly to hold together. They can imitate the constancy of
the Son’s bond with the Father without sharing that bond. So
even if believers are alien to the Father’s essence, it no longer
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
