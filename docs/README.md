# A guide to Casaubon

[When do two counts disagree?](research/first-reading.md) introduces
the method through three historical disputes. From there the choice
of reading depends on what you want to do with a passage.

## Historical interpretation

The [studies by question](studies/README.md) put rival readings
side by side. The [historical sequence](history.md) follows the
controversies in time, and the [glossary](glossary/theology.md)
explains how the participants use terms such as *nature*, *person*,
and *union*. The [source index](../sources/README.md) gives the
passages behind each dialogue.

The [historical essays](history/README.md) follow arguments as
they pass from one audience to another. In the [Genesis study](history/divine-plurals.md),
a teacher gives his visitors one answer and his students another.
In [Command and touch](history/command-and-touch.md), later readers
turn to a passage about the Eucharist to ask how Christ acts. How far can we carry an argument beyond the occasion
on which someone made it?

## Logic and mathematics

The [type system](language.md) describes the distinctions a reader
can make. [What can we recover from a summary?](research/what-survives.md)
asks which distinctions we can afford to leave out. The
[research directory](research/README.md) groups the investigations by
what we want to compare, from a pair of translations to the arguments
shared by a whole group of witnesses.

In the [offline atlas](atlas.html) we can change the evidence and
follow the effect on a proof. The [atlas guide](visualize.md)
explains the diagrams and how to regenerate them.

## Software and verification

The [dialogue interpreter](dialogues/README.md) lets readers try
their own premises. The [example below](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
traces an answer to both a Latin passage and a checked proof.
The [command reference](cli/README.md) lists the available tools.
[Verification](verification.md) covers the registered dialogues,
the [Agda proofs](../agda/README.md), and the offline distribution.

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
The catalog entry
[augustine-principle](../sources/catalog.json#L238-L253) gives us
a fragment of *De Trinitate* V.14.15.

> sic relative ad Spiritum Sanctum unum principium

“So in relation to the Holy Spirit, one principle.” In the
[study of procession](studies/13-procession.md#augustine5--augustine-de-trinitate),
a *principle* is a source of the Spirit’s eternal origin. The
Latin counts one such source. Only the Spirit is named. The
opening *sic* points back to an argument for which we have the
[editor’s account](../sources/13-procession/README.md#three-readings)
here. It identifies Father and Son together as that source.

We can tell exactly where this identification enters the answer.
The [record for Augustine](../sources/13-procession/case.json#L24-L33)
supplies two premises. The proof uses only the second.

| Premise | What follows |
| --- | --- |
| `count(principles,one)` | One principle rules out two. |
| `jointorigin(spirit,father,word)` | By the rule `jointson`, the Son participates in the Spirit’s origin. |

At [line 16 of the dialogue](../sources/13-procession/dialogue.txt#L16),
A asks whether the Spirit proceeds from the Son. The
[crosswalk](crosswalk/README.md) leads to the certificate
[Scope-48.answer-145](../agda/Sessions.agda#L2016). In
[A’s context](../agda/Sessions.agda#L1998-L2017), the first step
cites [the joint origin](../agda/Councils.agda#L314), and the second
applies [the rule](../agda/Councils.agda#L351). The certificate also
rules out a derivation of the denial. To derive it we would have
to establish that the Father alone is the source.

Why count the Son’s participation as procession *from the Son*?
A reader who reserves that expression for a separate act might
accept both premises and dispute the rule. [Agda checks](../agda/README.md#what-the-check-establishes)
the consequence given the premises and rules. It leaves both the
meaning of “from” and the interpretation of *sic* open to debate.

We can isolate the contribution of the numeral by giving a fresh
reader the count alone. In a new session of `python3 dialogue.py`
the following lines leave procession from the Son OPEN, while the
suggestion of two principles is OPPOSED.

```text
A + count(principles,one)
A ? proceeds(spirit,word)
A ? count(principles,two)
```

The [replay check](../tests/test_paper_map.py) follows the original
certificate and runs this variation. Only the registered dialogue
has a bundled certificate.

[Project overview](../README.md) · [Sources](../sources/README.md) · [Proof regeneration](regeneration/README.md)
