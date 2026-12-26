# What does the name “Father” imply?

Gregory of Nazianzus denies that “Father” names an essence. In the
very next sentence he argues that the names Father and Son signify
sameness of nature. How can a name tell us so much about something
it does not name? Eusebius of Caesarea also insists that a true
Father must have a true Son. Reading the two arguments together
helps us see what Gregory needs beyond that insistence.

## The third answer

In [*Oration 29* §16](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1767-L1847)
Gregory gives his questioner two ways to trap him. If “Father” names
the one divine essence, the Father has already claimed it all, leaving
the Son with a different essence. If it names an activity, the Son looks like
the product of a maker. Both horns belong to the challenge as Gregory
stages it.

In reply Gregory denies the first alternative, *οὔτε οὐσίας ὄνομα ὁ πατήρ*
(“Father is no name of essence”), and rejects activity too. His third answer,
*σχέσεως* (“of relation”), takes up the same word “name.” He explains
the relation in both directions, how the Father stands to the Son and
the Son to the Father. So far we know whom each name brings to mind.
Why should we also know anything about their nature?

The [edition’s note on §16](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1815-L1821)
attributes the implication of common nature to the relation itself.
That reading has force if we already know what genuine fatherhood
entails. Gregory shows how he gets there. Among us, he says,
*αἱ κλήσεις αὗται* (“these appellations”) make genuine kinship known.
He then carries the comparison over to begetter and begotten, where
the names *ὁμοφυίαν σημαίνουσιν* (“signify sameness of nature”).
The appeal to our use of family names supplies the reason for taking
this particular relation to tell us so much.

## Could the title be false?

In [*Against Marcellus* 1.1.15](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L191-L192)
Eusebius speaks of *τὴν προσηγορίαν* (“the designation”). This
singular noun corresponds in sense to Gregory’s plural “appellations.”
It names the title whose truth is at issue, whereas Gregory’s “of
relation” tells us what the title signifies. For Eusebius the Father
bears it *οὐ μέχρι φωνῆς*
(“not merely in sound”). The answering clause, *ὁ υἱὸς ἀληθῶς υἱός*
(“the Son truly Son”), explains the objection to reducing the Son to
a word like ours, silent within us until we speak. A man can have
that kind of word without being a father.

At [*Against Marcellus* 1.1.17](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L197-L198)
Eusebius might seem to go further and exclude shared substance.
He attacks an opponent who allows *ὀνόμασιν μὲν διαφόροις* (“different names”)
while maintaining *οὐσίᾳ δὲ καὶ ὑποστάσει ἓν ὄντα* (“yet being one
in substance and subsistence”). But *ἐπισκόπων τις* (“some bishop”)
is the subject of a supposition. We have no direct confession by
[Marcellus](../studies/11-counterpositions.md#does-marcellus-supply-collapses-premise)
here. The position under attack also joins two claims. Eusebius’s
warning later in the section against taking the Father for the Son
or the Son for the Father gives a reason to reject the combination
even if we reserve judgment on substance alone.

## What would settle the question?

Suppose we give the distinction its full personal force and even
grant begetting. In Casaubon’s vocabulary the reader has then denied
that the Son (`word`) and Father are the same person. Whether they
share an essence, `sameessence(word,father)`, remains `OPEN` in this
fragment. Reading Eusebius’s objection as a denial of shared essence
would make that answer `OPPOSED`. The [letter of 382, Trinitarian
confession](../../sources/03-constantinople/case.json#L21-L31) shows
why this extra step matters. The two [direct grants for `382`](../../agda/Councils.agda#L132-L134)
pair an affirmation of shared essence with a denial of personal
identity. That combination is a counterexample to the inference
from personal distinction to difference of substance. It tells us
nothing about whether Eusebius would have accepted the letter.

For Gregory the stronger reading has a different warrant. Human
kinship alone might suggest only likeness in kind. I take his later
use of *τὸ ὁμοούσιον* (“what is of the same substance”), even when
he grants the activity hypothesis for argument’s sake, as reason to
read the preceding analogy as supporting shared essence. Entering
that judgment explicitly gives `SUPPORTED` while personal identity
remains `OPPOSED`. This is an instance of the [argument about isolated
claims](../studies/01-nicaea.md#how-much-does-each-frame-supply).
Neither sign of shared essence occurs in the [rules](../../casaubon/corpus.py#L65-L101).
The reader supplies the judgment that Gregory’s analogy warrants it.
Eusebius’s demand for a true title alone would leave that step unexplained.

## Reading offline

The first three commands reopen the passages from the repository
root. The last starts a hypothetical trial with no documents, prior
commitments or assigned readings. Neither reader key supplies a grant.
The final addition tests the stronger reading independently of
whether the first two concessions warrant it.

```sh
python3.12 -B -m casaubon.patristics oration-29 16
python3.12 -B -m casaubon.patristics marcellus 1.1.15
python3.12 -B -m casaubon.patristics marcellus 1.1.17
python3.12 -B dialogue.py
```

```text
use none
R + begotten(word,father)
R - sameperson(word,father)
R ? sameessence(word,father)
R + sameessence(word,father)
R ? sameessence(word,father)
R ? sameperson(word,father)
```

Greek excerpts retain the local XML wording with surrounding punctuation
omitted. The reader omits the editorial notes. English glosses are my
tentative renderings. Open Greek and Latin, First1KGreek,
[Arthur James Mason, *Oration 29* §16](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml)
and [Erich Klostermann, *Against Marcellus* 1.1.15, 1.1.17](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
([local editions and reuse](../../sources/_texts/first1k/README.md#editions-and-reuse)).
I consulted the local editions and case materials only. The printed
pages and manuscripts remain unconsulted. The comparison establishes
no dependence between the works.
