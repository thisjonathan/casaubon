# Does unity of substance settle the number of hypostases?

At Alexandria in 362, one party spoke of one [*hypostasis*](../glossary/theology.md#hypostasis)
and the other of “three hypostases”. If the Greek word meant the
same thing on both sides, each party would have had to reject the
other’s answer. Yet according to the account of the meeting, each
accepted the other’s explanation.

The bishops asked what the speakers were counting. Those who said
one meant the **essence** that the Father, the Son and the Holy
Spirit share, the divine being common to all three. Those who said
three counted the Father, the Son and the Holy Spirit themselves.
For these speakers a *hypostasis* was a distinct person, also called
a **personal subsistence**. The two answers can stand together.
But if all we know is that there is **one essence**, the number
of persons remains open.

That gap matters when we read Tertullian’s explanation of John 10:30.
His Latin gives us the number three. What would warrant counting
those three as persons in the sense the speakers at Alexandria
explained?

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

In explaining how Jesus and the Father can be one, Tertullian puts
*tres* (three) and *unum* (one thing) side by side. The [local catalog](../../sources/catalog.json#L271)
credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml)
for the passage transcribed under `tertullian-unity`.

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

The catalog gloss begins “The three are one thing, not one person.”
“Person” supplies a noun for the masculine *unus*. If we carry that
noun back to *tres*, the opening words seem to give us the very
count we want. Yet the excerpt nowhere names the three as personal
subsistences. We could accept the gloss of *non unus* as a denial
of one person and still lack a reason, under the [count rules](../../casaubon/corpus.py#L94),
to choose between two and three persons. The choice turns on what
we take *tres* to count.

Tertullian does tell us what the three have in common. He speaks of
unity of substance (*ad substantiae unitatem*). The [case mapping](../../sources/02-hypostasis/case.json)
records the editor’s reading of this phrase as an exact count of one
essence. Casaubon calls such a starting premise a **grant**. The
entry for this excerpt, `Tert25`, has just one, written
`count(essences,one)`. Even that decision is open to challenge.
Tertullian goes on to disclaim numerical singularity (*non ad numeri singularitatem*),
so a cautious reader might take unity to describe what the three
share without assigning an exact number to substance.

### 362 · Athanasius and the Alexandrian synod

What we have for Alexandria is a [local account](../../sources/02-hypostasis/README.md)
of the [*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm),
the report of the assembly of bishops, or synod. There is no local
Greek transcription of these sections. Neither external edition
was consulted.

In §5 the speakers distinguish three real subsistences while
rejecting three separate gods. Their answer explains why a hearer
concerned to defend the unity of God could accept their use of
*three*. The converse difficulty arises in §6. Had the other party
meant one person, it would have denied the very distinctions the
first party defended. By explaining that *hypostasis* here means
essence, the speakers show how they can say *one* without doing so.

The account reports that each party accepted the other’s explanation.
The editor takes a further step in recording what the synod affirmed
together. Under “Tomus ad Antiochenos §§5–6, senses agreed” the
[three direct grants](../../sources/02-hypostasis/case.json#L7)
for `362` include both `count(essences,one)` and
`count(hypostases,three)`. The third, `sameessence(word,father)`,
says that the Word (the Son) and the Father share the same essence.
The editor reserves `hypostases` in these formulas for persons,
even though the speakers in §6 used the Greek word for essence.

A reader could accept the account of mutual understanding yet
hesitate to ascribe both counts to the synod. How far could we
get from the way the parties use numbers alone? Gregory of
Nazianzus considers a closely related argument.

## Does counting things together tell us their nature?

In [Oration 31 §18](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1537)
Gregory of Nazianzus gives his interlocutor the first word on what
we can infer about essence from the way we count. The English
renderings here are tentative local glosses.

> Συναριθμεῖται, φής, τὰ ὁμοούσια·

“Things of the same essence, you say, are counted together.” The
words “you say” mark the rule as the interlocutor’s. He reserves
separate enumeration for things unlike in essence. If he is right,
the choice between “three” and “one, one, one” would by itself
tell us what a speaker believes about essence.
Gregory asks where his opponent got such a rule. Has he forgotten
what number indicates?

> πᾶς ἀριθμὸς τῆς ποσότητος τῶν ὕπο κε ὑποκειμένων μέν ὢν ἐστὶ δηλωτικός, οὐ τῆς φύσεως τῶν πραγμάτων ;

“Every number indicates the quantity of the things in question,
not their nature?” The gloss follows the contrast between quantity
and nature, leaving the awkward sequence *ὕπο κε ὑποκειμένων* as
transmitted in the XML. Gregory tests the rule in both directions.
He counts a lion, a goat and a cock together as three despite their
differences, yet finds two cherubim counted singly despite their
likeness.

There is a trap here for the comparison with Alexandria. Gregory’s
“one, one, one” names each unit separately, whereas the Alexandrian
“one” in §6 gives a total. If *hypostasis* always meant essence,
the three of §5 would contradict that total. Gregory helps us see
why the numeral alone cannot resolve the difficulty. We need the
speakers’ explanations to learn what each counts *as a hypostasis*.
The comparison establishes no dependence between the texts, and
Gregory supplies neither a definition for the parties nor a grant
in case 02.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
the key in `python3.12 -B -m casaubon.patristics oration-31 18`.
The XML header dates Arthur James Mason’s printed source to 1899 and
the digital publication to 2014. Neither dates the oration. The two
Greek extracts reproduce the local §18 with whitespace collapsed,
from [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Change the question, then change the evidence

Read down the first column as two attempts to translate the
Alexandrian dispute. If *hypostasis* means essence throughout,
one hypostasis and “three hypostases” give rival counts of essences
in the first two rows. If it means a person throughout, the last
three rows give the possible personal counts in this example.
To follow the speakers’ own explanations we have to cross from
the first row for §6 to the last for §5.

Each column of answers starts from one document’s grants. Here
`SUPPORTED` means that the claim alone follows, `OPPOSED` that only
its denial follows, and `OPEN` that neither follows from the selected
premises and rules.

| Question | `Tert25` | `362` |
| --- | --- | --- |
| `count(essences,one)` | SUPPORTED | SUPPORTED |
| `count(essences,three)` | OPPOSED | OPPOSED |
| `count(hypostases,one)` | OPEN | OPPOSED |
| `count(hypostases,two)` | OPEN | OPPOSED |
| `count(hypostases,three)` | OPEN | SUPPORTED |

The identical answers in the first two rows come from a single
premise in each document. An exact count of one essence rules out
three essences. Read the last row back up to the third and the
difference between the documents becomes clear. Only `362` supplies
three persons. From that grant the rule `hypostasesThreeExcludesOne`
derives `!count(hypostases,one)`, where `!` marks a denial. A
parallel rule excludes two persons.

Each exclusion concerns the same kind of thing as the premise.
That is why all three personal counts remain `OPEN` for `Tert25`,
even though its one grant settles both questions about essence.
The silence belongs to this reading of the excerpt. How far
Tertullian himself would have gone remains undecided.

The [study of wills](07-wills.md#replay-the-two-readings) tests the
same inference with the numbers reversed. Although `681` and `2014`
both grant two natural wills, the divine and human capacities to
will, `681` alone leaves open whether the person who acts has one
will. Cairo §8 supplies that count directly. In the Latin passage
we have two candidates for further evidence, *tres* and *non unus*.
We can tell what each contributes by trying them separately.

## Check the comparison

### Reproduction · one extra premise

On the stronger reading, *tres* counts personal subsistences.
The following exchange lets a reader T try that interpretation.
A question (`?`) checks what already follows, while an assertion
(`+`) checks the claim and then adds it as a personal commitment.
The comments after `#` give the expected answers.

In a fresh `python3.12 -B dialogue.py` session from the repository
root, T starts without documents, commitments or readings. Selecting
`Tert25` supplies one essence. T asks the same questions before and
after adding the hypothetical premise of three persons.

```dialogue
T uses Tert25
T ? count(essences,one)      # SUPPORTED
T ? count(hypostases,three) # OPEN
T ? count(hypostases,one)   # OPEN
T + count(hypostases,three)
T ? count(essences,one)      # SUPPORTED
T ? count(hypostases,three) # SUPPORTED
T ? count(hypostases,one)   # OPPOSED
```

The `+` move reports `OPEN` before recording T’s assumption. With
that commitment to three, T reaches the Alexandrian answers on
these counts without importing `362` or changing the evidence for
one essence.

### Reproduction · denying one person

On the weaker reading, *non unus* denies one person while *tres*
remains unclassified. A fresh `python3.12 -B dialogue.py` session
gives T the same empty start, free of the earlier assumption of three.

```dialogue
T uses Tert25
T ? count(hypostases,one)   # OPEN
T - count(hypostases,one)
T ? count(hypostases,one)   # OPPOSED
T ? count(hypostases,two)   # OPEN
T ? count(hypostases,three) # OPEN
T ? count(essences,one)     # SUPPORTED
```

The `-` move checks `!count(hypostases,one)` and reports `OPEN`
before recording T’s sole hypothetical commitment. Both trials
now rule out one person and retain the one essence supplied by
`Tert25`. Only the first picks three.

### Reproduction · can the other two Alexandrian grants recover three?

What if we start at Alexandria and withhold just the count of
persons? In a fresh `python3.12 -B dialogue.py` session A begins
without documents, commitments or readings and takes the other two
grants of `362` as hypothetical commitments. Both additions report
`OPEN` before commitment. A then keeps the personal reading for the
rest of the exchange.

```dialogue
A + count(essences,one)
A + sameessence(word,father)
A read hypostasis person
A ? three hypostases # OPEN
A ? one hypostasis   # OPEN
A uses 362
A ? three hypostases # SUPPORTED
A ? one hypostasis   # OPPOSED
```

A grants one essence and agrees that the Word and Father are of
the same essence. Even together those commitments leave both
personal questions open in this fragment. Adding `362` supplies
just one new formula, the count of three. From that direct grant
`hypostasesThreeExcludesOne` derives the denial of one.

### Reproduction · the two witnesses separately

In another fresh session the hypothetical readers T and A start
with no grants, commitments or readings. Each selects one document
and tries both senses in turn. The [reading commands](../../casaubon/dialogue.py#L31)
determine what the English phrases count. The explicit formula for
two asks about personal subsistences regardless of that choice.

```text
T uses Tert25
A uses 362
T read hypostasis essence
A read hypostasis essence
T ? one hypostasis      # SUPPORTED count(essences,one)
A ? one hypostasis      # SUPPORTED count(essences,one)
T ? three hypostases    # OPPOSED count(essences,three)
A ? three hypostases    # OPPOSED count(essences,three)
T read hypostasis person
A read hypostasis person
T ? one hypostasis      # OPEN count(hypostases,one)
A ? one hypostasis      # OPPOSED count(hypostases,one)
T ? count(hypostases,two) # OPEN count(hypostases,two)
A ? count(hypostases,two) # OPPOSED count(hypostases,two)
T ? three hypostases    # OPEN count(hypostases,three)
A ? three hypostases    # SUPPORTED count(hypostases,three)
push
T uses none
T ? count(essences,one) # OPEN count(essences,one)
pop
T ? count(essences,one) # SUPPORTED count(essences,one)
```

The last turns test the cautious reading of *unitatem*. Between
the [scope commands](../dialogues/README.md#commands) `push` and `pop`,
`T uses none` withholds T’s sole premise, leaving even one essence
open. The trial captures the loss of an exact count, though it
cannot express the positive idea of sharing. When `pop` restores
T’s source, the count of one essence has support again.

Immediately after T’s final question in the same session,
`T&A ? count(hypostases,three)` pools the premises for one turn.
A’s document alone suffices for the joint answer `SUPPORTED`.
Pooling thus conceals a difference we can still hear in the
separate replies. `T ? three hypostases` returns `OPEN` and
`A ? three hypostases` returns `SUPPORTED`.

### Reference · common conclusions and the original exchange

The comparison `python3.12 -B dialogue.py --common Tert25 362`
retains only conclusions that each document supports independently.
The two witnesses agree in affirming one essence and denying two
and three essences. How much of that agreement survives if we read
*unitatem* as describing what the three share and withhold the
exact count?

The answer depends on who must supply the premise. Two other
passages join Alexandria in granting one essence directly under
the local mappings. They are the [confession of the Trinity in the
letter to the western bishops](../../sources/03-constantinople/case.json#L25-L31)
(`382`) and [Anathema 1 of Constantinople II](../../sources/06-one-nature/case.json#L8-L11)
(`553`). Pool the Latin excerpt with any of these three witnesses
and the withdrawal changes nothing. The partner still supplies
the only premise Tertullian contributed to the pool.

Require each witness to answer for itself, or ask what follows
from the premises they grant in common, and the loss becomes visible.
With `362`, `382` and `553`, `Tert25` loses all three agreements by
either measure. Its sole grant supplied the affirmation and, by
exclusion, both denials. With that grant gone, nothing follows
from the Latin fragment. The [comparison with all 21 other
witnesses](../../tests/test_warrant_warrant_Tert25.py) finds no
agreement by either measure with the remaining eighteen even before
the withdrawal.

Why do the measures agree here? Among the grants in this collection,
the only way to reach any of the three conclusions is to start from
one essence. That premise alone suffices for all three, an instance
of the [least support theorem](../research/common-ground.md#why-do-all-the-denials-survive).
Imagine instead a reader who grants only `!count(essences,three)`.
What this reader denies outright, the editor of `Tert25` rules
out by inference from one essence. Withhold the count and we lose
one common conclusion. There was never a common premise to lose.

The [original exchange](../../sources/02-hypostasis/dialogue.txt),
replayed by `python3.12 -B -m casaubon run 02`, gives both invented
speakers `362` so that we can hear the difference their readings make
with the evidence held fixed. They take the explanations in reverse
order. Lucian’s first question is `AMBIGUOUS` until he specifies what
he is counting. He commits to one essence and Eusebius to three
personal subsistences. Their shared source already supports both
claims.

Lucian now borrows Eusebius’s sense of the word but keeps his own
number. At line 13 “one hypostasis” is `OPPOSED` because Lucian is
asking about personal subsistences, of which their shared source
counts three. Once he again takes *hypostasis* to mean essence,
the same words at line 15 give `SUPPORTED`. His commitment to one
essence has stood throughout.

To establish `OPPOSED` at line 13 we need two different results.
In the [generated answers](../../agda/Sessions.agda#L195), `proof-4`
derives the signed denial from the count of three. Could Lucian
also prove the affirmation? The second proof, `absent-1`, shows
that any such derivation in this context would yield an element
of the empty type, which has none. This proves that the affirmation
cannot be derived. A signed denial alone would leave that question
unanswered.

Casaubon works forward from the premises to collect all their
consequences and backward from each claim to build a certificate
that a proof checker can verify. Both searches use the same
premises and rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the contexts emitted for the original dialogue judgments. The
additional trials above run in Python. Neither check settles
how far the parties went in accepting one another’s language.

## Whose essence is one?

Suppose we credit the synod with both counts. Can we then dispense
with the third premise, that the Word shares the Father’s essence?
Someone who takes Father, Son and Spirit to be the three of §5 and
the bearers of the one essence of §6 may well hear that relation in
the two explanations together. But neither count names a bearer.
To draw the inference we would have to identify the three and say
how the one essence belongs to them. The editor records the relation
directly. The [rules for exact counts](../../casaubon/corpus.py#L94-L101)
alone could never supply it.

The difference shows up in a comparison with the [creed of 381
and the letter of 382](../../sources/03-constantinople/case.json).
In the clause about the Son, `381` shares just that relation with
Alexandria. The letter’s confession of the Trinity shares both
counts as well. Withhold the relation from `362` and the first
agreement disappears altogether, while six conclusions remain in
common with the letter.

The [comparison](../../tests/test_warrant_warrant_362.py) takes
each Alexandrian premise out in turn, leaving the other 21 witnesses
intact. It asks first what each witness and Alexandria can establish
independently, then what follows if we begin only with the premises
they share. Both questions give the same losses. Every witness in
a row loses agreement with Alexandria on all the signs in that row.

| Premise withheld from `362` | Agreements lost per witness | Affected witnesses | Total losses |
| --- | --- | --- | ---: |
| Word and Father share an essence | `sameessence(word,father)` | `325`, `381`, `382`, `451` | 4 |
| One essence | `count(essences,one)`, `!count(essences,two)`, `!count(essences,three)` | `Tert25`, `382`, `553` | 9 |
| Three personal subsistences | `count(hypostases,three)`, `!count(hypostases,one)`, `!count(hypostases,two)` | `382`, `553` | 6 |

Withholding the relation affects the most partners, **four**, each
losing just one agreement. Withholding **one essence** affects only
three partners but costs **nine signed agreements** across them.
Each loses the affirmation and two denials. Withholding either count
reduces Alexandria’s own conclusions from seven to four, whereas
withholding the relation leaves six. Tertullian makes the difference
between nine and six across the collection, precisely because the
editor takes *unitatem* to count essences and leaves *tres* unclassified.

Why do the two questions agree? This is an instance of the
[least support theorem](../research/common-ground.md#why-do-all-the-denials-survive).
Among the direct premises available in this collection, each of the
seven Alexandrian conclusions requires the single premise at the
left of its row, which also suffices for it. Thus any two witnesses
that reach the conclusion share a premise from which to prove it.
Conversely, each can use any proof from their common premises.
The argument still holds after any deletion from either record.

The [Twelfth Anathema](../../sources/04-ephesus/case.json) shows
why we need both questions. Even if we retain only crucifixion in
`Cyril12`, the editor’s rule still gives us suffering in the flesh.
On the [reading of Letter 101](12-gregory.md) that credits Gregory
with actual suffering, the two witnesses still agree on the event,
but they have lost their common premise for it. If Gregory affirms
only the capacity to suffer, there was no such agreement to lose.

Even an unchanged agreement can hide a difference of grounds.
In the [second letter to Nestorius, recorded under `431`](../../sources/04-ephesus/case.json),
Cyril attributes suffering to the child and identifies the child
with the Word. That route to the same event shares no premise
with the Twelfth Anathema, even before we shorten it. By contrast,
the [council of 553](../../sources/06-one-nature/case.json) shares
the crucifixion premise throughout. Neither comparison would appear
in a list of losses. Only the second retains a common proof.

### Could the two counts do the work of the third premise?

The same council lets us test what an editor would commit to by
making the Alexandrian inference a general rule. The [mapping of
Anathema 1](../../sources/06-one-nature/case.json#L8-L11) gives
`553` one essence and three personal subsistences. Nowhere in the
selected grants does it say that the Word shares the Father’s
essence. Suppose, just for this trial, that wherever both counts
occur we may infer `sameessence(word,father)`. For `553` the relation
changes from `OPEN` to `SUPPORTED` without our adding a word to the
record. Under the registered rules the selected fragment supports
neither the relation nor its denial.

At Alexandria the trial rule lets us drop the direct grant and
recover all seven conclusions. What we lose depends on whom we
ask to share the proof. In [Nicaea’s profession of 325](../../sources/catalog.json#L33-L47),
the phrase *ὁμοούσιον τῷ πατρὶ* gives us the relation directly.
Although the [Nicene mapping](../../sources/01-nicaea/case.json#L8-L13)
supplies neither count, it shares that direct grant with the full
Alexandrian record. After the omission `325` and `362` still agree
independently, but their common premises no longer prove the relation.
The letter of `382` shares both counts with Alexandria, so it retains
both the agreement and the common proof.

This is the [test for a fixed witness](../research/theory.md#when-is-a-particular-comparison-safe)
in its simplest form. Once we remove the direct grant from Alexandria,
the only remaining route to the relation needs both counts. A partner
can share that route exactly when it supplies both. An editor might
instead find the warrant in the explanations exchanged at Alexandria.
To justify that local reading we would need wording tying the named
persons to the one essence in a confession both parties endorsed.
Such evidence could warrant the third grant in `362` without changing
how we read Anathema 1.

## Which witnesses survive a change of editor?

If we want to discover which sense a reader gives to *hypostasis*,
even silence can be informative. Ask about one hypostasis. Lucian
moves from support to opposition when he changes from essence to
person, while a reader of Tertullian moves from support to silence.
Either change makes the reader’s choice visible. This is what it
means here for a document to **distinguish** two readings.

The search for [minimum selections](../research/witnesses.md#why-two-become-five)
asks how few documents can preserve such distinctions. Before we
rely on either witness, we need to know how much of its usefulness
depends on the editor who assigned its grants.

### What did the parties agree to count?

The [local account of the *Tomus*](../../sources/02-hypostasis/README.md)
reports mutual acceptance. Does accepting another party’s explanation
of *hypostasis* commit the hearer to using its count? **Agreement**,
the registered reading of `362`, credits the synod with both counts,
**E** (`count(essences,one)`) and **H** (`count(hypostases,three)`).
At the other extreme, **Accommodation** allows each party to recognise
the other’s usage while withholding both counts from the joint formula.

What might warrant attributing just one count to the synod?
**Essence** takes the identification of *hypostasis* with essence in
§6 as grounds for affirming one essence together, leaving the count
of three to the speakers in §5. Yet those speakers distinguish three
*real* subsistences while rejecting three separate gods. An editor
might take that distinction as the substance of the agreement and
read §6 as explaining how the other party could say “one” without
denying the three. The hypothetical **Subsistences** reading thus
attributes H to the synod and E only to the speakers of §6.

All four mappings retain **R** (`sameessence(word,father)`) as a
direct grant. This keeps Alexandria’s common premise with Nicaea
fixed even under Accommodation, where neither count remains.
We set aside the trial rule and vary only what the synod agreed
to count. The summary alone does not establish R, which by itself
entails neither count. Although the [local XML inventory](../../sources/_texts/first1k/README.md)
includes other works under Athanasius, it supplies no Greek text of
the *Tomus* against which to test either asymmetry.

In `Tert25` the question of whose words we are reading arises within
a single sentence. Tertullian quotes *Ego et pater unum sumus* in
the [25.1 excerpt](../../sources/catalog.json#L271-L283). The
[Clementine text of John 10:30](../../sources/_texts/john-clementine.txt#L468)
also has *unum sumus*, but the surrounding contrast *unum … non unus*
belongs to Tertullian’s explanation. The verse supplies no technical
noun for *tres*. This [edition of John](../../sources/_texts/README.md)
serves only for comparison, leaving the catalog wording intact and
adding no grant.

How much weight should we give *non ad numeri singularitatem*?
Where **Substance** retains the registered E, **Sharing** withholds
even that count. The empty list of grants for Sharing reflects the
limits of the available predicates.

Either reading can accommodate **D** (`!count(hypostases,one)`) if
we take the “person” supplied by the gloss in the technical sense
of personal subsistence. Adding D to Substance gives **Gloss** and
adding it to Sharing gives **Denial**. Neither move commits us to a
positive personal count. As a further stress test, **Three** takes
*tres* to supply H alongside E. Here D follows by exclusion without
a further direct grant.

Each row replaces one document’s grants in full for the sake of
the trial. To see whether the witness distinguishes the senses of
a phrase, we compare the verdicts for the same number **within the
same row**, first as a count of essences and then of persons.

| Mapping | Grants | One essence | One person | Three essences | Three persons |
| --- | --- | --- | --- | --- | --- |
| Agreement | R E H | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED |
| Essence | R E | SUPPORTED | OPEN | OPPOSED | OPEN |
| Subsistences | R H | OPEN | OPPOSED | OPEN | SUPPORTED |
| Accommodation | R | OPEN | OPEN | OPEN | OPEN |
| Substance | E | SUPPORTED | OPEN | OPPOSED | OPEN |
| Gloss | E D | SUPPORTED | OPPOSED | OPPOSED | OPEN |
| Three | E H | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED |
| Sharing | — | OPEN | OPEN | OPEN | OPEN |
| Denial | D | OPEN | OPPOSED | OPEN | OPEN |

Agreement and Three give identical answers to all four questions.
Only at Alexandria, however, do we have a report of speakers
explaining what they count. To reach the same answers for the
Latin, the editor has to supply a technical sense for *tres*.

Essence and Substance also agree. Withholding the Alexandrian
count of three in Essence leaves us with the same answers as the
registered reading of the Latin in Substance. In either row a change
from essence to person takes us from support to silence for one
hypostasis and from opposition to silence for three. Both rows
therefore distinguish the two senses of each phrase even though
neither settles a personal count.

Subsistences leaves both essence questions open. It still distinguishes
the senses of both phrases, just as Agreement and Essence do. To see
which explanation carries the argument, we can [observe each sign
separately](../research/observations.md#does-keeping-less-evidence-simplify-the-lattice).
With affirmative evidence alone, Essence distinguishes only “one
hypostasis” and Subsistences only “three hypostases”. With denials
alone the result reverses. One essence rules out three essences,
whereas three personal subsistences rule out one person. Neither
denial tells us how many things of the other kind there are.

Nothing in either local record ties a view of synodal assent to a
particular reading of the Latin. We therefore pair each of the four
choices for `362` with each of the five for `Tert25`, keeping each
document’s mapping fixed across both numbers. The [Agda lemma Independent.combine](../../agda/Observations.agda)
explains why independence matters. For a fixed phrase, suppose that
each document admits a choice giving both readings the same verdict.
If we can choose independently, all those ties can occur together.
The lemma warrants neither the independence assumption nor the
mappings.

In 18 of 20 assignments at least one of the two witnesses
distinguishes both phrases on its own. In the other two even the
pair falls short. Accommodation with Sharing loses both distinctions,
whereas Accommodation with Denial loses only “three hypostases”.
Even without either positive count, the denial rules out one
person while leaving one essence open.

### Which minimum selections still work across all seven phrases?

Under the original readings, four of the 22 documents can each
distinguish the senses of both hypostasis phrases. Of those four,
only `382` and `553` do so across all 20 choices. The other two,
`362` and `Tert25`, are the only documents whose mappings vary
in these trials. The remaining 20 keep their registered grants.

Across the collection, seven phrases yield eleven pairs of readings
when we compare only readings of the same phrase. To tell each pair
apart we need at least one document that answers differently on the
two readings. Now suppose we lose that document. The distinction
survives exactly when a second document can make it too. This is
the [deletion theorem](../../agda/Separation.agda#L103) applied to
each phrase. The result named `classification` in that file requires
the selection to work both before and after any single loss.

That explains why Essence and Subsistences can be interchangeable
for this purpose despite the reversal of signs. What matters for
each pair is which documents give different answers. If those
documents stay the same, so do the witnesses left after any
deletions.

The [finite check](../../tests/test_foundations_hypostasis.py) compares
full verdicts using [`assess` and `distinctions`](../research/observations.md).
Starting with the empty selection, it examines successively larger
subsets of the 22 documents under the registered readings. Two
documents suffice to distinguish every pair of readings. It takes
five to do so after any single loss. In each search the check stops
after examining every selection of the first size that works.

The trial mappings can only remove distinctions from this baseline.
A selection that failed before cannot succeed under a new mapping,
so we need retest only the original winners.

**Both minimum pairs survive every choice.** Each combines `553` with
`681` or `2014`, so neither relies on the disputed passages. The
cost of uncertainty appears only when we require a second witness.
Each entry below counts how many of the 18 minimum five-document
selections still work after every possible single deletion.

| 362 / Tert25 | Substance | Gloss | Three | Sharing | Denial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agreement | 18 | 18 | 18 | 12 | 12 |
| Essence | 18 | 18 | 18 | 12 | 12 |
| Subsistences | 18 | 18 | 18 | 12 | 12 |
| Accommodation | 12 | 12 | 12 | 6 | 6 |

With `Tert25` fixed at its registered E, the Substance column gives
the same 18 selections for Agreement, Essence and Subsistences.
If `553` disappears, the task of distinguishing both hypostasis
phrases falls to `362`, `Tert25` or `382`, six times apiece. Either
Alexandrian count suffices. Only Accommodation loses the six
selections containing `362`, leaving **twelve** across all four
Alexandrian readings.

Allowing the Latin reading to vary as well puts the six selections
containing `Tert25` at risk. Even Denial cannot distinguish the
two readings of “three hypostases”. **Six selections work across
all twenty assignments.** Alongside `553`, `681`, `2014` and `382`,
each has one witness to suffering
from `431`, `Nestorius`, `Cyril12`, `Leo28`, `451` or `Gregory101`.

Why does it matter that `382` holds that place? Suppose `Tert25`
takes it instead and `451` is the fifth member. A change from Gloss
to Denial might seem harmless, since the claim of one person remains
OPPOSED. Yet dropping the count of substance removes the reason to
exclude three essences. If we now lose `553`, all four remaining
documents give the same verdict to both readings of “three hypostases”.

### Can one comparison survive alone?

The change from Sharing to Denial isolates what the denial alone
can do. In a fresh `python3.12 -B dialogue.py` session B starts
without documents, commitments or readings and uses explicit
formulas throughout. All four initial questions return OPEN, as
does the denial itself before commitment. Afterwards only the
claim that there is one person is OPPOSED.

```dialogue
B ? count(essences,one)
B ? count(hypostases,one)
B ? count(essences,three)
B ? count(hypostases,three)
B - count(hypostases,one)
B ? count(essences,one)
B ? count(hypostases,one)
B ? count(essences,three)
B ? count(hypostases,three)
```

Deleting the four questions about three leaves the smallest
exchange that shows both readings of “one” before and after the
change, with the same empty start. The answers move from
OPEN / OPEN to OPEN / OPPOSED.

```dialogue
B ? count(essences,one)
B ? count(hypostases,one)
B - count(hypostases,one)
B ? count(essences,one)
B ? count(hypostases,one)
```

The Python check for the mapping tables, selections and both
transcripts runs from the repository root.

```sh
python3.12 -B -m unittest tests.test_foundations_hypostasis
```

B’s denial makes the two senses of one hypostasis distinguishable
while leaving the number of persons undecided. The speakers in §5
supply what the denial lacks when they count three real subsistences.
Once the speakers in §6 explain that they are counting essence,
the apparent contradiction disappears. To go further we would need
evidence that those who accepted the explanation in §5 also affirmed
the count of three themselves. That is more than the local
summary can settle.
