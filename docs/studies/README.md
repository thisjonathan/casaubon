# Studies and tools

When two texts say *οὐκ ἦν* (glossed “he was not”), do they agree? In
[the letter and the anathema](01-nicaea.md) the same words put the
witnesses on opposite sides. Arius speaks for himself. Nicaea quotes
the claim it condemns.

## Studies by question

The findings concern the selected passages and rules. An `OPEN` question
has grounds for neither answer in that fragment.

### Who speaks, and what follows from the words?

* [01 Nicaea and Arius](01-nicaea.md) · Arius places the Son before the ages yet says he did not exist before his generation. Nicaea rejects the latter claim.
* [03 Constantinople](03-constantinople.md) · Shared worship in the creed leaves the Spirit’s createdness open. The letter of 382 supplies the denial.
* [12 Gregory](12-gregory.md) · Gregory’s maxim and a hypothetical grant that the intellect is healed leave Christ’s human mind in question. Letter 101 affirms it separately.

### What does unity exclude?

* [02 Hypostasis](02-hypostasis.md) · Tertullian’s one substance leaves the number of personal subsistences open. The Alexandrian reading gives three.
* [05 Chalcedon](05-chalcedon.md) · Vincent and the Definition both exclude fusion. Only the Definition also excludes division in these readings.
* [06 One nature](06-one-nature.md) · “One incarnate nature” finds support as a claim of union. Read as fusion or as a count of one nature, it meets opposition.
* [07 Wills](07-wills.md) · Constantinople III counts two natural wills. Cairo adds one personal will without changing the natural count.

### To whom does the predicate belong?

* [04 Ephesus](04-ephesus.md) · Identifying the child with the Word lets Cyril’s argument attribute human birth and suffering to the Word while denying suffering in his divinity.
* [08 Images](08-images.md) · Honour reaches the prototype. Substituting the Word for the icon in the permission to venerate produces an ill-typed question.

### Who proceeds from whom, and how many principles are there?

* [09 Florence](09-florence.md) · “From the Father” leaves “from the Father alone” open in the creed. Florence’s joint origin excludes that reading.
* [13 Procession](13-procession.md) · John 15:26 names the Father. The Quicumque names Father and Son but leaves the count of principles open. Augustine gives one.

### Constructed dialogues

* [10 Distributed premises](10-premises.md) · Two hypothetical speakers can prove the title *Theotokos* together while neither can prove it alone. No document supplies their premises.
* [11 Counterpositions](11-counterpositions.md) · Ten trial objections produce clashes with earlier witnesses. Only Prior’s objection draws on a mapped rival letter. A clash alone cannot establish attribution.

## Three reading routes

The [catalog](../../sources/catalog.json) attributes each transcription to
an edition. English glosses and mappings to signed grants are editorial.
A search locates an excerpt. A linked grant can depend on its surroundings,
and the document can supply further grants. The studies give edition links
for attribution. These readings use only local records.

### Reproduction

The examples run offline from the [repository root](../../README.md)
with Python 3.10+ and the standard library. The commands use `python3.12`.
The [source directory](../../sources/README.md) lists cases and document keys.
The opening comparison can be reproduced with three queries.

```sh
python3.12 -B -m casaubon catalog 'οὐκ ἦν'
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

The first alternative in Arius’s letter, §4
([arius-before](../../sources/catalog.json#L17-L31)), and the second
reported proposition in the closing anathemas
([nicaea-before](../../sources/catalog.json#L64-L78)) share the negative
words. They already belong to the meaning of `priorabsence(word)`.
Without the [frame of condemnation](../../sources/01-nicaea/README.md#read-the-witnesses),
the quotation could pass for agreement. The mapping gives `Arius` the
affirmation (`SUPPORTED`) and `325` the denial `!priorabsence(word)`
(`OPPOSED` for the same question).

### Route 1 From Greek to a certificate

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon source 325 'created(word)'
python3.12 -B -m casaubon.crosswalk --case 01
```

In [Nicaea](01-nicaea.md) the profession poses a different problem.
For `nicaea-son`, Profession, clause on the Son, the local gloss says
“not made”. Identifying making with creation gives
[325, Profession §1](../../sources/01-nicaea/case.json) the direct denial
`!created(word)`. Without that identification this ground for `OPPOSED`
disappears. The Latin parallel shares the same grant.

The [crosswalk](../crosswalk/README.md) connects
[Defender’s question on line 10](../../sources/01-nicaea/dialogue.txt)
to [Scope-2.answer-6](../../agda/Sessions.agda#L75) in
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
asks whom she bore. Given personal identity, `birth` attributes the child’s
human birth to the Word. With the Word’s divinity, `title` yields
`theotokos(mary)` (`SUPPORTED`). The reply attributed to Nestorius leaves
it `OPEN` within these grants and rules.

In [the constructed dialogue](10-premises.md) A supplies the child’s birth
and B the Word’s divinity. Inside the trial B adds personal identity.
Each speaker still gets `OPEN`, but pooling their premises yields
`SUPPORTED` at [line 11](../../sources/10-premises/dialogue.txt).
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
in relation to the Spirit. Both queries return `SUPPORTED`. The
[Quicumque Spirit clause](../../sources/13-procession/case.json)
grants `proceeds(spirit,word)` directly. For Augustine5, V.14.15,
`jointson` derives it from `jointorigin(spirit,father,word)`.
The identification of Father and Son comes from the preceding argument.
Reading only the count would remove that rule’s premise.

In the [replay](../../sources/13-procession/dialogue.txt), lines 12 and 18,
two principles are `OPEN` for Q and `OPPOSED` for A. Q’s later commitment
is hypothetical.

## Tools by task

`python3.12 -B -m casaubon describe --json` lists command examples and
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
does not settle a question. A truncated search leaves unexamined
possibilities. Forward closure and backward certificates share inputs.
Agda checks the emitted contexts and leaves
the historical reading and transcript translation to review.
