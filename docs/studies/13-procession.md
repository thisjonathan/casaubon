# Case 13 · Does naming Father and Son give us two principles?

The *Quicumque* names Father and Son when it tells us whence the
Holy Spirit proceeds. In the short passage from Augustine’s
*De Trinitate* we find *unum principium*. How can Augustine’s “one”
be reconciled with the creed’s “Father and Son”? The appearance of
a contradiction depends on counting a distinct principle for each
person named as a source of procession. Yet in naming both persons
the creed leaves the number of principles open.

On the reading adopted here Augustine excludes two principles and
agrees with the creed that the Spirit proceeds from Father and Son.
The agreement proves more precarious than the count. We can see
in the excerpt what noun *unum* qualifies, but the
only person named there is the Spirit. For the identification of
Father and Son we depend on an editor’s account of the preceding
argument. We can thus keep the sense of the numeral fixed while
asking how far that account entitles us to say of each person what
Augustine says of both together.

## Three Latin excerpts

The difficulty begins even before we come to Augustine. If John’s
relative clause excluded the Son simply by naming the Father, how
could we reconcile it with the creed?

The three Latin quotations and their English glosses come from the
local catalog. The [case notes](../../sources/13-procession/README.md#L12-L16)
explain the selection and leave the authorship of the creed open.
The edition links record provenance. We consulted only the local
texts and records.

### John1526 · Gospel according to John

[john-spirit](../../sources/catalog.json#L206-L220) · 15:26, relative clause  
[Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)

> Spiritum veritatis, qui a Patre procedit

Gloss · The Spirit of truth, who proceeds from the Father.

In this Latin translation *a Patre* goes with *procedit*. The reading
of [John 15:26, relative clause on the Spirit of truth](../../sources/13-procession/case.json#L4-L12)
accordingly supplies one premise, `proceeds(spirit,father)`. A reader
might take the clause to exhaust the question of origin. Another,
looking back to the promise of sending earlier in the verse, might
include the sender as a second source of procession. We leave both
the Father’s exclusive role and the Son’s participation open. Gregory’s
use of the verse helps us see what can turn on the mention of the
Father even if we settle neither question.

#### What does Gregory take from John 15:26?

In [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
Gregory of Nazianzus challenges an interlocutor who divides everything
into the unbegotten and the begotten. Where in that division can he
put the Spirit who proceeds? Gregory attributes the saying to
*τοῦ σωτῆρος ἡμῶν* (“of our
Saviour”), and the edition’s footnote identifies “John xv 26”. The
two Gospel texts available locally let us see how much of the verse
Gregory takes up. The English renderings in this comparison are
tentative local glosses.

| Witness | Sending | Spirit and procession |
| --- | --- | --- |
| [Westcott and Hort, 15:26](../../sources/_texts/john-wh.txt#L681) | ον εγω πεμψω υμιν παρα του πατρος | το πνευμα της αληθειας ο παρα του πατρος εκπορευεται |
| [Clementine Vulgate, 15:26](../../sources/_texts/john-clementine.txt#L681) | quem ego mittam vobis a Patre | Spiritum veritatis, qui a Patre procedit |
| Gregory’s citation, §8 | Outside the citation | Τὸ πνεῦμα τὸ ἅγιον, ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται |

In both [Gospel volumes](../../sources/_texts/README.md) the words
“from the Father” occur twice. The first occurrence belongs to the
speaker’s promise “I shall send”, the second to the account of the
Spirit’s procession. To infer that the sender also contributes to
procession we would need an argument connecting the two verbs.
Gregory cites only the second clause, calling its subject
“the Holy Spirit” where both Gospel texts have “the Spirit
of truth”. We cannot identify his exemplar from this comparison.
Although the Clementine wording here agrees with the catalog
quotation, the case takes its premise from the Nova Vulgata.

Gregory’s inference turns on the Spirit’s origin. Immediately after
the citation he repeats the verb in
*ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα*
(“which, insofar as it proceeds from there, is no creature”). The
[apparatus](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L741-L744)
records the omission of this second *ἐκπορεύεται* in *f*. In the
reading printed in the XML body, “from there” refers back to the
Father. Gregory appeals to that origin to deny that the Spirit is
a creature.

The repeated reference to a single source might suggest that Gregory
has given an exhaustive account of the Spirit’s origin. Yet his
immediate difficulty concerns the classification of the Spirit, and
neither John’s relative clause nor Gregory’s “from there” says
“alone”.

The following **hypothetical** dialogue in a fresh
`python3.12 -B dialogue.py` session separates the consequences of
the two readings. The first addition records Gregory’s
conclusion as a signed denial, marked by `!`. The second makes the
Father the sole origin. Neither addition belongs to `John1526`.

```dialogue
Trial uses John1526
Trial + !created(spirit)
Trial ? proceeds(spirit,word)
Trial + soleorigin(spirit,father)
Trial ? proceeds(spirit,word)
Trial ? count(principles,one)
```

Before each addition the proposed claim receives **OPEN**. That is,
neither the claim nor its opposite follows from the premises and rules
then available. After the denial of creaturehood the question of the
Son remains **OPEN**. Only with “alone” does it become **OPPOSED**,
since `solenotson` now gives grounds for denying that the Spirit
proceeds from the Son. The [test](../../tests/test_context_13.py)
drops each addition in turn. Exclusivity by itself still gives
**OPPOSED**, whereas dropping exclusivity restores **OPEN**.

All four combinations leave one principle **OPEN**. Even the reader
who excludes the Son has yet to explain how to count principles.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
`oration-31` as *De Spiritu Sancto (Orat. 31)*. The XML dates the
printed volume edited by Arthur James Mason to 1899 and the digital
edition to 2014.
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

Where John’s relative clause names the Father, the creed brings
two names under one preposition. In the reading of
[Latin version, Spiritus Sanctus a Patre et Filio](../../sources/13-procession/case.json#L13-L23)
we take *a Patre et Filio* distributively, applying “from” to each
name. We can therefore say of the Son what we said of the Father
in John. Both `proceeds(spirit,father)` and `proceeds(spirit,word)`
are direct grants, claims we accept as premises in reading the
passage. In the [typed vocabulary](../../casaubon/corpus.py#L12-L33)
`word` designates the Son.

What we have counted so far are the contributors named in those
relations. To arrive at two principles we would have to say what
distinguishes one principle from another and why each contributor
counts separately. The remaining grant, `!created(spirit)`, answers
the question Gregory pursued. Like his denial, *nec creatus* leaves
the count undecided.

### Augustine5 · Augustine, De Trinitate

[augustine-principle](../../sources/catalog.json#L238-L253) · V.14.15, conclusion on Father and Son  
[Augustinus.it · Liber V, Latin text](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)

> sic relative ad Spiritum Sanctum unum principium

Gloss · So in relation to the Holy Spirit, one principle.

In Augustine we face the inverse difficulty. Here we have a numeral
and the noun it qualifies, *unum principium*. We even know the
respect in which the principle is one, *relative ad Spiritum Sanctum*.
The qualification matters because, as the case notes explain, one
can also speak of a principle in relation to creation. The reading
of [V.14.15, Father and Son relative to the Spirit](../../sources/13-procession/case.json#L24-L33)
records `count(principles,one)`. Even to take this as a count of
principles of procession involves an editorial judgment, since the
excerpt contains no verb of procession.

For the subject of this predication the catalog draws on the
preceding argument. Taking Father and Son together as the Spirit’s
origin gives us a second premise, `jointorigin(spirit,father,word)`.
From it the rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L83)
derive the two relations the creed grants directly. Neither rule
runs backwards, so a reader may accept both relations in the creed
and still reserve judgment on joint origin.

To exclude two principles we need only the first premise. From the
count of one the [exact count rule](../../casaubon/corpus.py#L94-L101)
`principlesOneExcludesTwo` yields `!count(principles,two)`. At no
point in this inference have we had to name the Son.

The [Florence study](09-florence.md) brings out the distinction
especially well because its text supplies separate expressions for
the two premises. In the reading of
[`1439`, *Laetentur caeli*, §1300](../../sources/catalog.json#L254-L269),
*ex utroque* supplies joint origin. On its own it warrants the Son’s
participation while leaving both counts open. The count comes from
*tamquam ab uno principio*. Florence and Augustine thus yield the
same two premises on different textual grounds, a formal agreement
that tells us little about dependence or reception. In Augustine’s
case the grounds for naming both contributors are harder to judge.

## Can both persons participate without a grant of joint origin?

The [two trials in the observations guide](../research/observations.md#a-family-of-mappings-for-augustine)
compare the bare count with the full reading of Augustine. In passing
from one to the other we acquire grounds at once for affirming the
Son’s participation, denying that the Father is the sole origin and
treating Father and Son as a joint origin. Because the three conclusions
appear together, the comparison leaves us wondering how far a reader
who accepts the first is committed to the others.

The difficulty turns on *sic*. The catalog gloss begins “So”, pointing
back to an argument whose Latin is absent from the local record. The
[editor’s note](../../sources/catalog.json#L245-L247) identifies Father
and Son together, but we cannot check the antecedent or the force of
the comparison against the preceding sentences. Even if we accept
the identification, we have some latitude in deciding what it
commits us to. Two intermediate readings bring out the difference.

All four readings take *unum principium* to mean **exactly one principle**
relative to the Spirit. We have to keep that qualification in view
ourselves. The form `count(Axis,Number)` has no place for a person or
a respect, so the editor supplies both in choosing the `principles`
axis. Counting persons or speaking of a principle relative to creation
would change the question.

* **Count** records only the numerical commitment (**N**). A reader
  may accept the catalog’s identification of the subject yet hesitate
  to translate a relative predication into separate “from” statements.
* **Participants** takes that further step, attributing procession
  from the Father (**F**) and from the Son (**S**) separately. The
  note warrants naming both. Reading their inclusion as a contribution
  by each goes beyond the wording of the excerpt. In this hypothetical
  rival to the registered reading each attribution is a direct grant,
  leaving open how the two act together.
* **Exclusion** adds an explicit denial of sole origin (**D**). A
  reader might take the Son’s contribution to exclude “Father alone”
  while reserving judgment on a joint mode. That incompatibility
  requires a hypothetical semantic commitment here, since the excerpt
  contains no explicit denial and the rules do not infer D from S.
* **Context**, the registered `Augustine5` reading, gives “together”
  its full force in **J**, a ternary relation linking the Spirit to
  both contributors. From J we derive F, S and D. The other readings
  withhold J without denying it.

In the table N stands for `count(principles,one)`, F and S for
`proceeds(spirit,father)` and `proceeds(spirit,word)`, D for
`!soleorigin(spirit,father)` and J for `jointorigin(spirit,father,word)`.
Each row lists **all** its direct grants. From these
[assess](../../casaubon/observations.py) works out the consequences
of each reading separately. All questions are affirmative, so OPPOSED
under Sole means that the reading denies that the Father is the sole
origin. Created asks whether the Spirit is a creature.

| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | N | SUPPORTED | OPPOSED | OPPOSED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Participants | N F S | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPEN | OPEN | OPEN |
| Exclusion | N F S D | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Context | N J | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | OPEN |

The last three rows give the same answer about the Son. Reading
across from Son to Joint shows why the grounds for that answer
matter. In Context the very ground for affirming the Son’s participation
is that Father and Son constitute a joint origin. Participants and
Exclusion reach the same answer about the Son by granting his
participation directly. Neither thereby acquires grounds for affirming
joint origin, even though Exclusion goes so far as to deny that the
Father is the sole origin.

Why record that denial separately? In Participants sole origin remains
OPEN, although admitting it would contradict the Son’s participation
through `solenotson`. As the [creed trial below](#can-q-accept-an-open-claim-without-a-clash)
shows, a reader may lack grounds for denying a premise even when
accepting it would produce a clash elsewhere.

**Exactly three signed conclusions survive all four readings.** N
establishes one principle and excludes both two and three. Since these
exhaust the consequences of Count, nothing else can be common to all
four. The exclusion of three reflects the range of numbers available
in the model. We have no evidence here that Augustine was answering
a proposal of three principles. Nor can we carry the creed’s denial
of creaturehood over into Augustine. Neither sign of `created(spirit)`
follows in this family.

### How much depends on exact counting?

Since all four readings retain N, their agreement on number could
conceal a second way of reaching the same conclusions. Could joint
origin by itself do the work of the numeral?

The [offline test](../../tests/test_foundations_augustine.py) considers
all 32 subsets of N, F, S, D and J, including the empty set. Where the
four readings keep the names together because the note identifies
them as a pair, the wider calculation allows just one contributor to
be named or the numeral itself to drop out. These are **stress tests**
of the inference rules. A rival count and an affirmation of exclusive
origin remain outside the calculation, since neither the excerpt nor
the note supplies them.

Within these bounds each of F, S and D can be established either by
a direct grant of the claim in question or by J. Only J itself
establishes joint origin. Every numerical verdict depends on N.
In the [Joint trial](#withhold-one-premise-at-a-time) we can keep
even the strongest collective interpretation and lose **all three**
numerical verdicts simply by withholding the exact count. A reader
who took unity to fall short of numerical identity would still owe
us an account of what *unum* contributes.

## Reproduction

All commands run offline from the repository root. The first group,
beside the Gregory citation, retrieves the local texts and checks the
trial. The [original dialogue](../../sources/13-procession/dialogue.txt#L1-L23)
contains thirteen judgments.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B dialogue.py --common Quicumque Augustine5
python3.12 -B -m unittest tests.test_foundations_augustine tests.test_study_13
```

The Gregory trial and each block below start in separate, fresh
`python3.12 -B dialogue.py` sessions with no documents, commitments
or lexical readings. Comments give the expected first line of each
judgment. [OPEN](../dialogues/README.md#what-the-results-mean) means
that neither sign follows in this fragment.

## Ask the same questions of the three readings

The three voices J, Q and A read John, the creed and Augustine
respectively. To make their answers comparable the first block
retains the original moves and adds questions about the Father
for Q and A and about joint origin for A. Only inside `push` does
Q venture the **hypothetical** claim that there are two principles.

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

Q and A both support `proceeds(spirit,word)`. Where Q can cite the
Quicumque directly, A needs `jointson`. Comparing what each can
establish independently with `--common` retains just the two
procession relations. The count of two principles remains **OPEN**
for Q and is **OPPOSED** for A.

Pooling their premises with `Q&A` brings out the consequences of
that difference. The `+` move checks Q’s prior position before
committing Q alone to two principles. For the duration of the
supposition the pool contains both signs of the **same count claim**.
Once `pop` withdraws Q’s commitment, only A’s grounds for denying
two remain. Which of A’s premises would suffice for that denial?

## Withhold one premise at a time

In these **hypothetical** trials Count and Joint each retain just
one of A’s grants. Each leaves the other premise out, since adding
its denial would change the experiment. The last voice returns to
John to test the effect of exclusivity separately.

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

Count excludes two without identifying either contributor, whereas
Joint identifies both without settling either count. Even in J’s
trial, where the added premise allows
[`solenotson`](../../casaubon/corpus.py#L84-L89) to rule out the Son’s
participation, the number of principles remains undecided. The question
of exclusivity, however, distinguishes two ways of reading the
creed that agree on both contributors and leave both counts open.

## Does the Quicumque rule out the Father as sole origin?

Q takes *a Patre et Filio* distributively. In the **hypothetical
collective reading**, C retains the denial of creation but replaces
the two direct procession grants with joint origin. C starts without
a document because loading Quicumque would preserve both grants.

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

The change is invisible in the answers about the contributors and
the counts. Both voices name Father and Son and leave both counts
open. Yet only C can deny that the Father is the sole origin. The
very premise that yields the two attributions through `jointfather`
and `jointson` also gives C `!soleorigin(spirit,father)` through
[jointnotsole](../../casaubon/corpus.py#L82-L83).

Q might seem entitled to the same denial on the strength of the
Son’s participation alone. That would require running `solenotson`
by contraposition. The rules allow no such inference, so Q answers
**OPEN** where C answers **OPPOSED**. The force of that distinction
becomes apparent when Q actually admits sole origin.

## Can Q accept an OPEN claim without a clash?

Both voices now accept the same **hypothetical** commitment to the
Father as sole origin. Neither takes it from the Latin. For each `+`
inside `push`, `BEFORE COMMITMENT` gives the prior judgment and a
`BOTH` line follows for each new clash.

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

The [procession rules](../../casaubon/corpus.py#L78-L89) bring both
readings into conflict with the added premise precisely where they
agreed about the Son.

* **Q reports one clash**, over `proceeds(spirit,word)`. The creed
  grants it directly, while `solenotson` derives its denial from sole
  origin. Although `solejoint` also denies joint origin, Q has no
  grant or inference supporting it. The joint question is therefore
  **OPPOSED**.
* **C reports three clashes**. Here `jointson` supplies the positive
  side of the same clash over the Son. Its premise,
  `jointorigin(spirit,father,word)`, itself conflicts with the denial
  from `solejoint`, giving **BOTH** on the joint question. Since that
  premise had already yielded a denial through `jointnotsole`, the
  new commitment to `soleorigin(spirit,father)` produces a third clash.

For Q the surprise lies in where the clash occurs. Neither sign of
sole origin followed from the creed, yet admitting sole origin gives
Q grounds for denying the very participation of the Son that the
creed affirms. An open question need not be one we can answer either
way without disturbing the rest of the argument. When `pop` removes
the trial premise and its consequences, Q retains the creed and C
retains both joint origin and the denial of creation. Joint origin
accordingly returns to **OPEN** for Q and **SUPPORTED** for C.

## Proof scope

The [Python test](../../tests/test_study_13.py) replays the four
annotated dialogues. A separate Python check covers the Gregory trial.
The [case certificates](../../agda/Sessions.agda#L1901-L2079) cover the
original judgments. In [answers 138–140](../../agda/Sessions.agda#L1891-L1932)
John’s grant supports procession from the Father, while neither sign
of either exclusive origin or the Son’s participation is derivable.
Answers 144 and 148 share two absence proofs because the check before
commitment still finds Q with exactly the same premises.

We can follow the two inferences from Augustine separately in
[Scope-48](../../agda/Sessions.agda#L1998-L2042). Answer 145 derives
the Son’s participation by `jointson` and excludes a derivation of
its opposite. Answer 147 derives the denial of two principles from
the count of one. Why does it also need a separate proof that two
cannot be derived? As the pooled trial illustrates, grounds for a
denial can survive the addition of evidence for the affirmation.
To establish absence we must exclude every route to the affirmation
in the context at hand.

[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
use the same premises and rules. Agda checks the emitted contexts.
The extra questions, the family of readings and the reduced trials
are checked in Python. Neither check can recover the argument to
which *sic* refers. We can see, though, just where we need it.
Having read *unum* as an exact count of principles of procession,
we can already exclude two. To say with the creed that the Spirit
proceeds from the Son, we still have to decide how much of what
Augustine says of Father and Son together we may say of each.
