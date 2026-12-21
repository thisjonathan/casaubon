# Case 13 · Does naming Father and Son give us two principles?

The *Quicumque* names the Father and the Son in answer to the question
of the Spirit’s origin. Augustine, speaking of the relation of Father
and Son to the Spirit, calls them *unum principium*. If each name in
the creed designated a principle, Augustine’s “one” would seem to
contradict the creed’s “Father and Son”. The difficulty lies in deciding
what would entitle us to count a principle each time we encounter a name.

In the readings examined here, the two texts agree that the Spirit
proceeds from Father and Son. They differ in the grounds they give for
that judgment and in what else we can infer from it. The creed leaves
the number of principles open, while Augustine’s singular excludes a
count of two. This apparent agreement on procession proves more sensitive
to interpretation than the difference over number. In Augustine’s case
we must recover the subject of the sentence from its context before we
can say of whom the numeral is predicated.

## Three Latin excerpts

The three Latin quotations and their English glosses come from the local
catalog. The [case notes](../../sources/13-procession/README.md#L12-L16)
explain how the passages were selected and why the attribution of the
creed remains open. The edition links document the provenance of the
catalog entries. We have relied on the local records throughout.

### John1526 · Gospel according to John

[john-spirit](../../sources/catalog.json#L206-L220) · 15:26, relative clause  
[Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)

> Spiritum veritatis, qui a Patre procedit

Gloss · The Spirit of truth, who proceeds from the Father.

In this Latin translation *a Patre* belongs to *procedit*. On that
basis the mapping of [John 15:26, relative clause on the Spirit of truth](../../sources/13-procession/case.json#L4-L12)
supplies `proceeds(spirit,father)`. The verse also contains a verb of
sending, outside the excerpt, which gives us occasion to ask whether
the sender is a second source of procession. For now we leave both
the Son’s participation and the Father’s exclusive role open. Reading
either later account back into John would settle in advance the very
question the comparison is meant to test.

#### What does Gregory take from John 15:26?

Gregory of Nazianzus cites the verse in [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
against an interlocutor who divides everything into the unbegotten and
the begotten. Where, on that division, would the Spirit who proceeds
belong? Gregory attributes the saying to *τοῦ σωτῆρος ἡμῶν* (“of our
Saviour”), and the edition’s footnote identifies “John xv 26”. Comparing
his citation with the two Gospel texts available locally makes it
possible to see which part of the verse carries his argument. The
English renderings in this comparison are tentative local glosses.

| Witness | Sending | Spirit and procession |
| --- | --- | --- |
| [Westcott and Hort, 15:26](../../sources/_texts/john-wh.txt#L681) | ον εγω πεμψω υμιν παρα του πατρος | το πνευμα της αληθειας ο παρα του πατρος εκπορευεται |
| [Clementine Vulgate, 15:26](../../sources/_texts/john-clementine.txt#L681) | quem ego mittam vobis a Patre | Spiritum veritatis, qui a Patre procedit |
| Gregory’s citation, §8 | Outside the citation | Τὸ πνεῦμα τὸ ἅγιον, ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται |

In both [Gospel volumes](../../sources/_texts/README.md), “from the Father”
appears twice, first in the speaker’s promise “I shall send” and then
in the account of the Spirit’s procession. To infer that the sender
also contributes to procession, a reader would need a further argument
connecting the two verbs. Gregory cites only the second clause, calling
its subject “the Holy Spirit” where both Gospel texts have “the Spirit
of truth”. The comparison gives us no means of identifying his exemplar.
Although the Clementine wording agrees here with the catalog quotation,
the case takes its premise from the Nova Vulgata.

What Gregory does with the quotation is more revealing than the verbal
difference. In his own argument he repeats the verb in
*ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα*
(“which, insofar as it proceeds from there, is no creature”). The
[apparatus](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L741-L744)
records the omission of this second *ἐκπορεύεται* in *f*. In the reading
printed in the XML body, “from there” refers back to the Father.
Gregory appeals to that origin to deny that the Spirit is a creature.

A reader might take this repeated reference to a single source as an
exhaustive account of the Spirit’s origin. Yet Gregory’s immediate
problem is how to classify the Spirit, and neither John’s relative
clause nor Gregory’s “from there” includes the qualification “alone”.
The difference between those two uses of the passage can be tested
by introducing the conclusions separately.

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

Each addition receives **OPEN** when tested before commitment, but
their effects on the Son’s participation differ. After the denial of
creaturehood the question of the Son remains **OPEN**. It becomes
**OPPOSED** only when the reader introduces “alone”, which supplies
the premise required by `solenotson`. The [test](../../tests/test_context_13.py)
confirms this by dropping each addition in turn. With exclusivity alone
the answer is still **OPPOSED**, whereas without exclusivity it returns
to **OPEN**.

All four combinations leave one principle **OPEN**. Even the strongest
restriction on who contributes supplies no rule for counting principles.
It is here that Augustine’s *unum* makes a distinctive contribution.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
`oration-31` as *De Spiritu Sancto (Orat. 31)*. The XML dates the printed volume edited
by Arthur James Mason to 1899 and the digital edition to 2014.
Like 1881 for Westcott and Hort, these dates identify editions.
The excerpts from §8 retain the Greek wording with markup omitted and
whitespace collapsed. The reader omits the notes, and neither reader
adds a document or grant to the case. The Greek text is distributed by
Open Greek and Latin, [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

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

The decisive feature of the creed is the coordination of two names
under one preposition. The mapping of [Latin version, Spiritus Sanctus a Patre et Filio](../../sources/13-procession/case.json#L13-L23)
reads *a Patre et Filio* distributively, taking “from” to apply to
each name. This yields two direct claims, `proceeds(spirit,father)`
and `proceeds(spirit,word)`, where `word` names the Son in the
[typed vocabulary](../../casaubon/corpus.py#L12-L33).

What we can count at this stage is the contributors named in those
relations. To count principles we would need to say what makes a
principle distinct and how many principles there are on that reckoning.
The remaining premise of the creed, the denial `!created(spirit)`
corresponding to *nec creatus*, settles neither question.

### Augustine5 · Augustine, De Trinitate

[augustine-principle](../../sources/catalog.json#L238-L253) · V.14.15, conclusion on Father and Son  
[Augustinus.it · Liber V, Latin text](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)

> sic relative ad Spiritum Sanctum unum principium

Gloss · So in relation to the Holy Spirit, one principle.

Augustine’s wording presents the inverse problem. Where the creed
names both persons, this excerpt names only the Spirit. It does,
however, give us a numeral. The singular *unum* qualifies *principium*,
and *relative ad Spiritum Sanctum* specifies the relation in which
the count is made. This qualification matters because, as the case
notes explain, a principle can also be spoken of in relation to creation.
The mapping of [V.14.15, Father and Son relative to the Spirit](../../sources/13-procession/case.json#L24-L33)
records `count(principles,one)`. Understanding this as a count of
principles of procession already involves an editorial judgment, since
the excerpt contains no verb of procession.

For the identification of Father and Son the catalog draws on the
preceding argument. Taking them together as the Spirit’s origin supplies
a second premise, `jointorigin(spirit,father,word)`. The rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L83)
then yield the two relations the creed grants directly. Neither rule
runs backwards, so even a reader who accepts both relations in the
creed need not accept joint origin. The denial `!count(principles,two)`
has a different source altogether. It follows from the numeral by the
[exact count rule](../../casaubon/corpus.py#L94-L101) `principlesOneExcludesTwo`.

The [Florence study](09-florence.md) helps distinguish the two steps
because its text supplies separate expressions for them. In the reading
of [`1439`, *Laetentur caeli*, §1300](../../sources/catalog.json#L254-L269),
*ex utroque* supplies joint origin and *tamquam ab uno principio*
supplies the count. The first expression alone warrants the Son’s
participation while leaving both counts open. Florence and Augustine
thus yield the same two premises on different textual grounds, a formal
agreement from which we can infer little about dependence or reception.

## Can both persons participate without a grant of joint origin?

The [two trials in the observations guide](../research/observations.md#a-family-of-mappings-for-augustine)
move from the bare count to the full interpretation of Augustine.
Three further conclusions appear together in that transition. The Son
participates in procession, Father and Son constitute a joint origin,
and the Father’s exclusive role is denied. To understand how strongly
these conclusions depend on one another, we need to consider readings
between the two extremes.

The textual difficulty is concentrated in *sic*. The catalog gloss
begins “So”, pointing back to an argument whose Latin is absent from
the local record. We know that the [editor’s note](../../sources/catalog.json#L245-L247)
identifies Father and Son together, but we cannot check the antecedent
or the force of the comparison against the preceding sentences. The
following four readings differ in how much of the note they incorporate.

All four take *unum principium* to mean **exactly one principle**
relative to the Spirit. Holding this interpretation fixed requires
some care because the type `count(Axis,Number)` has no place for a
person or a respect. The editor supplies both when choosing the
`principles` axis. A count of persons or a claim about creation would
answer a different question.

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

**Exactly three signed conclusions survive all four readings.** The
numeral N establishes a count of one and thereby excludes both two
and three. Since the Count reading has no other consequences, nothing
further can be common to all four. The exclusion of three reflects
the range of numbers available to the model. There is no evidence here
that Augustine was replying to a proposal of three principles. Likewise,
the creed’s denial of creaturehood belongs to a different document, so
neither sign of `created(spirit)` follows in this family.

The more revealing comparison is between the last three rows. All
three affirm the participation of Father and Son, yet only the last
two deny that the Father is the sole origin. Even that denial leaves
joint origin OPEN in Exclusion. The Participants reading illustrates
why one might wish to record the denial separately. Sole origin remains
OPEN even though admitting it would contradict the Son’s participation
through `solenotson`, as the [creed trial below](#can-q-accept-an-open-claim-without-a-clash)
demonstrates.

### How much depends on exact counting?

The [offline test](../../tests/test_foundations_augustine.py) extends
the comparison to all 32 subsets of N, F, S, D and J, including the
empty set. The four readings above keep the names together because
the note identifies them as a pair. The wider calculation deliberately
relaxes that constraint, allowing just one contributor or even the
loss of the numeral. These are **stress tests** of the inference rules.
Neither the excerpt nor the note supplies a rival count or an affirmation
of exclusive origin, so both remain outside the calculation.

Within this range, either a direct attribution or the joint premise J
suffices for each of F, S and D. Only J itself establishes joint
origin, and every numerical verdict depends on N. A reader could
therefore accept the strongest collective interpretation and still
lose **all three** numerical verdicts by withholding the exact count.
The [Joint trial](#withhold-one-premise-at-a-time) isolates this
possibility. A reading of unity that stops short of numerical identity
would have to explain what else *unum* contributes.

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

Although Q and A agree on `proceeds(spirit,word)`, the proof for Q
cites the Quicumque directly while the proof for A appeals to
`jointson`. Their difference becomes visible as soon as the question
turns to two principles, which remain **OPEN** for Q and are
**OPPOSED** for A.

The two ways of reading these answers together serve different purposes.
Intersecting the speakers’ conclusions with `--common` retains just the
two procession relations. Pooling their premises with `Q&A` also lets
us see what happens when one speaker ventures a claim the other denies.
The `+` move first checks Q’s prior position and then commits Q alone to
a count of two. While that commitment lasts, the pool contains both
signs of the **same count claim**. Once `pop` withdraws it, only A’s
grounds for denying two remain.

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

The symmetry between Count and Joint is instructive. Count can exclude
two without identifying either contributor, whereas Joint can identify
both without settling either count. Even in J’s trial, where the added
premise allows [`solenotson`](../../casaubon/corpus.py#L84-L89) to rule
out the Son’s participation, the number of principles remains undecided.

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

The clash in Q’s trial illustrates the difference between leaving a
question open and being free to answer it either way without disturbing
the rest of an argument. Neither sign of sole origin followed for Q,
yet admitting sole origin brought another commitment into conflict with
the creed. When `pop` removes the trial premise and its consequences,
Q retains the creed and C retains both joint origin and the denial of
creation. The question of joint origin consequently returns to **OPEN**
for Q and **SUPPORTED** for C.

## Proof scope

The [Python test](../../tests/test_study_13.py) replays the four annotated
dialogues, with Gregory’s argument covered by a separate Python check.
The [case certificates](../../agda/Sessions.agda#L1901-L2079) cover the
original judgments. In [answers 138–140](../../agda/Sessions.agda#L1891-L1932),
for example, John’s grant supports procession from the Father while
neither sign of exclusive origin or of the Son’s participation is
derivable. Answers 144 and 148 share two absence proofs because Q’s
premises are still unchanged at the check before commitment.

The difference between a denial and a proof of absence is particularly
clear in [Scope-48](../../agda/Sessions.agda#L1998-L2042). Answer 145
uses `jointson` and excludes a derivation of its opposite. Answer 147
derives the denial of two principles from the count of one and separately
excludes a derivation of two. A denial is itself a claim for which the
speaker has grounds. Establishing that the opposite cannot be proved
requires examining every route available in that context.

[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share the same premises and rules. Agda checks the emitted contexts,
while the extra questions, the family of readings and the reduced trials
are checked in Python. Their historical value lies in isolating the
interpretive choice. Even a reader who accepts Augustine’s numeral must
still decide how much of the preceding argument to supply before
ascribing to him the two relations expressed in the creed.
