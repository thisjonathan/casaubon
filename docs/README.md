# A guide to Casaubon

A historian comparing two passages might begin with a disputed
word. What did each writer mean by it, and would the difference
change the argument? [When do two counts disagree?](research/first-reading.md)
shows how to work through those questions. The three sections below
offer ways to pursue them in the sources, in the logic of the
arguments, and in the software.

## Historical interpretation

If you have a particular dispute in mind, the [case studies](studies/README.md)
show how different readings of a passage affect what we can
attribute to each speaker. The [source index](../sources/README.md)
identifies the passages, and the [glossary](glossary/theology.md)
explains terms such as *nature*, *person*, and *union*. To follow
the controversies over time, the [historical sequence](history.md)
arranges the cases from Nicaea to Cairo.

A different question arises when an argument reaches a new audience.
How much of the original argument does the later reader have reason
to accept? Two [historical essays](history/README.md) illustrate the
problem at different scales. In the [Genesis study](history/divine-plurals.md),
the audience changes in the course of a single conversation. A
teacher’s visitors leave before he gives his students a fuller
explanation. In [Command and touch](history/command-and-touch.md),
centuries separate a writer who explains why the Eucharist gives
life from readers who cite his explanation in a dispute about how
Christ acts.

## Logic and mathematics

Once we have worked out a reading, we need to decide what to record
so that another reader can follow the argument. The [type system](language.md)
lets us specify, for example, whether a claim concerns a person or
a nature. If we record only the conclusions, can we still tell which
premises the speakers shared?

[What can we recover from a summary?](research/what-survives.md)
answers that question for two readings of a letter. The
[research directory](research/README.md) extends the comparison to
groups of witnesses. In the [offline atlas](atlas.html) we can see
a proof change as we vary a premise. The [atlas guide](visualize.md)
explains how to read and reproduce the diagrams.

## Software and verification

The [dialogue interpreter](dialogues/README.md) lets readers
try a different interpretation of a passage. The [example below](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
shows how to trace one of its answers back to Augustine’s Latin
and then see what happens if we withhold a premise. For similar
experiments, the [command reference](cli/README.md) gives examples
of each tool. The [verification guide](verification.md) explains
how to check the dialogues, the [Agda proofs](../agda/README.md),
and the offline distribution.

## Tools by task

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
One place to look is *De Trinitate* V.14.15. The catalog entry
[augustine-principle](../sources/catalog.json#L238-L253) preserves
the following words.

> sic relative ad Spiritum Sanctum unum principium

The catalog translates this as “So in relation to the Holy Spirit,
one principle.” In the [study of procession](studies/13-procession.md#augustine5--augustine-de-trinitate),
a *principle* is a source of the Spirit’s eternal origin. Augustine
counts one such source, yet the only person named in the excerpt is
the Spirit himself. Where does the Son enter the argument?

The first word, *sic* (“so”), points back to the preceding argument.
We lack the preceding Latin here, but the [editor’s account](../sources/13-procession/README.md#three-readings)
identifies the Father and the Son together as the one source.
The [record for Augustine](../sources/13-procession/case.json#L24-L33)
lets us distinguish the count we can read in the Latin from the
identification we owe to the editor. The distinction matters
because only the second premise gives us a reason to speak of
procession from the Son.

| Premise | What follows |
| --- | --- |
| `count(principles,one)` | One principle rules out two. |
| `jointorigin(spirit,father,word)` | By the rule `jointson`, the Son participates in the Spirit’s origin. |

We can follow this inference in the proof attached to the
dialogue. At [line 16](../sources/13-procession/dialogue.txt#L16)
a reader called A asks whether the Spirit proceeds from the Son.
The [crosswalk](crosswalk/README.md) pairs that question with
the certificate [Scope-48.answer-145](../agda/Sessions.agda#L2016).
In [A’s proof](../agda/Sessions.agda#L1998-L2017) the first step
cites [the premise of joint origin](../agda/Councils.agda#L314).
The second applies [the rule for the Son](../agda/Councils.agda#L351).
The certificate also rules out a proof of the denial. Under these
rules, deriving the denial would require evidence that the Father
alone is the source.

A reader might accept the joint origin and still question the
second step. Is the Son’s participation enough to speak of
procession *from the Son*, or would those words imply a separate
act? [Agda checks](../agda/README.md#what-the-check-establishes)
that the answer follows under the supplied rules. The meaning
of “from” remains a question for the interpreter.

We can check the part played by the editor’s identification by
giving a new reader only the count. In a fresh session of
`python3 dialogue.py`, the following lines ask first about the
Son’s participation and then about the number of principles. The
first question stays OPEN because we have no evidence either way.
The second answer is OPPOSED because the count of one excludes two.

```text
A + count(principles,one)
A ? proceeds(spirit,word)
A ? count(principles,two)
```

The [replay check](../tests/test_paper_map.py) follows the original
certificate and runs this variation. Only the registered dialogue
has a bundled certificate.

[Project overview](../README.md) · [Sources](../sources/README.md) · [Proof regeneration](regeneration/README.md)
