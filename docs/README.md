# A guide to Casaubon

A historian reading two accounts of the same dispute may find that
the authors agree on a conclusion for quite different reasons.
How could we tell whether the difference mattered to them? One
place to look is the use a later reader makes of their words.

The [five introductory studies](research/first-reading.md) begin with
a sentence we might be tempted to shorten. Cyril of Alexandria says
that the Word of God suffered in the flesh and was crucified in the
flesh. Anyone who infers suffering from crucifixion can recover the
first claim from the second. A reader looking for a clause that Cyril
and Gregory of Nazianzus have in common may need the very words we
left out. The [mathematical argument](research/what-survives.md)
explains how a summary that serves one purpose can fail us in another.

The choice of where to begin depends on which part of an argument
is in doubt. If the difficulty lies in the text, the [passage guide](../sources/_editions/evidence.md)
distinguishes the wording of an excerpt from the context an editor
supplies. The [historical essays](history/README.md) ask how earlier
readers understood such passages. Where several readings remain
plausible, the [case studies](studies/README.md) let us follow each
one through a dialogue and the [proof guides](laws/README.md) explain
which assumptions account for the differences we find.

[Augustine’s account of the Spirit](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
brings these approaches together in a single example below. The
question there is how much of an argument we can recover from two
Latin words, *unum principium*, “one principle.”

| Question | First example | Further reading |
| --- | --- | --- |
| What do these words mean? | [A reader’s glossary of theology](glossary/theology.md) | [Theotokos](glossary/theology.md#theotokos) · [Hypostasis](glossary/theology.md#hypostasis) · [Fusion](glossary/theology.md#fusion) |
| What could a disputed term mean? | [Three readings of “one nature”](language.md) | [Typed vocabulary](glossary/README.md) · [Comparing readings](readings/README.md) |
| How did the question change over time? | [From Nicaea to Cairo](history.md) | [Thirteen studies by question](studies/README.md) · [Historical sources](../sources/README.md) |
| How do different readers explain a divine plural? | [Who is the “we” in Genesis?](history/divine-plurals.md) | [Samlai’s two audiences](history/divine-plurals.md#what-did-the-visitors-hear) · [A test at Babel](history/babel.md) |
| Can an author change his reading of a passage without changing his doctrine? | [Why did Christ take the girl’s hand?](history/command-and-touch.md) | [The reception of earlier texts](history/reception.md) |
| What can we learn across the whole collection? | [Which witnesses distinguish the readings?](research/witnesses.md) | [Losing a witness in the parallel edition](research/editorial-invariance.md#why-the-price-of-losing-a-witness-rises) · [When mappings change](research/observations.md) · [Research questions and results](research/README.md) |
| What did a particular witness say? | [John in Greek and Latin](john/README.md) | [Reading desk](reader/README.md) · [Collection browser](collection/README.md) |
| What follows from an interpretation? | [Two speakers supply one proof](studies/10-premises.md) | [Dialogue language](dialogues/README.md) · [Comparing documents](compare/README.md) |
| How can I check an answer? | [From a passage to a certificate](crosswalk/README.md) | [Python modules](../casaubon/README.md) · [Verification](verification.md) · [Agda](../agda/README.md) |

The [triangle of agreements](research/agreement-topology.md) shows
why it matters *which* passage we shorten. The reference edition
takes Gregory’s wider letter to affirm that Christ suffered in the
flesh. When we abbreviate Cyril in the [interactive atlas](atlas.html)
([guide](visualize.md)), both writers still support that conclusion,
although they lose their shared premise. The [parallel edition](research/editorial-invariance.md#two-ways-to-lose-the-same-agreement)
leaves Cyril intact and reads Gregory’s adjective as expressing only
a capacity to suffer. On that reading, the event itself remains open
in Gregory’s fragment. The [edition comparison](research/editorial-invariance.md#what-survives-the-four-replacements)
traces the effects of four such decisions, separately and together.

## Tools by task

The same distinction helps us choose where to look for evidence.
The **Texts** entries below lead to the words of a passage and the
claims an editor takes from it. The **Arguments** entries are useful
when we accept those claims but doubt a later inference.
The [command reference](cli/README.md) and `python3 -m casaubon describe --json`
give runnable examples and describe which files they affect.

| Research task | Guides |
| --- | --- |
| **Language** · Form a precise question | [Argument types and errors](terms/README.md) · [Ground rules](rules/README.md) · [Rule dependencies](rulecheck/README.md) |
| **Texts** · Find the words and their edition | [Source index](index/README.md) · [Phrase windows](catalog/README.md) · [Concordance](concordance/README.md) · [Collation](collation/README.md) · [Bibliography](bibliography/README.md) |
| **Texts** · Inspect the editorial mapping | [Registry](registry/README.md) · [Invalid grants](dialogue/README.md) · [Transcription coverage](coverage/README.md) · [Edition changes](edition-diff/README.md) |
| **Texts** · Contribute or reuse material | [Citation cards for one claim](citation-export/README.md) · [Preview additions](staging/README.md) · [TEI](tei/README.md) · [SQLite](catalog-sqlite/README.md) |
| **Arguments** · Follow a speaker | [Replay](replay-html/README.md) · [One claim over time](timeline/README.md) · [Transcript differences](dialogue-diff/README.md) · [Check a transcript](lint/README.md) |
| **Arguments** · Explain an answer | [Argument map](argument-map/README.md) · [Two proofs side by side](atlas/README.md) · [Alternative proofs](provenance/README.md) · [Supporting documents](supports/README.md) · [Clashes](conflicts/README.md) |
| **Arguments** · Change one assumption | [Add grants](completions/README.md) · [Withdraw grants](retractions/README.md) · [Vary rules](sensitivity/README.md) |
| **Proofs** · Reconstruct a certificate | [Generation](certificates/README.md) · [Trace one answer](certify/README.md) · [Rebuild the checked modules](regeneration/README.md) |
| **Proofs** · Study the formal laws | [Conversation](laws/Conversation.md) · [Four outcomes](laws/Fourfold.md) · [Knowledge order](laws/KnowledgeOrder.md) · [Healing](laws/Healing.md) · [Origins](laws/Origins.md) |
| **Patterns** · Compare models with different witnesses | [Products and cores](patterns/README.md) · [Pattern atlas](pattern-atlas/README.md) · [Distinguishing questions](explore/README.md) · [Check a map](witness/README.md) · [Composition](laws/Patterns.md) |

## How does evidence travel from a passage to a proof?

In [case 13](studies/13-procession.md), *procession* means the Holy
Spirit’s eternal origin. Augustine counts one source, *unum principium*.
Does that count tell us whether the Spirit proceeds from the Son?

### What belongs to the excerpt?

The catalog entry [augustine-principle](../sources/catalog.json#L238-L253)
locates Augustine’s conclusion on Father and Son in *De Trinitate*
V.14.15. The [edition link](studies/13-procession.md#augustine5--augustine-de-trinitate)
credits Augustinus.it, *Liber V*, for the Latin. Only the local
transcription and notes were consulted here.

> sic relative ad Spiritum Sanctum unum principium

The local English gloss reads “So in relation to the Holy Spirit, one
principle.” The [source notes](../sources/13-procession/README.md#three-readings)
distinguish the Spirit’s origin from the origin of creation. The excerpt
names only the Spirit. To identify Father and Son together as the
one principle, the editor relies on the preceding argument.

The [mapping for `Augustine5`](../sources/13-procession/case.json#L24-L33)
records two starting claims, called *direct grants*, under “V.14.15, Father and Son
relative to the Spirit”.

| Direct grant | Consequence under the [ground rules](../casaubon/corpus.py#L78-L101) |
| --- | --- |
| `count(principles,one)` | Exact counts exclude alternatives on the same axis, giving `!count(principles,two)`. |
| `jointorigin(spirit,father,word)` | `jointson` yields `proceeds(spirit,word)`. The [vocabulary](../casaubon/corpus.py#L12-L33) assigns both arguments the sort Person. Here `word` names the Son. |

### Who supplies each step?

The two grants answer different questions. The count rules out a
second principle, while the grant of joint origin identifies Father
and Son together as the source. Searching for *unum principium* finds
the record without committing a speaker to either claim.
The [registry](../casaubon/registry.py) reads document keys,
locators, and signed grants from each case’s `case.json`, and the
[catalog loader](../casaubon/catalog.py) checks the excerpt’s links
against those grants.

In the [original transcript](../sources/13-procession/dialogue.txt),
`A uses Augustine5` gives A both grants. With no personal commitments,
A asks at [line 16](../sources/13-procession/dialogue.txt#L16) whether
the Spirit proceeds from the Son, `proceeds(spirit,word)`. The
[interpreter](../casaubon/dialogue.py#L112-L141) works forward from the
grants until the rules yield nothing further. It reports `SUPPORTED`
because the affirmation follows and the denial does not.

Which of the two premises does A need? We can trace the argument in
the [crosswalk](crosswalk/README.md) from A’s question to its proof certificate,
[Scope-48.answer-145](../agda/Sessions.agda#L2016).
[Backward search](../casaubon/certify.py) starts from the claim and
looks for its grounds using the same grants and acyclic rules.
In [A’s context](../agda/Sessions.agda#L1998-L2017), `proof-1` cites
[from-Augustine5-2](../agda/Councils.agda#L314), the grant of joint
origin. From that alone `proof-2` obtains the Son’s participation by
[rule-jointson](../agda/Councils.agda#L351).

Why check the denial too? A speaker can have grounds for both answers.
A signed denial would say the Spirit does not proceed from the Son.
Here `absent-4` shows why A cannot derive that denial. Any such proof
would yield a value of the empty type, which has no possible values.
This is constructive negation of derivability.

[Agda checks](../agda/README.md#what-the-check-establishes) both parts
of the answer in the context the generator supplies. The transcription,
the editor’s reading, and the translation of dialogue moves into that
context remain open to review.

### What changes if only the count is admitted?

Suppose we accept the editor’s reading of *unum* as an exact count
but withhold the identification of Father and Son as the one source.
We can still rule out two principles (`OPPOSED`). The question about
the Son is now `OPEN` because under these rules the count alone
supports neither the affirmation nor the denial.

#### Offline reproduction

From the [project root](../README.md) with Python 3.10+ and the standard
library, replay the original before starting a fresh prompt.

```sh
python3.12 -B -m casaubon catalog 'unum principium'
python3.12 -B -m casaubon run 13
python3.12 -B -m casaubon.crosswalk --case 13
python3.12 -B dialogue.py
```

Enter these lines with no documents, readings or commitments. The first
reply describes the position **before** the commitment.

```text
A + count(principles,one)
A ? proceeds(spirit,word)
A ? count(principles,two)
```

The [route test](../tests/test_paper_map.py) checks the original certificate
link and replays the trial in Python. The trial has no bundled certificate.

## Reference

For another passage, start with [Studies and tools](studies/README.md)
if you know the dispute or the [source index](../sources/README.md)
if you know the document.

In the [dialogue language](dialogues/README.md), pooling combines
premises before inference. To find conclusions the documents support
independently, `--common` intersects their separate sets of conclusions.

In the [patterns study](patterns/README.md), different witnesses can
satisfy the same conditions in two models. A core of their product
preserves the existence of witnesses to such conjunctions. The product
also uniquely pairs any two maps from a common source, one to each
model, where maps preserve sorts, names and relations. A core can
lose this pairing property.

* `python3.12 -B -m casaubon check` compares both generated modules with
  fresh output. [Regeneration](regeneration/README.md) writes `Councils.agda`
  and `Sessions.agda` together. Neither is edited by hand. The optional
  [Agda check](../agda/README.md) runs `agda --no-libraries All.agda` in
  `agda/`. [All.agda](../agda/All.agda) also imports handwritten studies.
* The optional [Makefile](../Makefile) target `make dist` builds
  `dist/Casaubon.zip`. The [archive manifest](../scripts/package.py)
  includes this map, sources, Python code, tests and Agda modules.
  `research_manager/` (including its specification) and `rmgr` belong
  to the repository only. The offline examples require none of them.
