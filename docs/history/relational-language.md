# What does the name “Father” imply?

Call someone a father and we can ask whose father he is. For
Gregory of Nazianzus, to call God Father is already to bring the
Son to mind. But how much does that tell us about the Son? In one
sentence Gregory denies that “Father” names what God is, his essence.
In the next he says the names Father and Son signify sameness of
nature.

## The third answer

In [*Oration 29* §16](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1767-L1847)
Gregory’s questioner offers him a choice. Does “Father” name what
God is or what he does? On the first answer, the Father has already
claimed the one divine essence for himself, leaving the Son a
different essence. On the second, “Father” names an activity and
the Son looks like something the Father made.

Gregory replies *οὔτε οὐσίας ὄνομα ὁ πατήρ* (“Father is no name of
essence”) and rejects activity too. His third answer, *σχέσεως*
(“of relation”), still goes with “name.” It tells us how the Father
stands to the Son and, in turn, the Son to the Father. A maker also
stands in a relation to what he makes. Why should fatherhood
tell us more?

A human father begets a human child. Gregory appeals to the way
we speak of that kinship in our own families. Among us,
he says, *αἱ κλήσεις αὗται* (“these appellations”) make genuine
kinship known. The same plural subject carries over to the divine
case, where the names *ὁμοφυίαν σημαίνουσιν* (“signify sameness
of nature”) between the one who begets and the one begotten.
So Gregory can deny that “Father” names the divine essence
and still appeal to the kinship expressed by the two names as
evidence that Father and Son share a nature.

In the [edition’s note on §16](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L1815-L1821)
Arthur James Mason takes the relation itself to imply a common
nature. That reading has force if we already understand genuine
fatherhood as Gregory does. How much of his argument would another
writer have to accept to insist that the title is true?

## Could the title be false?

A man can have a word in mind without being a father. In
[*Against Marcellus* 1.1.15](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L191-L192)
Eusebius of Caesarea objects to reducing the Son to just such a
word, silent within us until we speak. The Father, he insists,
is called Father *οὐ μέχρι φωνῆς* (“not merely in sound”).
Eusebius goes on to deny that *τὴν προσηγορίαν* (“the designation”)
is false. What makes the title true emerges in the answering
clause, *ὁ υἱὸς ἀληθῶς υἱός* (“the Son truly Son”).

Eusebius’s singular “designation” corresponds to Gregory’s plural
“appellations.” Both words pick out titles, whereas Gregory’s
“of relation” explains what a title signifies. For Eusebius the
test here is whether there really is a Son. Does he also tell us
whether the Son shares the Father’s substance?

In [*Against Marcellus* 1.1.17](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L197-L198)
Eusebius asks what would follow if *ἐπισκόπων τις* (“some bishop”)
held the view he is attacking. In his account of that view,
Father and Son bear *ὀνόμασιν μὲν διαφόροις* (“different names”),
*οὐσίᾳ δὲ καὶ ὑποστάσει ἓν ὄντα* (“yet being one in substance and subsistence”).
We have no direct confession by [Marcellus](../studies/11-counterpositions.md#does-marcellus-supply-collapses-premise)
here.

We might take Eusebius’s objection to mean that he denies
that Father and Son are one in substance. But the same word
“one” covers subsistence as well. Later in the section
Eusebius warns against taking the Father for the Son or the Son
for the Father. If being one in subsistence here means being
the same person, that warning gives him reason enough to reject
the combination. We still need to know whether he would object
to unity of substance on its own.

## What would settle the question?

Consider how Casaubon’s editors read the
[Trinitarian confession in the letter of 382](../../sources/03-constantinople/case.json#L21-L31).
Among the [direct grants for `382`](../../agda/Councils.agda#L132-L134),
one affirms that Father and Son share an essence while another
denies that they are the same person. This combination gives us a
counterexample to the inference that distinct persons must differ
in substance. It tells us nothing about whether Eusebius would
have accepted the letter.

Set the letter aside. Suppose we take Eusebius’s warning to
distinguish two persons and grant that the Father begot the Son.
Whether the Son (`word`) shares the Father’s essence,
`sameessence(word,father)`, remains `OPEN`. Neither answer
follows from these premises.
As in the [argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply),
neither the claim nor its denial figures in the [rules](../../casaubon/corpus.py#L65-L101).
Reading Eusebius as denying shared essence would supply the denial
directly and give `OPPOSED`.

What warrants an affirmation in Gregory’s case? A human father
and child might illustrate only likeness in kind. If we stop
there, the answer remains `OPEN`. But Gregory returns to the
suggestion that “Father” names an activity. At the outset he had
anticipated his opponents’ objection that what is made could
hardly be the same as its maker.
Granting the description for argument’s sake, Gregory replies
that the very thing the Father’s activity would produce is
*τὸ ὁμοούσιον* (“what is of the same substance”).

That reply is why I read the earlier appeal to kinship as supporting
shared essence. Adding that judgment as a premise gives `SUPPORTED`
while personal identity remains `OPPOSED`. For Eusebius the title
requires a true Son. Gregory finds in the kinship it expresses a
clue to what Father and Son share.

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
