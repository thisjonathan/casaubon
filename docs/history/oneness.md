# When the Son prays that others may be one

“That they may be one, just as we are one.” If the Son asks the
Father for believers to share the unity he enjoys with the Father,
why should anyone take that unity as evidence of a relation peculiar
to the Son? In the third oration *Against the Arians*, Athanasius
adds a difficulty of his own. If, as he says, all human beings
already have one nature, what unity is left to ask for?

## Which way does the comparison run?

In [III §17](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L789-L820)
the words *οἱ Ἀρειανοί φασιν* (“the Arians say”) introduce an argument
that contains a quotation of its own. The speakers appeal to Christ
praying in John’s Gospel. The edition marks the first quotation
“John xvii. 11.” in the margin and the next “Ib. 20—23”. In the
second, Christ asks
*ἵνα ὦσιν ἓν, καθὼς καὶ ἡμεῖς ἕν ἐσμεν* (“that they may be one,
just as we are one”). The
[opponents’ voice](countervoice.md) comes to us through Athanasius’s
polemic, with no independent record here of their words.

The force of their objection lies in reading the comparison backwards.
If the believers’ union with the Father explains the Son’s, then
whatever the Son’s unity proves about his belonging to the Father’s
essence ought to hold for believers too. If they are alien to that
essence, the other horn of the dilemma follows,
*ἢ κἀκεῖνον ἀλλότριον εἶναι* (“or he too must be alien”).
The prayer ends before the dilemma begins.

In [III §20](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L919-L955)
Athanasius answers by distinguishing what the Word **is** with
his Father, *φύσει καὶ ἀληθείᾳ ἓν* (“one by nature and in truth”),
from what we **become**, *ἓν πρὸς ἀλλήλους τῇ διαθέσει* (“one
towards one another in disposition”). The parenthesis between them
matters. If *μία πάντων ἀνθρώπων ἡ φύσις* (“the nature of all human
beings is one”), even people at odds share that nature. Their
agreement takes effort to preserve. For Athanasius, what gives
“just as” its force is the constancy of the Son’s relation to the
Father. People whose dispositions can change have in that relation
a model for the lasting unity Christ asks the Father to foster
**among them**.

## Could the numbers settle the dispute?

Where [the earlier argument in §§3–4](../studies/06-one-nature.md#what-does-athanasius-count)
distinguishes the two who share one nature, the prayer raises the
question of how believers can imitate them. The
[Alexandrian study](../studies/02-hypostasis.md#what-did-the-parties-agree-to-count)
varies the counts while holding one relation fixed. Here that very
relation is in dispute.

The [local account of the *Tomus ad Antiochenos* §§5–6](../../sources/02-hypostasis/README.md)
explains how the parties could agree on one essence and three
personal subsistences. Alongside these counts the
[mapping under `362`](../../sources/02-hypostasis/case.json#L7-L11)
grants `sameessence(word,father)` directly. I would use this last
claim alone to represent the natural unity of §20 because it names
the two who share an essence. What believers learn from them lies
outside that claim. Even the predicate `concord` has no place to
name the believers and [describes Christ’s wills](../../sources/07-wills/case.json#L16-L21)
in its registered use.

Suppose we keep both Alexandrian counts but withhold the relation.
Whether the Word shares the Father’s essence is then `OPEN` in this
fragment. Taking the second horn of §17 as an explicit denial makes
the answer `OPPOSED`. Setting that trial aside and admitting the full
agreement gives `SUPPORTED`. Every answer about the two counts stays
the same throughout. The [rules for exact counts](../../casaubon/corpus.py#L94-L103)
exclude rival numbers on the same axis, but neither number names
the participants. In fact, no [rule](../../casaubon/corpus.py#L65-L103)
concludes either sign of the relation, so even an exhaustive list of
counts would leave it undecided. The test isolates what an editor supplies in
reading §20. It gives us no reason to attribute the Alexandrian
counts to the speakers of §17.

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
