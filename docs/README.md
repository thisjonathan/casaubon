# A guide to Casaubon

In a letter to Antioch, the bishops who met at Alexandria in 362
report that some Christians spoke of one *hypostasis* and others
of three. Did the two groups disagree? Before we can tell, we need
to know what each group was counting. [When do two counts disagree?](research/first-reading.md)
shows how the bishops’ questions brought out what each side meant
by the disputed word.

Casaubon lets us trace an argument from a passage to the conclusions
we draw from it. The historical studies ask what the speakers had
reason to accept. The mathematical studies ask how much of their
reasoning we can recover from their conclusions. With the software
we can change a premise and see which conclusions still follow.

## Historical interpretation

If you have a particular dispute in mind, the [case studies](studies/README.md)
show how different readings of a passage affect what we can
attribute to each speaker. The [source index](../sources/README.md)
identifies the passages, and the [glossary](glossary/theology.md)
explains terms such as *nature*, *person*, and *union*. To follow
the controversies over time, the [historical sequence](history.md)
arranges the cases from Nicaea to Cairo.

How much of an argument reaches a new audience? Two
[historical essays](history/README.md) illustrate the problem at
different scales. In the [Genesis study](history/divine-plurals.md),
Rabbi Samlai’s visitors ask whether *let us make* in Genesis 1:26
implies several gods. Samlai points to *he created* in the next
verse. The singular supports his case for one creator, but why
did God say *us*? According to the paraphrase we have, Samlai
offers a further explanation to his students only after the
visitors leave.

In [Command and touch](history/command-and-touch.md), Cyril of
Alexandria explains how Christ’s flesh can give life in the
Eucharist. He sees one activity at work in the command and the
touch by which Christ raises a girl from the dead. Centuries
later, Maximus the Confessor cites Cyril in a dispute about
how Christ acts. Does that one activity include the human act
of reaching for the girl?

## Logic and mathematics

What do we need to record so that another reader can follow an
argument? Casaubon’s [type system](language.md) lets us specify,
for example, whether a claim concerns a person or a nature. Even
when we know exactly what two speakers affirmed, can we still
tell from their conclusions alone which premises they shared?

[What can we recover from a summary?](research/what-survives.md)
imagines two editors reading Cyril of Alexandria’s Second Letter
to Nestorius. Both can infer that Mary bore the Word, God’s Son,
in his humanity. Only one also records that claim as a premise.
The study shows how that choice affects what we can
establish on grounds Cyril shares with another writer. The
[research directory](research/README.md) extends the comparison to
groups of witnesses.

In the [offline atlas](atlas.html) we can see a proof change as
we vary a premise. The [atlas guide](visualize.md)
explains how to read and reproduce the diagrams.

## Software and verification

In the [dialogue interpreter](dialogues/README.md) we can give
a reader the premises we take a passage to supply and ask what
follows. The [example below](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
shows how to trace an answer back to Augustine’s Latin and see
what changes if we withhold a premise supplied by the editor.
For similar experiments, the [command reference](cli/README.md) gives examples
of each tool. The [verification guide](verification.md) explains
how to check the dialogues, the [Agda proofs](../agda/README.md),
and the offline distribution.

## Tools by task

Suppose you doubt that a passage warrants a premise in an argument.
The **Texts** guides help you compare the wording with the editor’s
reading. The **Arguments** guides show how to trace the premise
through a proof and see whether the conclusion survives if you
withdraw it. Casaubon calls a premise accepted at the outset a *grant*.

| Research task | Guides |
| --- | --- |
| **Reading** · Follow a passage | [Reading room](reader/README.md) · [Texts and cases](collection/README.md) · [John in Greek and Latin](john/README.md) · [Terminology](glossary/README.md) |
| **Comparison** · Test an interpretation | [Phrase readings](readings/README.md) · [Document comparisons](compare/README.md) · [Formal laws](laws/README.md) |
| **Language** · Form a precise question | [Argument types and errors](terms/README.md) · [Ground rules](rules/README.md) · [Rule dependencies](rulecheck/README.md) |
| **Texts** · Find the words and their edition | [Source index](index/README.md) · [Phrase windows](catalog/README.md) · [Concordance](concordance/README.md) · [Collation](collation/README.md) · [Bibliography](bibliography/README.md) |
| **Texts** · Inspect the editorial mapping | [Registry](registry/README.md) · [Invalid grants](dialogue/README.md) · [Transcription coverage](coverage/README.md) · [Edition changes](edition-diff/README.md) |
| **Texts** · Contribute or reuse material | [Citation cards for one claim](citation-export/README.md) · [Preview additions](staging/README.md) · [TEI](tei/README.md) · [SQLite](catalog-sqlite/README.md) |
| **Arguments** · Follow a speaker | [Replay](replay-html/README.md) · [One claim over time](timeline/README.md) · [Transcript differences](dialogue-diff/README.md) · [Check a transcript](lint/README.md) |
| **Arguments** · Explain an answer | [Argument map](argument-map/README.md) · [Two proofs side by side](atlas/README.md) · [Alternative proofs](provenance/README.md) · [Supporting documents](supports/README.md) · [Clashes](conflicts/README.md) |
| **Arguments** · Change one assumption | [Add grants](completions/README.md) · [Withdraw grants](retractions/README.md) · [Vary rules](sensitivity/README.md) |
| **Proofs** · Reconstruct a certificate | [Generation](certificates/README.md) · [Trace one answer](certify/README.md) · [Rebuild the checked modules](regeneration/README.md) |
| **Proofs** · Study the formal laws | [Conversation](laws/Conversation.md) · [Four outcomes](laws/Fourfold.md) · [Knowledge order](laws/KnowledgeOrder.md) · [Healing](laws/Healing.md) · [Origins](laws/Origins.md) |
| **Patterns** · Compare models with different witnesses | [Products and cores](patterns/README.md) · [Pattern atlas](pattern-atlas/README.md) · [Distinguishing questions](explore/README.md) · [Check a map](witness/README.md) · [Composition](laws/Patterns.md) · [Pairing assignments](laws/Patterns.md#can-the-diagonal-still-pair-the-two-assignments) |

## How does evidence travel from a passage to a proof?

Does Augustine say that the Holy Spirit proceeds from the Son?
Here we take *procession* to mean the Spirit’s eternal origin.
One place to look is *De Trinitate* V.14.15. The catalog entry
[augustine-principle](../sources/catalog.json#L238-L253) preserves
the following words.

> sic relative ad Spiritum Sanctum unum principium

The catalog translates this as “So in relation to the Holy Spirit,
one principle.” In the [study of procession](studies/13-procession.md#augustine5--augustine-de-trinitate),
we read *principle* as a source of that origin. Augustine
counts one such source, yet the only person named in the excerpt is
the Spirit himself. Where does the Son enter the argument?

The first word, *sic* (“so”), points back to the preceding argument.
We lack the preceding Latin here, but the [editor’s account](../sources/13-procession/README.md#three-readings)
identifies the Father and the Son together as the one source.
The [record for Augustine](../sources/13-procession/case.json#L24-L33)
gives us two premises. The first records the count in the Latin.
The second records the editor’s identification of the source.
In that premise, `word` stands for the Son, also called the Word.

| Premise | What follows |
| --- | --- |
| `count(principles,one)` | One principle rules out two. |
| `jointorigin(spirit,father,word)` | By the rule `jointson`, the Son participates in the Spirit’s origin. |

In the dialogue, a reader called A accepts both premises. At
[line 16](../sources/13-procession/dialogue.txt#L16) A asks whether
the Spirit proceeds from the Son. The answer is SUPPORTED. To see
which premise does the work, we can use the [crosswalk](crosswalk/README.md)
to find the proof certificate for that answer,
[Scope-48.answer-145](../agda/Sessions.agda#L2016).
In [A’s proof](../agda/Sessions.agda#L1998-L2017) the first step
cites [the premise of joint origin](../agda/Councils.agda#L314).
The second applies [the rule for the Son](../agda/Councils.agda#L351).
The certificate also rules out a proof of the denial from A’s
premises. Under these rules, deriving the denial would require
evidence that the Father alone is the source.

A reader might accept the joint origin and still question the
second step. Is the Son’s participation enough to speak of
procession *from the Son*, or would those words imply a separate
act? [Agda checks](../agda/README.md#what-the-check-establishes)
that the answer follows under the supplied rules. The meaning
of “from” remains a question for the interpreter.

What if we keep the rule but accept only the count in the excerpt?
In a fresh session of `python3 dialogue.py`, the first line gives
A that premise (`+`). The next two lines ask (`?`) whether the
Spirit proceeds from the Son and whether there are two principles.

```text
A + count(principles,one)
A ? proceeds(spirit,word)
A ? count(principles,two)
```

The first question is now OPEN. From the count alone the rules
establish neither the Son’s participation nor its denial. The
second answer is still OPPOSED because the count of one excludes two.

The [replay check](../tests/test_paper_map.py) follows the original
certificate and runs this variation. Only the registered dialogue
has a bundled certificate.

[Project overview](../README.md) · [Sources](../sources/README.md) · [Proof regeneration](regeneration/README.md)
