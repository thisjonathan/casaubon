# Studies and tools

Start with a question below or [list the cases and document keys](../../sources/README.md).
Run the examples offline from the [repository root](../../README.md) with
Python 3.10+ and the standard library. Substitute your Python executable for `python3.12`.

Read the [catalog](../../sources/catalog.json) in layers. The transcription
belongs to the named edition. The English gloss and the mapping to signed
grants are editorial. A phrase locates an excerpt. Its links can cover
more than the matching words, and a document can grant more than its excerpts
show. The studies give edition links for attribution. These routes use only
the local records.

## Three reading routes

### Route 1 From Greek to a certificate

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon source 325 'created(word)'
python3.12 -B -m casaubon.crosswalk --case 01
```

In [Nicaea](01-nicaea.md), find `nicaea-son`, Profession, clause on the Son.
The local gloss says “not made”. Identifying making with creation gives
[325, Profession §1](../../sources/01-nicaea/case.json) the direct denial
`!created(word)`. Withhold that identification and this ground for
`OPPOSED` disappears. The Latin parallel shares the same grant.

Follow [Defender’s question on line 10](../../sources/01-nicaea/dialogue.txt)
to the answer named by the [crosswalk](../crosswalk/README.md) in
[Sessions.agda](../../agda/Sessions.agda). One component rules out a
derivation of the affirmation in this context. The other derives the
denial. A signed denial alone would allow both signs.

### Route 2 Who can prove the title

```sh
python3.12 -B -m casaubon catalog 'τῆς θεότητος'
python3.12 -B -m casaubon source 431 'theotokos(mary)'
python3.12 -B -m casaubon source Nestorius 'theotokos(mary)'
python3.12 -B -m casaubon run 10
```

In [Ephesus](04-ephesus.md), `cyril-birth` is an indexed excerpt from
the closing explanation of the title. Its link is `!originates(mary,divine)`.
Taking the title to mean that divinity began with Mary would meet this
denial. The [431 mapping, Cyril II, union and birth](../../sources/04-ephesus/case.json)
asks whom she bore. Follow `birth` and `title` to `theotokos(mary)`
(`SUPPORTED`). The reply leaves it `OPEN` within these grants and rules.

Now try [the constructed dialogue](10-premises.md). With no documents,
A supplies the child’s birth and B the Word’s divinity. Inside the trial
B adds personal identity. Each speaker still gets `OPEN`, but pooling
their premises yields `SUPPORTED` at [line 11](../../sources/10-premises/dialogue.txt).
Intersecting their separate conclusions would miss it. After `pop` the
pooled answer returns to `OPEN`.

### Route 3 What does the Latin count

```sh
python3.12 -B -m casaubon catalog 'unum principium'
python3.12 -B -m casaubon source Quicumque 'proceeds(spirit,word)'
python3.12 -B -m casaubon source Augustine5 'proceeds(spirit,word)'
python3.12 -B -m casaubon run 13
```

In [Procession](13-procession.md), `augustine-principle` gives “one principle”
in relation to the Spirit. Both queries return `SUPPORTED`. Compare the
[Quicumque Spirit clause and Augustine5, V.14.15](../../sources/13-procession/case.json).
The former grants `proceeds(spirit,word)` directly. The latter uses
`jointson` on `jointorigin(spirit,father,word)`. Reading only the count
would remove that rule’s premise. In the [replay](../../sources/13-procession/dialogue.txt)
compare lines 12 and 18. Two principles are `OPEN` for Q and `OPPOSED`
for A. Q’s later commitment is hypothetical.

## Studies by question

| Study | Question to follow |
| --- | --- |
| [01 Nicaea and Arius](01-nicaea.md) | Who endorses the words the council quotes? |
| [02 Hypostasis](02-hypostasis.md) | Does one substance settle the count? |
| [03 Constantinople](03-constantinople.md) | What does shared worship establish? |
| [04 Ephesus](04-ephesus.md) | Who was born and who suffered? |
| [05 Chalcedon](05-chalcedon.md) | What does “without confusion” exclude? |
| [06 One nature](06-one-nature.md) | Which sense of “one” is at issue? |
| [07 Wills](07-wills.md) | Are we counting by nature or by person? |
| [08 Images](08-images.md) | Which predicates transfer to the prototype? |
| [09 Florence](09-florence.md) | Does “from” imply “from alone”? |
| [10 Distributed premises](10-premises.md) | What can the speakers prove together? |
| [11 Counterpositions](11-counterpositions.md) | Which objections are hypothetical? |
| [12 Gregory](12-gregory.md) | What follows from the healing maxim? |
| [13 Procession](13-procession.md) | Does naming two participants count principles? |

## Tools by task

Run `python3.12 -B -m casaubon describe --json` for command examples and
file effects. The linked guides also cover Python APIs and proof modules.

| Task | Guides |
| --- | --- |
| Browse offline | [Collection](../collection/README.md) · [Reader](../reader/README.md) · [John](../john/README.md) · [Source index](../index/README.md) · [Glossary](../glossary/README.md) |
| Locate wording | [Phrase windows](../catalog/README.md) · [Concordance](../concordance/README.md) · [Collation](../collation/README.md) · [Bibliography](../bibliography/README.md) |
| Audit and exchange records | [Coverage](../coverage/README.md) · [Edition differences](../edition-diff/README.md) · [Staging](../staging/README.md) · [TEI](../tei/README.md) · [SQLite](../catalog-sqlite/README.md) |
| Compare separate fragments | [Readings](../readings/README.md) · [Comparison](../compare/README.md) · [Atlas](../atlas/README.md) |
| Follow a dialogue | [Language](../dialogues/README.md) · [Replay](../replay-html/README.md) · [Timeline](../timeline/README.md) · [Transcript differences](../dialogue-diff/README.md) |
| Explain an answer | [Argument map](../argument-map/README.md) · [Alternative proofs](../provenance/README.md) · [Rule dependencies](../rulecheck/README.md) · [Supporting documents](../supports/README.md) · [Clashes](../conflicts/README.md) |
| Test hypothetical changes | [Add grants](../completions/README.md) · [Withdraw grants](../retractions/README.md) · [Vary rules](../sensitivity/README.md) |
| Validate inputs | [Registry](../registry/README.md) · [Grant errors](../dialogue/README.md) · [Typed terms](../terms/README.md) · [Acyclic rules](../rules/README.md) · [Transcript lint](../lint/README.md) · [JSON CLI](../cli/README.md) |
| Check certificates | [Trace an answer](../certify/README.md) · [Python inputs](../certificates/README.md) · [Regenerate the pair](../regeneration/README.md) · [Agda modules](../../agda/README.md) |
| Compare finite models | [Products and cores](../patterns/README.md) · [Pattern atlas](../pattern-atlas/README.md) · [Distinguishing questions](../explore/README.md) · [Check a map](../witness/README.md) |
| Read individual laws | [Conversation](../laws/Conversation.md) · [Knowledge order](../laws/KnowledgeOrder.md) · [Origins](../laws/Origins.md) · [Fourfold](../laws/Fourfold.md) |

Coverage counts explicit links to direct signed grants. A missing link
does not settle a question. In bounded searches inspect truncation before
drawing conclusions from missing results. Forward closure and backward
certificates share inputs. Agda checks the emitted contexts and leaves
the historical reading and transcript translation to review.
