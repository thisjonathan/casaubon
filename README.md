# Casaubon

Casaubon brings the tools of formal logic and analytic philosophy
to a historical question. **How can we tell whether two theologians
disagree?** It studies arguments from late antiquity and the early
Middle Ages while taking no position on the truth of the doctrines
under discussion.

In 362, bishops meeting at Alexandria heard Christians speak of
*one hypostasis* and of *three hypostases*. Each party suspected
the other of a serious error. Had one side reduced the Father, Son,
and Holy Spirit to a single person? Had the other admitted three gods?

Before we can compare the numbers, we need to know what each
side was counting. The bishops asked, and we have their account
of the replies.
[When do two counts disagree?](docs/research/first-reading.md)
begins with the answers they heard. Three centuries later, another
assembly heard rival professions of one and two wills in Christ.
Could the same distinction settle that dispute? We can try out
a reconciliation and then ask whether the speakers themselves
gave us reason to believe they would have accepted it.

## What can a model tell us?

Suppose we read that the Holy Spirit proceeds from the Father.
Would someone who says “from the Father and the Son” be contradicting
the text? The answer turns on a word we might have supplied
without noticing it. Did we read “from the Father **alone**”?

In Casaubon we can give two readers the same passage and let just
one supply that word. For the first reader, naming the Father
leaves the Son’s part in the Spirit’s origin open. For the second,
the word *alone* excludes it. Both readers can quote the same verse,
but only one has grounds for an objection.

Writing out each reader’s premises makes it possible to locate
the disagreement. Now we know what to look for in the surrounding
passage. Does the writer give any reason to take the list of
sources as complete? The [study of procession](docs/studies/13-procession.md)
takes this question back to John’s Gospel, Augustine, and the creed
known as the *Quicumque*.

Sometimes the comparison suggests a question we had overlooked.
The [study of Gregory and Vincent](docs/history/gregory-and-vincent.md) asks what
we can learn about Christ’s identity from Mary’s title *Theotokos*,
Mother of God. Vincent reasons in the opposite direction. For
him, the title depends on who Christ was **at conception**. His
example explains why the date matters. A woman can become the
mother of a bishop long after giving birth. Could Mary have acquired
her title in the same way?

## Where the questions lead

* **Historical interpretation.** The [case studies](docs/studies/README.md)
  follow disputes from Nicaea onward. The [historical essays](docs/history/README.md)
  range further. Why does a single creator say
  [“let us make”](docs/history/divine-plurals.md)? Why did a story
  about Christ [taking a girl’s hand](docs/history/command-and-touch.md)
  become evidence in a debate about how many activities he had?
* **Logic and mathematics.** The [language of the disputes](docs/language.md)
  explains how to specify who acts, in what respect, and what is being
  counted. [What can we recover from a summary?](docs/research/what-survives.md)
  leads into the [mathematical studies](docs/research/README.md).
  One surprising [result about agreement](docs/research/agreement-topology.md)
  is that an abridgment can preserve every conclusion while erasing
  a shared argument. [Alternative readings](docs/research/editorial-invariance.md)
  show how much depends on the editor.
* **Sources and software.** The [source notes](sources/README.md)
  distinguish the passages from the premises we assign them.
  The [guide to Casaubon](docs/README.md) connects them to the
  [offline atlas](docs/atlas.html), the dialogue interpreter, and the
  [formal proofs](agda/README.md).

The [glossary](docs/glossary/theology.md) explains the theological
vocabulary as it occurs in the disputes. Readers who would like to
try a different interpretation can [replay a dialogue](docs/research/first-reading.md#trying-another-reading)
with Python 3.10 or later and the standard library.

[Verification](docs/verification.md) · [Changes](CHANGELOG.md) · [Citation](CITATION.cff)
