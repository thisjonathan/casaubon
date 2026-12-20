# Case 13 · Does naming Father and Son give us two principles?

Why can the Quicumque and Augustine agree that the Spirit proceeds from
Father and Son yet differ over the count of principles? On the readings
examined here, the creed names two contributors and leaves the count
open. The reading of Augustine takes Father and Son together as
*unum principium*, one principle in relation to the Spirit. Neither
reading affirms two principles.

## Three Latin excerpts

The quotations and English glosses below come from the local catalog.
The edition links identify its sources. The external texts were not
consulted. The [case notes](../../sources/13-procession/README.md#L12-L16)
explain the editorial choices and leave the creed’s authorship open.

### John1526 · Gospel according to John

[john-spirit](../../sources/catalog.json#L206-L220) · 15:26, relative clause  
[Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)

> Spiritum veritatis, qui a Patre procedit

Gloss · The Spirit of truth, who proceeds from the Father.

The mapping of [John 15:26, relative clause on the Spirit of truth](../../sources/13-procession/case.json#L4-L12)
grants `proceeds(spirit,father)`. In this Latin translation *a Patre*
belongs to *procedit*. The earlier verb of sending falls outside the
excerpt. The clause leaves both the Son’s participation and the Father’s
exclusive role open in this fragment. Neither later account supplies
premises for John.

#### What does Gregory take from John 15:26?

In [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
Gregory of Nazianzus challenges a division that leaves nothing between
unbegotten and begotten. Where would his interlocutor put what proceeds?
Gregory attributes the saying to *τοῦ σωτῆρος ἡμῶν* (“of our Saviour”).
The edition’s footnote identifies “John xv 26”. The English renderings
here are tentative local glosses.

| Witness | Sending | Spirit and procession |
| --- | --- | --- |
| [Westcott and Hort, 15:26](../../sources/_texts/john-wh.txt#L681) | ον εγω πεμψω υμιν παρα του πατρος | το πνευμα της αληθειας ο παρα του πατρος εκπορευεται |
| [Clementine Vulgate, 15:26](../../sources/_texts/john-clementine.txt#L681) | quem ego mittam vobis a Patre | Spiritum veritatis, qui a Patre procedit |
| Gregory’s citation, §8 | Outside the citation | Τὸ πνεῦμα τὸ ἅγιον, ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται |

In both [Gospel volumes](../../sources/_texts/README.md) “from the Father”
occurs twice. The speaker says “I shall send” in the first clause.
In the second the Spirit proceeds. Treating the sender as a second
source of procession would require a bridge between the verbs. Gregory
keeps the second clause but says “the Holy Spirit” where both volumes
have “the Spirit of truth”. The comparison cannot identify his exemplar.
The Clementine wording matches the catalog excerpt here, but only the
Nova Vulgata excerpt supplies the case reading.

How far does Gregory endorse the saying? He repeats the verb in his
own argument, *ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα*
(“which, insofar as it proceeds from there, is no creature”). The
[apparatus](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L741-L744)
reports omission of the second occurrence of *ἐκπορεύεται* in *f*.
On the reading in the XML body,
“from there” takes up the Father. Gregory uses that origin to deny creaturehood.
A rival might take the return to the one named source as exhaustive.
Yet the contrast concerns how to classify the Spirit. Neither the
relative clause nor “from there” says “alone”.

In a fresh `python3.12 -B dialogue.py` session the **hypothetical** trial
first records Gregory’s conclusion as a signed denial, then adds the
exclusive reading. Neither addition belongs to `John1526`.

```dialogue
Trial uses John1526
Trial + !created(spirit)
Trial ? proceeds(spirit,word)
Trial + soleorigin(spirit,father)
Trial ? proceeds(spirit,word)
Trial ? count(principles,one)
```

Both additions are **OPEN** at the check before commitment. The Son
question stays **OPEN** after the denial. Only “alone” makes it
**OPPOSED** through `solenotson`. The [test](../../tests/test_context_13.py)
also drops each addition separately. Dropping the denial preserves
**OPPOSED**. Dropping exclusivity restores **OPEN**. One principle stays
**OPEN** in all four combinations. A restriction on who contributes
supplies no exact count of principles. Augustine’s *unum* below supplies
the missing numerical premise in a separate reading.

The [reader guide](../../sources/_texts/first1k/README.md) links
`oration-31` to *De Spiritu Sancto (Orat. 31)*. The XML gives 1899 for
Arthur James Mason’s printed volume and 2014 for the digital edition.
Like 1881 for Westcott and Hort, these dates belong to the editions.
The short Greek extracts from §8 retain the wording with markup omitted
and whitespace collapsed. Open Greek and Latin, [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The reader omits the notes. Neither reader adds a document or grant.

```sh
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon.library 15:26
python3.12 -B -m unittest tests.test_context_13
```

### Quicumque · Quicumque vult

[quicumque-spirit](../../sources/catalog.json#L221-L237) · Spirit clause following Filius a Patre solo  
[Fordham Internet Medieval Sourcebook · Latin version](https://sourcebooks.fordham.edu/source/quicumque.asp)

> Spiritus Sanctus a Patre et Filio: non factus, nec creatus, nec genitus, sed procedens.

Gloss · The Holy Spirit is from Father and Son, neither made nor created nor begotten, but proceeding.

The mapping of [Latin version, Spiritus Sanctus a Patre et Filio](../../sources/13-procession/case.json#L13-L23)
reads *a Patre et Filio* distributively. On this reading “from” applies
to each name, so the creed directly grants `proceeds(spirit,father)`
and `proceeds(spirit,word)`. In the [typed vocabulary](../../casaubon/corpus.py#L12-L33),
`word` names the Son. Each relation pairs the Spirit with a contributor.
An exact count requires an axis and a number. The third grant,
`!created(spirit)`, records the signed denial in *nec creatus* and
contributes nothing to that count.

### Augustine5 · Augustine, De Trinitate

[augustine-principle](../../sources/catalog.json#L238-L253) · V.14.15, conclusion on Father and Son  
[Augustinus.it · Liber V, Latin text](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)

> sic relative ad Spiritum Sanctum unum principium

Gloss · So in relation to the Holy Spirit, one principle.

The mapping of [V.14.15, Father and Son relative to the Spirit](../../sources/13-procession/case.json#L24-L33)
grants `count(principles,one)`. The singular *unum* qualifies *principium*.
The words *relative ad Spiritum Sanctum* specify the term of the
relation. The case notes distinguish a principle relative to creation.
Taking the relation to the Spirit as one of processional origin is an
editorial step. The excerpt contains no verb of procession.

Where are Father and Son in this short quotation? The catalog identifies
them from the preceding argument. That editorial choice supplies a second
direct grant, `jointorigin(spirit,father,word)`. From it
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L83) derive
the two relations the creed grants directly. Neither rule runs backwards.
A separate [exact count rule](../../casaubon/corpus.py#L94-L101),
`principlesOneExcludesTwo`, derives `!count(principles,two)` from one.

A narrower reading could stop at the quoted count. It would still exclude
two principles but lose the grounds for naming the Son. Conversely, a
collective reading of the creed could take Father and Son together as
the Spirit’s origin. Would that suffice to establish one principle?

The [Florence study](09-florence.md) offers a test. In the mapping of
[`1439`, *Laetentur caeli*, §1300](../../sources/catalog.json#L254-L269),
*ex utroque* supplies joint origin and *tamquam ab uno principio* supplies
the count. With the first grant alone the Son’s participation follows
while both counts stay open. Florence and Augustine thus yield the same
two grants on different textual grounds. Their formal agreement leaves
textual dependence and reception undecided.

## Can both persons participate without a grant of joint origin?

The [two trials in the observations guide](../research/observations.md#a-family-of-mappings-for-augustine)
move from the count alone to the registered context. In that comparison
the Son’s participation, joint origin and the denial of the Father’s
exclusive role all appear at once. Which of them requires the others?

The difficulty lies in *sic*. The catalog gloss begins “So”, pointing
back to an argument whose Latin is absent from the local record. The
[editor’s note](../../sources/catalog.json#L245-L247) identifies Father
and Son together. The excerpt itself names only the Spirit. We can ask
how much of the note to encode, but cannot check the antecedent or the
force of the comparison against the preceding sentences here.

All four readings take *unum principium* as **exactly one principle**
relative to the Spirit. This fixes both the unit and the respect in
which it is counted. The type `count(Axis,Number)` has no place for a
person or a respect. The editor supplies that restriction when choosing
the `principles` axis. Counting persons or importing the relation to
creation would change the question.

* **Count** takes only that numerical commitment (**N**). A reader can
  accept the catalog’s identification of the subject yet hesitate to
  translate a relative predication into separate “from” statements.
* **Participants** also takes Father and Son as contributors to the
  Spirit’s procession (**F**, **S**). This hypothetical rival to the
  registered reading records what can be said of each while reserving
  judgment on how they act together. Each attribution is a direct
  grant in this trial. The warrant for naming both comes from the
  note. Reading their inclusion as a contribution by each goes
  beyond the wording of the excerpt.
* **Exclusion** adds **D**, an explicit denial of sole origin. A reader
  who takes the Son’s contribution to exclude “Father alone” can record
  that incompatibility without specifying a joint mode. This is a
  hypothetical semantic commitment. There is no explicit denial in
  the excerpt and the rules do not infer D from S.
* **Context** is the registered `Augustine5` mapping. It gives “together”
  its full force as **J**, one ternary relation linking the Spirit to
  both contributors. It derives F, S and D. The other readings withhold
  J without denying it.

Here F and S abbreviate `proceeds(spirit,father)` and
`proceeds(spirit,word)`, D abbreviates `!soleorigin(spirit,father)`,
and J abbreviates `jointorigin(spirit,father,word)`. N is
`count(principles,one)`. Each row lists **all** its direct grants.
[assess](../../casaubon/observations.py) closes the rows separately.
The questions use the affirmative sign, including Sole for the Father
and Created for the Spirit.

| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | N | SUPPORTED | OPPOSED | OPPOSED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Participants | N F S | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPEN | OPEN | OPEN |
| Exclusion | N F S D | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Context | N J | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | OPEN |

**Exactly three signed conclusions survive all four readings.** N
alone yields the count and the denials of two and three by exact
counting. Count has no further consequences. The exclusion of three
comes from the rule for the third available number. It supplies no
evidence that Augustine was answering a proposal of three principles.
Neither sign of `created(spirit)` follows anywhere in this family.
The creed’s denial belongs to another document.

Among the last three readings both contributions survive. Among the
last two even D survives, while J remains OPEN in Exclusion. Why
record D separately? In Participants the OPEN for Sole
records a missing inference even though adding sole origin would clash
with S through `solenotson`. The [creed trial below](#can-q-accept-an-open-claim-without-a-clash)
exhibits that clash.

### How much depends on exact counting?

The [offline test](../../tests/test_foundations_augustine.py) also
checks all 32 subsets of N, F, S, D and J, including the empty set.
These are **stress tests**. The family keeps the names together because
the note identifies them as a pair. The subset check allows even a
single contributor or the loss of the numeral. Neither the excerpt nor
the note supplies a competing count or a claim of exclusive origin, so
both stay outside the test.

Within that bound each numerical conclusion above needs N. The only
minimal grounds for F are F itself or J, for S they are S or J, and
for D they are D or J. Only J supplies J. Thus even a reader convinced
by the collective attribution loses **all three** numerical verdicts
on withholding N. The [Joint trial](#withhold-one-premise-at-a-time)
below isolates this failure. A reading of unity that stops short of
an exact count would need a separate account of what *unum* contributes.

## Reproduction

The commands run offline from the repository root. The
[original dialogue](../../sources/13-procession/dialogue.txt#L1-L23)
contains thirteen judgments.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B dialogue.py --common Quicumque Augustine5
python3.12 -B -m unittest tests.test_foundations_augustine tests.test_study_13
```

Each block below runs in a fresh `python3.12 -B dialogue.py` session
without documents, commitments or lexical readings. Comments give the
expected first line of each judgment. [OPEN](../dialogues/README.md#what-the-results-mean)
means neither sign follows in this fragment.

## Ask the same questions of the three readings

The first block retains the original moves and adds Father questions
for Q and A and a joint origin question for A. Q’s commitment to two
principles inside `push` is **hypothetical**.

```text
J uses John1526
J ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
J ? soleorigin(spirit,father)        # OPEN  soleorigin(spirit,father)
J ? proceeds(spirit,word)            # OPEN  proceeds(spirit,word)

Q uses Quicumque
Q ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Q ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Q ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
Q ? count(principles,one)            # OPEN  count(principles,one)
Q ? count(principles,two)            # OPEN  count(principles,two)

A uses Augustine5
A ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
A ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
A ? jointorigin(spirit,father,word)  # SUPPORTED  jointorigin(spirit,father,word)
A ? count(principles,one)            # SUPPORTED  count(principles,one)
A ? count(principles,two)            # OPPOSED  count(principles,two)
push
Q + count(principles,two)            # BEFORE COMMITMENT  OPEN  count(principles,two)
Q&A ? count(principles,two)          # BOTH  count(principles,two)
pop
Q&A ? count(principles,two)          # OPPOSED  count(principles,two)
```

For `proceeds(spirit,word)` the proof lines cite Quicumque directly
for Q and `jointson` for A. The count of two is **OPEN** for Q and
**OPPOSED** for A.

The `--common` command intersects the separate conclusions and returns
just the two procession relations. By contrast, `Q&A` pools the grants
for one question. The `+` move checks Q’s prior position, then adds two
to Q alone. The pool now has both signs of the **same count claim**.
After `pop` only A’s grounds for denying two remain.

## Withhold one premise at a time

These **hypothetical** trials reduce the Augustine mapping to one grant
per voice. Withholding a premise leaves it out. Adding its denial would
change the experiment. The last voice tests exclusivity in John separately.

```text
Count + count(principles,one)            # BEFORE COMMITMENT  OPEN  count(principles,one)
Count ? proceeds(spirit,father)          # OPEN  proceeds(spirit,father)
Count ? proceeds(spirit,word)            # OPEN  proceeds(spirit,word)
Count ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
Count ? count(principles,one)            # SUPPORTED  count(principles,one)
Count ? count(principles,two)            # OPPOSED  count(principles,two)

Joint + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
Joint ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Joint ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Joint ? count(principles,one)            # OPEN  count(principles,one)
Joint ? count(principles,two)            # OPEN  count(principles,two)

J uses John1526
J + soleorigin(spirit,father)            # BEFORE COMMITMENT  OPEN  soleorigin(spirit,father)
J ? proceeds(spirit,word)                # OPPOSED  proceeds(spirit,word)
J ? count(principles,one)                # OPEN  count(principles,one)
```

Count can exclude two without identifying either contributor. Joint can
identify both without settling either count. In J’s
trial [solenotson](../../casaubon/corpus.py#L84-L89) supplies the denial
that the unextended relative clause lacked. Even exclusivity supplies
no numerical rule here.

## Does the Quicumque rule out the Father as sole origin?

Q reads *a Patre et Filio* distributively. In the **hypothetical
collective reading**, C retains the denial of creation and replaces
the two procession grants with joint origin. C starts without a
document because loading Quicumque would retain both direct grants.

```text
Q uses Quicumque
Q ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Q ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Q ? count(principles,one)            # OPEN  count(principles,one)
Q ? count(principles,two)            # OPEN  count(principles,two)
Q ? soleorigin(spirit,father)        # OPEN  soleorigin(spirit,father)

C + !created(spirit)                 # BEFORE COMMITMENT  OPEN  !created(spirit)
C + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
C ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
C ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
C ? count(principles,one)            # OPEN  count(principles,one)
C ? count(principles,two)            # OPEN  count(principles,two)
C ? soleorigin(spirit,father)        # OPPOSED  soleorigin(spirit,father)
```

Both readings name Father and Son and leave both counts open. Q has no
rule from the Son’s participation to a denial of sole origin. In particular,
`solenotson` does not run by contraposition. For C, the same joint premise
supports both attributions through `jointfather` and `jointson` and yields
`!soleorigin(spirit,father)` through [jointnotsole](../../casaubon/corpus.py#L82-L83).
That signed denial explains why C answers **OPPOSED** where Q answers **OPEN**.

## Can Q accept an OPEN claim without a clash?

The voices now take on the same **hypothetical** commitment to the
Father as sole origin. Neither takes that claim from the Latin. Each
`+` inside `push` reports the voice’s prior judgment under
`BEFORE COMMITMENT`, then prints a `BOTH` line for each new clash.

```text
Q uses Quicumque
C + !created(spirit)                 # BEFORE COMMITMENT  OPEN  !created(spirit)
C + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
push
Q + soleorigin(spirit,father)        # BEFORE COMMITMENT  OPEN  soleorigin(spirit,father)
C + soleorigin(spirit,father)        # BEFORE COMMITMENT  OPPOSED  soleorigin(spirit,father)
Q ? jointorigin(spirit,father,word)  # OPPOSED  jointorigin(spirit,father,word)
C ? jointorigin(spirit,father,word)  # BOTH  jointorigin(spirit,father,word)
pop
Q ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
C ? jointorigin(spirit,father,word)  # SUPPORTED  jointorigin(spirit,father,word)
```

The [procession rules](../../casaubon/corpus.py#L78-L89) explain the difference.

* **Q reports one clash**, `proceeds(spirit,word)`. The creed grants it
  directly and `solenotson` derives its denial from sole origin.
  `solejoint` also denies joint origin, but Q has no positive grant or
  inference for it. That makes the joint question **OPPOSED**.
* **C reports three clashes**. The same Son clash now gets its positive
  side from `jointson`. C’s grant of `jointorigin(spirit,father,word)`
  clashes with the denial from `solejoint`, so the joint answer is **BOTH**.
  That grant already yielded a denial through `jointnotsole`, making
  `soleorigin(spirit,father)` itself the third clash.

Q’s initial **OPEN** tells us only that neither sign of sole origin
followed in this fragment. Adding it can still contradict another claim.
After `pop`, Q retains just the creed. C still denies creation and affirms
joint origin. The temporary denials of joint origin disappear,
leaving Q at **OPEN** and C at **SUPPORTED**.

## Proof scope

The [Python test](../../tests/test_study_13.py) replays the four annotated
blocks. The Gregory trial above is a separate Python check.
In [answers 138–140](../../agda/Sessions.agda#L1891-L1932)
John’s grant supports procession from the Father while neither sign of
exclusive origin or of the Son’s participation is derivable.
The [case certificates](../../agda/Sessions.agda#L1901-L2079) cover the
original judgments. Answers 144 and 148 share the same two absence
proofs because Q’s grants are unchanged at the check before commitment.
In [Scope-48](../../agda/Sessions.agda#L1998-L2042), answer 145 uses
`jointson` and excludes a derivation of its opposite. Answer 147
derives the denial of two from one and separately excludes a derivation
of two. The extra questions, family comparison and reduced trials are
Python checks only.

[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share grants and rules. Agda checks the emitted contexts. It cannot decide
which reading of the Latin to adopt. A signed denial here is a separate
literal, distinct from a constructive proof that a derivation is impossible.
