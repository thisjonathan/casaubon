# A guide to Casaubon

Cyril of Alexandria says that the Word of God suffered in the flesh
and was crucified in the flesh. If crucifixion entails suffering,
why would a historian need to quote both clauses?

Suppose we want to cite Cyril alongside Gregory of Nazianzus.
Gregory calls Christ *capable of suffering* in the flesh. If we
take his wider letter to affirm that Christ did suffer, we can
cite both writers for the event itself. Only Cyril’s passage
mentions the cross. So if we keep just the clause about crucifixion,
we can still infer that Christ suffered, but we have lost the one
premise on which both writers could base that conclusion.

The [five introductory studies](research/first-reading.md) begin
with that loss of common ground. They ask how much of an argument we can
recover when we shorten a quotation and what we risk attributing
to a speaker when we put two of his replies together. The
[mathematical argument](research/what-survives.md) explains why a
summary that serves one purpose can fail us in another.

For Gregory, much turns on how far we read beyond a single adjective.
The [passage guide](../sources/_editions/evidence.md) distinguishes
the words of an excerpt from the context an editor supplies. The
[historical essays](history/README.md) ask how earlier readers
understood such passages. Where several readings remain plausible,
the [case studies](studies/README.md) let us follow each through a
dialogue, and the [proof guides](laws/README.md) show which assumptions
account for different answers.

The row about a change of reading leads to a disagreement among
historians. Maximus the Confessor held that Christ gave life to a
girl by his touch. Did he always understand Cyril’s account of
that touch in the same way?

The last row offers a way to check an argument even when the
reading remains in dispute. We follow that route below through
[Augustine’s account of the Spirit](README.md#how-does-evidence-travel-from-a-passage-to-a-proof).
How much can we learn about the Son from *unum principium*, “one principle”?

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

One way to check an argument is to ask whether a different reading
of a witness would change the conclusion. We can lose the common
ground between Cyril and Gregory even if we quote Cyril in full. The
[triangle of agreements](research/agreement-topology.md) shows how
this happens when we keep the inference from crucifixion to suffering
fixed and change the evidence for each writer in turn.

The reference edition takes Gregory’s wider letter to affirm that
Christ suffered in the flesh. When we abbreviate Cyril in the
[interactive atlas](atlas.html) ([guide](visualize.md)), both writers
still support that conclusion, although they lose their shared premise.
The [parallel edition](research/editorial-invariance.md#two-ways-to-lose-the-same-agreement)
leaves Cyril intact and reads Gregory’s adjective as expressing only
a capacity to suffer. We lose the same agreement, but this time
Gregory’s fragment leaves the event itself open. The
[edition comparison](research/editorial-invariance.md#what-survives-the-four-replacements)
traces the effects of four such decisions, separately and together.

## Tools by task

Where would we look to decide whether Gregory gives us grounds for
affirming the event? The first two **Texts** rows below distinguish
the words we can find in a passage from the claims an editor takes
it to affirm. The **Arguments** row on changing one assumption
helps us ask how much depends on the editor’s judgment. If we
withdraw the claim that Christ suffered, can we recover it from
something else the writer says? For Cyril we found such a premise
in the clause about the cross.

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

Could we cite Augustine for the claim that the Holy Spirit proceeds
from the Son? In [case 13](studies/13-procession.md), *procession*
means the Spirit’s eternal origin, and a *principle* is a source of
that origin. Augustine speaks of one principle. The difficulty is
to tell who counts as one.

We first ask which names we can read in the Latin and which we
owe to the editor’s account of the preceding argument. Even if we
accept that Father and Son together are one principle, what entitles
us to speak of procession from the Son individually? A proof
certificate lets us locate the inference from the pair to the Son. We can then see how far
the numeral alone takes us by withholding the premise about the pair.

### What belongs to the excerpt?

The catalog entry [augustine-principle](../sources/catalog.json#L238-L253)
locates Augustine’s conclusion on Father and Son in *De Trinitate*
V.14.15. The [edition link](studies/13-procession.md#augustine5--augustine-de-trinitate)
credits Augustinus.it, *Liber V*, for the Latin. Only the local
transcription and notes were consulted here.

> sic relative ad Spiritum Sanctum unum principium

The local English gloss reads “So in relation to the Holy Spirit, one
principle.” The word *unum* tells us how many principles Augustine
counts. The words *relative ad Spiritum Sanctum* tell us in what
respect. As the [source notes](../sources/13-procession/README.md#three-readings)
explain, a principle in relation to creation would answer a different
question. We take the relation to the Spirit here to concern his
eternal origin, although the excerpt contains no verb of procession.

The Spirit is the only person named. The opening *sic*, “So”,
points back to the argument that would tell us whom Augustine
counts as one. According to the catalog editor, Augustine has been
speaking of Father and Son together. The preceding Latin is missing
from the local record, so we cannot check that identification here.

The [mapping for `Augustine5`](../sources/13-procession/case.json#L24-L33)
records two premises, called *direct grants*, under “V.14.15, Father and Son
relative to the Spirit”. The first row shows what follows if we read
*unum* as an exact count. The second shows where the editor’s account
of the pair enters the argument for “from the Son”.

| Direct grant | Consequence under the [ground rules](../casaubon/corpus.py#L78-L101) |
| --- | --- |
| `count(principles,one)` | Exact counts exclude alternatives on the same axis, giving `!count(principles,two)`. |
| `jointorigin(spirit,father,word)` | `jointson` yields `proceeds(spirit,word)`. The [vocabulary](../casaubon/corpus.py#L12-L33) assigns both arguments the sort Person. Here `word` names the Son. |

### Who supplies each step?

The difficulty with the second row lies in the meaning of “from”.
If Augustine speaks of Father and Son together, does “from the Son”
imply that the Son acts separately? In applying the rule in that
row, we take “from the Son” to mean only that he participates
in the Spirit’s origin. His part in the joint origin then suffices.
A reader who finds warrant only for speaking of the pair could
question this step while accepting both premises in the table.

Where does that step enter the dialogue? In the [original transcript](../sources/13-procession/dialogue.txt),
`A uses Augustine5` gives the speaker A both premises. A makes no
personal commitments. At [line 16](../sources/13-procession/dialogue.txt#L16)
A asks whether the Spirit proceeds from the Son, `proceeds(spirit,word)`.
The [interpreter](../casaubon/dialogue.py#L112-L141) works forward
from the premises until the rules yield nothing further. It reports
`SUPPORTED` because the affirmation follows and the denial does not.

To find the grounds for that answer, we can read the argument
backwards. The [crosswalk](crosswalk/README.md) connects A’s question
to its proof certificate, [Scope-48.answer-145](../agda/Sessions.agda#L2016).
[Backward search](../casaubon/certify.py) starts with the claim and
its denial and looks for ways to establish each from the same grants
and acyclic rules. In [A’s context](../agda/Sessions.agda#L1998-L2017),
`proof-1` cites [from-Augustine5-2](../agda/Councils.agda#L314),
the grant of joint origin. Then `proof-2` applies
[rule-jointson](../agda/Councils.agda#L351) to that premise alone.
The proof never appeals to the count.

Why look for a denial once we have a proof? A speaker can have
grounds for both answers. Here a *signed denial* would say that
the Spirit does not proceed from the Son. A has no such premise.
The only rule that could supply the denial requires that the Father
alone be the source. A has no premise or rule establishing that
exclusive claim either.

The certificate first rules out a proof that the Father alone is
the source. Then `absent-4` uses that result to rule out every
derivation of the denial. In formal terms, any such derivation would yield a value of the empty
type, which has no possible values. This is constructive negation
of derivability. It tells us what A cannot prove from these premises.

[Agda checks](../agda/README.md#what-the-check-establishes) both parts
of the answer in the context the generator supplies. The transcription,
the editor’s reading, and the translation of dialogue moves into that
context remain open to review. To judge the reading, we would want to
know whether the argument to which *sic* points speaks of each person
as well as of the pair.

### What changes if only the count is admitted?

Suppose we keep the rules fixed and accept *unum* as an exact count
but withhold the identification of Father and Son as the one source.
We can still rule out two principles (`OPPOSED`). Now the rule about the Son
lacks its premise, and the count gives us no other way to establish
the Son’s participation. Nor does it tell us that the Father alone
is the source. The question about the Son is therefore `OPEN`.
Neither answer follows from this fragment on the narrower reading.

#### Offline reproduction

Searching for *unum principium* finds the record without committing
a speaker to either claim. The [registry](../casaubon/registry.py)
reads document keys, locators, and signed grants from each case’s
`case.json`, and the [catalog loader](../casaubon/catalog.py) checks
the excerpt’s links against those grants.

From the [project root](../README.md) with Python 3.10+ and the standard
library, find the passage, replay the original dialogue, and locate
the certificate before starting a fresh prompt.

```sh
python3.12 -B -m casaubon catalog 'unum principium'
python3.12 -B -m casaubon run 13
python3.12 -B -m casaubon.crosswalk --case 13
python3.12 -B dialogue.py
```

Enter these lines with no documents, readings, or commitments. The first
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

The [command reference](cli/README.md) and `python3 -m casaubon describe --json`
give runnable examples and describe which files they affect.

In the [dialogue language](dialogues/README.md), pooling combines
premises before inference. To find conclusions the documents support
independently, `--common` intersects their separate sets of conclusions.

In the [patterns study](patterns/README.md), different witnesses can
satisfy the same conditions in two models. A core of their product
preserves the existence of witnesses to such conjunctions. The product
also uniquely pairs any two maps from a common source, one to each
model, where maps preserve sorts, names, and relations. A core can
lose this pairing property.

* `python3.12 -B -m casaubon check` compares both generated modules with
  fresh output. [Regeneration](regeneration/README.md) writes `Councils.agda`
  and `Sessions.agda` together. Neither is edited by hand. The optional
  [Agda check](../agda/README.md) runs `agda --no-libraries All.agda` in
  `agda/`. [All.agda](../agda/All.agda) also imports handwritten studies.
* The optional [Makefile](../Makefile) target `make dist` builds
  `dist/Casaubon.zip`. The [archive manifest](../scripts/package.py)
  includes this map, sources, Python code, tests, and Agda modules.
  `research_manager/` (including its specification) and `rmgr` belong
  to the repository only. The offline examples require none of them.
