# A guide to Casaubon

The [historical essays](history/README.md) begin with a passage and
ask why readers took it in different ways. The [case studies](studies/README.md)
let two speakers try out those readings. The [research papers](research/README.md)
ask which differences a comparison can detect, and the [proof guides](laws/README.md)
explain what the formal results cover.

For a single worked example, [Augustine’s account of the Spirit](README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
below follows one Latin phrase all the way to a checked inference.

| Question | First example | Further reading |
| --- | --- | --- |
| What do these words mean? | [A reader’s glossary of theology](glossary/theology.md) | [Theotokos](glossary/theology.md#theotokos) · [Hypostasis](glossary/theology.md#hypostasis) · [Fusion](glossary/theology.md#fusion) |
| What could a disputed term mean? | [Three readings of “one nature”](language.md) | [Typed vocabulary](glossary/README.md) · [Comparing readings](readings/README.md) |
| How did the question change over time? | [From Nicaea to Cairo](history.md) | [Thirteen studies by question](studies/README.md) · [Historical sources](../sources/README.md) |
| How do different readers explain a divine plural? | [Who is the “we” in Genesis?](history/divine-plurals.md) | [Samlai’s two audiences](history/divine-plurals.md#what-did-the-visitors-hear) · [A test at Babel](history/babel.md) |
| Can an author change his reading of a passage without changing his doctrine? | [Why did Christ take the girl’s hand?](history/command-and-touch.md) | [The reception of earlier texts](history/reception.md) |
| What can we learn across the whole collection? | [Which witnesses distinguish the readings?](research/witnesses.md) | [When mappings change](research/observations.md) · [Research questions and results](research/README.md) |
| What did a particular witness say? | [John in Greek and Latin](john/README.md) | [Reading desk](reader/README.md) · [Collection browser](collection/README.md) |
| What follows from an interpretation? | [Two speakers supply one proof](studies/10-premises.md) | [Dialogue language](dialogues/README.md) · [Comparing documents](compare/README.md) |
| How can I check an answer? | [From a passage to a certificate](crosswalk/README.md) | [Python modules](../casaubon/README.md) · [Verification](verification.md) · [Agda](../agda/README.md) |

[A triangle of agreements](research/agreement-topology.md) connects
Gregory, Cyril and Constantinople II. The [interactive research atlas](visualize.md)
shows how shortening Cyril’s confession can break that triangle even
though all three witnesses still affirm the suffering of the Word.

## Tools by task

The guides below describe individual investigations. The
[command reference](cli/README.md) and `python3 -m casaubon describe --json`
give runnable examples and file effects.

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

Does Augustine’s *unum principium* tell us that the Spirit proceeds from
the Son? In [case 13](studies/13-procession.md), the count alone rules out
two principles. The argument for the Son’s participation depends on whom
we take that one principle to include.

### What belongs to the excerpt?

The catalog entry [augustine-principle](../sources/catalog.json#L238-L253)
locates the passage in Augustine, *De Trinitate* V.14.15, conclusion on
Father and Son. It credits Augustinus.it, *Liber V*, for the Latin.
The [edition link](studies/13-procession.md#augustine5--augustine-de-trinitate)
records provenance. Only the local transcription and notes were consulted here.

> sic relative ad Spiritum Sanctum unum principium

The local English gloss reads “So in relation to the Holy Spirit, one
principle.” The excerpt names the Spirit. For Father and Son together
the editor appeals to the preceding argument. The [source notes](../sources/13-procession/README.md#three-readings)
also distinguish the question about creation.

The [mapping for `Augustine5`](../sources/13-procession/case.json#L24-L33)
records both decisions as direct grants under “V.14.15, Father and Son
relative to the Spirit”. Each does different work.

| Direct grant | Consequence under the [ground rules](../casaubon/corpus.py#L78-L101) |
| --- | --- |
| `count(principles,one)` | Exact counts exclude alternatives on the same axis, giving `!count(principles,two)`. |
| `jointorigin(spirit,father,word)` | `jointson` yields `proceeds(spirit,word)`. The [vocabulary](../casaubon/corpus.py#L12-L33) assigns both arguments the sort Person. Here `word` names the Son. |

### Who supplies each step?

1. **Editor.** The [registry](../casaubon/registry.py) reads document keys,
   locators and signed grants from each case’s `case.json`. The
   [catalog loader](../casaubon/catalog.py) checks excerpt links against
   those grants. A phrase match locates a record. It adds no premise.
2. **Speaker.** In the [original transcript](../sources/13-procession/dialogue.txt),
   `A uses Augustine5` selects that fragment for A. At
   [line 16](../sources/13-procession/dialogue.txt#L16) A asks
   `proceeds(spirit,word)` with no personal commitments. The
   [interpreter](../casaubon/dialogue.py#L112-L141) closes the grants
   forward and checks both signs. A gets `SUPPORTED`.
3. **Certificate generator.** [Backward search](../casaubon/certify.py)
   shares the grants and acyclic rules with the interpreter. The
   [crosswalk](crosswalk/README.md) connects the turn to
   [Scope-48.answer-145](../agda/Sessions.agda#L2016). In that
   [scope](../agda/Sessions.agda#L1998-L2017), `proof-1` cites
   [from-Augustine5-2](../agda/Councils.agda#L314) and `proof-2` applies
   [rule-jointson](../agda/Councils.agda#L351).
4. **Agda.** The other half, `absent-4`, maps any derivation of the
   signed denial to the empty type. This constructive negation of
   derivability differs from deriving a denial. [Agda checks](../agda/README.md#what-the-check-establishes)
   the answer in its emitted context. The transcription, reading and
   translation of dialogue moves into that context remain open to review.

### What changes if only the count is admitted?

A narrower reading confines the evidence to the quoted words. In this
hypothetical trial the Son question becomes `OPEN` (neither sign follows
in this fragment), while two principles remain `OPPOSED`. The trial
withholds joint origin without denying it.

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

* [Studies and tools](studies/README.md) and the [source index](../sources/README.md)
  give other routes. In the [dialogue language](dialogues/README.md),
  pooling combines premises before inference. Comparison with `--common`
  intersects separate closures. In the [patterns study](patterns/README.md),
  a core preserves existence of shared conjunctive witnesses. The product
  also gives a unique pairing of maps preserving sorts, names and relations.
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
