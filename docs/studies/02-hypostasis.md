# Does unity of substance settle the number of hypostases?

At Alexandria in 362, one party spoke of one
[*hypostasis*](../glossary/theology.md#hypostasis) and the other
of “three hypostases”. How could either accept the other’s answer?
In the account of the meeting, the bishops asked each party what
it counted.

Those who said three counted the Father, the Son and the Holy
Spirit. They distinguished three persons, or **personal subsistences**,
and denied that they meant three separate gods. In their sense of
the Greek word, “one hypostasis” would mean only one person. But
those who said one were counting what Father, Son and Spirit share,
the divine being or **essence**. They could affirm its unity without
denying the distinction between the three.

Although the account says that each party accepted the other’s
explanation, accepting a way of counting may fall short of making
the count one’s own. Can we cite both parties for the claim that
there are three persons, or only those who said “three hypostases”?

Even when both numbers occur in a single sentence, the personal
count can be hard to establish. In his earlier reading of John
10:30, Tertullian says that the three are one. What entitles us
to supply the noun *persons* after *three*?

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

In explaining how Jesus and the Father can be one, Tertullian puts
*tres* (three) and *unum* (one thing) side by side. The [local catalog](../../sources/catalog.json#L271)
credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml)
for the passage transcribed under `tertullian-unity`.

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

In the [25.1 excerpt](../../sources/catalog.json#L271-L283) Tertullian
quotes Jesus’ words *Ego et pater unum sumus*. The
[Clementine text of John 10:30](../../sources/_texts/john-clementine.txt#L468)
also has *unum sumus*. The number *tres* and the contrast
*unum … non unus* belong to Tertullian’s explanation. We use this
[edition of John](../../sources/_texts/README.md) only for comparison,
leaving the catalog wording intact and adding no premise.

The catalog gloss begins “The three are one thing, not one person.”
The translator supplies “person” for the masculine *unus*, set
against the neuter *unum*. Should we carry that noun back to *tres*?
If we do, we have a count of three persons. If we take only
*non unus* to refer to persons, we can rule out one while leaving
both two and three open under the [count rules](../../casaubon/corpus.py#L94).
Neither the verse nor Tertullian’s explanation in this excerpt
names personal subsistences as the things counted.

Tertullian does speak of unity of substance (*ad substantiae unitatem*).
The [case mapping](../../sources/02-hypostasis/case.json) takes this
to mean exactly one essence. In Casaubon a **grant** is a premise
the editor attributes directly to a passage. The sole grant for
this excerpt, labelled `Tert25`, is `count(essences,one)`. The first
word inside the parentheses tells us what to count and the second
gives the total.

Even this total is debatable. Since Tertullian expressly disclaims
numerical singularity (*non ad numeri singularitatem*), a cautious
reader might hear in *unity* a description of what the three
share without assigning an exact number to substance.

### 362 · Athanasius and the Alexandrian synod

For the synod, or assembly of bishops, we have a [local account](../../sources/02-hypostasis/README.md)
of the [*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm).
There is no local Greek transcription of these sections. Neither
external edition was consulted.

The speakers in §5 insist that the three are real. By rejecting
three separate gods they give the speakers in §6 a reason to
accept their language without surrendering divine unity. If each
party went only so far as to recognise the other’s use of the word,
the two counts would still be compatible, but we could cite
neither as a joint affirmation.

Under “Tomus ad Antiochenos §§5–6, senses agreed” the editor
credits the whole synod with both counts. The first of the
[three direct grants](../../sources/02-hypostasis/case.json#L7)
for `362` records what the speakers in §6 count as one,
`count(essences,one)`. The second records what the speakers in §5
count as three, `count(hypostases,three)`. In a formula
`hypostases` always counts persons. Reading the Greek word that
way in §6 as well would put the parties back in conflict.

The third grant, `sameessence(word,father)`, says that the Word
(the Son) shares the Father’s essence. Neither of the two count
formulas names the Word or the Father. Could the very act of
counting them together tell us that they share an essence?
Gregory of Nazianzus puts that argument to the test.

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

Gregory’s “one, one, one” would still give a total of three.
The “one” of §6 is itself a total. If both parties counted essences,
§5 would contradict §6 however we recited the numbers. What resolves
the difficulty is the speakers’ account of what each counts *as a
hypostasis*. The comparison implies no dependence between the texts.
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

Suppose we translate *hypostasis* throughout as essence. The
first two rows then put the rival totals to each document. If we
translate it throughout as person, the last three rows cover the
possible answers in this example. The speakers’ own explanations
take us across that divide, from the first row for §6 to the last
for §5.

Each column uses one document’s grants alone. Given those premises
and the rules, `SUPPORTED` means that only the claim follows,
`OPPOSED` that only its denial follows, and `OPEN` that neither
follows.

| Question | `Tert25` | `362` |
| --- | --- | --- |
| `count(essences,one)` | SUPPORTED | SUPPORTED |
| `count(essences,three)` | OPPOSED | OPPOSED |
| `count(hypostases,one)` | OPEN | OPPOSED |
| `count(hypostases,two)` | OPEN | OPPOSED |
| `count(hypostases,three)` | OPEN | SUPPORTED |

Both documents rule out three essences for the same reason.
An exact count of one excludes any other total for **the same
thing**. In `362` that rule works a second time, now starting from
three persons. The rule `hypostasesThreeExcludesOne` gives
`!count(hypostases,one)`, where `!` marks a denial, and a parallel
rule excludes two persons.

To see what the Latin leaves undecided, follow *three* down its
column. Three essences are ruled out, yet three persons remain as
open a possibility as one or two. Nothing in the sole grant for
`Tert25` lets us cross from one count to the other. That limit
belongs to this reading of the excerpt. Tertullian’s own view
beyond it remains undecided.

The [study of wills](07-wills.md#replay-the-two-readings) turns
the question around. Can we get a personal count of one from a
natural count of two? Although `681` and `2014` both count two
natural wills, the divine and human capacities to will, only Cairo
§8 supplies one will for the person who acts. The selected clauses
of `681` leave that question open. In Tertullian’s case we can look
for the missing evidence within the sentence itself. How much do
*tres* and *non unus* contribute separately?

## Check the comparison

### Reproduction · one extra premise

On the stronger reading, *tres* counts personal subsistences.
In a fresh `python3.12 -B dialogue.py` session from the repository
root, a reader T starts without documents, commitments or readings.
Selecting `Tert25` supplies one essence. T asks the same questions
(`?`) before and after asserting (`+`) that there are three persons.
An assertion checks the claim before adding it as T’s own commitment.
Comments after `#` give the expected answers.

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

Knowing that the Word and Father share an essence adds names to
the account of unity. It still gives A no total for persons. Only
one formula is new when A adds `362`, the count of three from which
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
asks what each witness can establish independently. Both affirm
one essence and deny two and three essences. What if we read
*unitatem* as sharing and withhold the exact count?

In a pool the change is invisible whenever the other witness
already supplies one essence. Besides Alexandria, two passages
do so under the local mappings, the [confession of the Trinity in the
letter to the western bishops](../../sources/03-constantinople/case.json#L25-L31)
(`382`) and [Anathema 1 of Constantinople II](../../sources/06-one-nature/case.json#L8-L11)
(`553`). Any of the three can replace Tertullian’s entire contribution.

To see what we lose, we can compare the conclusions each witness
reaches on its own, or start with just the premises both grant and
see what follows. With `362`, `382` and `553`, `Tert25` loses all three
agreements by either measure. Without its one premise the Latin
fragment can establish nothing. The [comparison with all 21 other
witnesses](../../tests/test_warrant_warrant_Tert25.py) finds no
agreement by either measure with the remaining eighteen even before
the withdrawal.

The two measures coincide here because every path to any of these
three conclusions from the collection’s grants starts at one essence.
Anyone who reaches even one conclusion therefore shares grounds
for all three. This is an instance of the [least support theorem](../research/common-ground.md#why-do-all-the-denials-survive).

Imagine instead a reader who grants only `!count(essences,three)`.
That reader denies outright what the editor of `Tert25` infers from
one essence. Withhold the count and we lose a common conclusion.
There was never a common premise to lose.

The [original exchange](../../sources/02-hypostasis/dialogue.txt),
replayed by `python3.12 -B -m casaubon run 02`, holds the evidence
fixed instead. Both invented speakers use `362` and take the
explanations in reverse order. Lucian’s first question is
`AMBIGUOUS` until he says what he counts. He commits to one essence
and Eusebius to three personal subsistences, both already supported
by their shared source.

Lucian then borrows Eusebius’s sense of the word but keeps his
own number. At line 13 “one hypostasis” is `OPPOSED` because it
now means one person. At line 15 the same words again mean one
essence and return `SUPPORTED`. The change of reading never alters
Lucian’s earlier commitment.

Why does line 13 require two proofs? In the [generated answers](../../agda/Sessions.agda#L195),
`proof-4` derives the denial of one person from the count of three.
That settles only half the question, since a reader could have
grounds for both a claim and its denial. Here `absent-1` shows
that any proof of the affirmation in Lucian’s context would give
an element of the empty type, which has none. This second argument
establishes that the affirmation cannot be derived.

Casaubon works forward from the premises to collect all their
consequences and backward from each claim to build a certificate
that a proof checker can verify. Both searches use the same
premises and rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the contexts emitted for the original dialogue judgments. The
additional trials above run in Python. Neither check settles
how far the parties went in accepting one another’s language.

## Whose essence is one?

A count can tell us how many without telling us who. Someone
reading §§5–6 together may well identify Father, Son and Spirit
as the three who share the one essence. On that reading the Word
shares the Father’s essence. But neither count names a bearer, so
we still need grounds for identifying the three and attributing
the one essence to them. The editor supplies the relation directly.
The [rules for exact counts](../../casaubon/corpus.py#L94-L101)
can exclude rival totals but cannot supply names.

The difference shows up in a comparison with the [creed of 381
and the letter of 382](../../sources/03-constantinople/case.json).
In the clause about the Son, `381` shares just that relation with
Alexandria. The letter’s confession of the Trinity shares both
counts as well. Withhold the relation from `362` and the first
agreement disappears altogether, while six conclusions remain in
common with the letter.

The [comparison](../../tests/test_warrant_warrant_362.py) removes
one Alexandrian premise at a time and leaves all 21 partners intact.
Whether we compare independent conclusions or reason from common
premises, each partner listed loses every affirmation or denial
in its row.

| Premise withheld from `362` | Agreements lost per witness | Affected witnesses | Total losses |
| --- | --- | --- | ---: |
| Word and Father share an essence | `sameessence(word,father)` | `325`, `381`, `382`, `451` | 4 |
| One essence | `count(essences,one)`, `!count(essences,two)`, `!count(essences,three)` | `Tert25`, `382`, `553` | 9 |
| Three personal subsistences | `count(hypostases,three)`, `!count(hypostases,one)`, `!count(hypostases,two)` | `382`, `553` | 6 |

Removing the relation affects the most partners, **four**, yet
costs the fewest agreements. Each count carries two denials with
it, so each partner affected by the loss of a count loses three
agreements. Alexandria itself keeps six of its seven conclusions
if we remove the relation and only four if we remove one of the
counts. The difference between **nine** losses and **six** across
the collection comes entirely from Tertullian. The editor takes
*unitatem* to count essences and leaves *tres* unclassified.

Each row illustrates the [least support theorem](../research/common-ground.md#why-do-all-the-denials-survive).
Among the collection’s direct premises the one at the left is
necessary and sufficient for each conclusion in its row. Two
witnesses that reach that conclusion independently must therefore
share the premise that proves it. Conversely, any proof from shared
premises is available to each witness. This explains why the two
comparisons agree even after any deletion from either record.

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

What could we learn about Lucian’s reading from his answers alone?
For “one hypostasis” he moves from support to opposition when he
changes from essence to person. A reader of Tertullian moves from
support to silence. Even silence makes the choice visible if the
other reading has a definite answer. A document **distinguishes**
two readings whenever their answers differ.

The search for [minimum selections](../research/witnesses.md#why-two-become-five)
asks how few documents can preserve such distinctions. Before
relying on these two we need to know which distinctions survive
when editors disagree over what the passages grant.

### What did the parties agree to count?

The [local account of the *Tomus*](../../sources/02-hypostasis/README.md)
allows a range of judgments about assent. At one extreme,
**Agreement**, the registered reading of `362`, credits the synod
with both one essence, **E** (`count(essences,one)`), and three
personal subsistences, **H** (`count(hypostases,three)`). At the
other, **Accommodation** takes mutual acceptance as evidence that
each party recognises the other’s usage and withholds both counts
from the joint formula.

An editor might also give one explanation more weight. **Essence**
takes the definition in §6 as the basis for a joint affirmation
of E and attributes H only to the speakers in §5. **Subsistences**
takes the insistence on three *real* subsistences without three
separate gods in §5 as the substance of the agreement. On that
reading the synod affirms H, while §6 explains how one party could
say “one” without denying the three. The editor attributes E
only to the speakers in §6.

All four readings set aside the trial rule and retain **R**
(`sameessence(word,father)`) directly. Holding R fixed preserves
the common premise with Nicaea even under Accommodation and lets
us vary just the counts. R alone entails neither count, and the
summary alone does not establish R. Although the [local XML inventory](../../sources/_texts/first1k/README.md)
includes other works under Athanasius, it supplies no Greek text of
the *Tomus* against which to test either asymmetry.

For `Tert25` the editor must decide how far Tertullian’s
explanation of *unum* warrants an exact count. **Substance**
retains the registered E. **Sharing** gives more weight to
*non ad numeri singularitatem* and withholds even that count.
Its empty list of grants reflects the limits of the available
predicates.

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

Agreement and Three give identical answers, though only the
Alexandrian account reports speakers explaining what they count.
For the Latin the editor has to supply a technical sense for *tres*.
Essence and Substance also agree. Both grant one essence and leave
the personal count open. Yet both distinguish the senses of each
phrase. Moving from essence to person takes us from support to
silence for “one hypostasis” and from opposition to silence for
“three hypostases”.

Subsistences leaves the essence questions open instead. Why does
it distinguish both phrases just as well? We can [observe each sign
separately](../research/observations.md#does-keeping-less-evidence-simplify-the-lattice).
If we listen only for affirmations, Essence distinguishes only
“one hypostasis” and Subsistences only “three hypostases”. For
denials the result reverses, since one essence rules out three
essences and three persons rule out one person. Each count does
double duty without telling us how many things of the other kind
there are.

Nothing in either local record ties a view of synodal assent to a
particular reading of the Latin. We therefore pair each of the four
choices for `362` with each of the five for `Tert25`, keeping each
document’s mapping fixed across both numbers.

Accommodation and Denial each leave three essences and three
persons open. The [Agda lemma Independent.combine](../../agda/Observations.agda)
explains why both witnesses can fail us at once. For a fixed pair
of readings, if each document admits a choice that gives them the
same answer, independent choices let all those ties occur together.
The lemma assumes independence and leaves the choices to the editor.

In 18 of the 20 assignments at least one witness distinguishes
both phrases on its own. The two exceptions differ over “one
hypostasis”. With Accommodation and Denial we can still tell the
readings apart because the Latin rules out one person and leaves
one essence open. With Accommodation and Sharing we lose both
distinctions.

### Which minimum selections still work across all seven phrases?

Even if Alexandria and Tertullian fall silent, the letter of `382`
and the council of `553` still distinguish both hypostasis phrases.
Of the four witnesses among 22 that do so under the registered
readings, only these two do so across all 20 assignments. We vary
`362` and `Tert25` alone.

To find the smallest selection that works for all seven phrases,
we need eleven comparisons. The two hypostasis phrases, “one will”,
“two wills” and “God suffered” each give us one pair of readings.
“One nature” and “one incarnate nature” have three readings each,
so each adds three pairs.

One witness per pair suffices until we ask what happens if we lose
that very witness. The [deletion theorem](../../agda/Separation.agda#L103)
(`classification`) says that a selection works before and after
any single loss exactly when each pair has at least two distinct
witnesses.
For this purpose Essence and Subsistences are interchangeable.
They reverse which distinction rests on a denial, yet both keep
`362` available for both hypostasis phrases.

The [finite check](../../tests/test_foundations_hypostasis.py) compares
full verdicts using [`assess` and `distinctions`](../research/observations.md).
Each search starts empty and tries successively larger subsets of
the 22 documents under the registered readings, examining every
selection of the first size that works. Since the trial mappings
can only remove distinctions, we need retest only the original
winners.

**Both minimum pairs survive every choice.** Each combines `553`
with `681` or `2014`, so neither relies on the disputed passages.
If we lose `553`, however, neither witness to wills can distinguish
essence from person or suffering in Christ’s humanity from suffering
in his divinity.

Surviving any single loss takes **five documents**. Every minimum
selection includes `553` and both witnesses to wills, `681` and
`2014`. The two remaining documents divide the work of `553` if we
lose it. Any of three witnesses for hypostasis (`362`, `Tert25` or
`382`) can go with any of six for suffering (`431`, `Nestorius`,
`Cyril12`, `Leo28`, `451` or `Gregory101`). The table counts how many
of these 18 selections still withstand every single deletion under
each combination of readings.

| 362 / Tert25 | Substance | Gloss | Three | Sharing | Denial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agreement | 18 | 18 | 18 | 12 | 12 |
| Essence | 18 | 18 | 18 | 12 | 12 |
| Subsistences | 18 | 18 | 18 | 12 | 12 |
| Accommodation | 12 | 12 | 12 | 6 | 6 |

The two ways of reaching **twelve** cost us different witnesses.
In the Substance column, where `Tert25` keeps its registered count
of one essence, either Alexandrian count preserves all 18 selections.
Only Accommodation costs us the six that rely on `362`, leaving
twelve that work across all four Alexandrian readings.

Now follow the Agreement row from Gloss to Denial. The six we
lose this time rely on `Tert25`. Take the selection with `Tert25`
for hypostasis and `451` for suffering and remove `553`. Both Latin
readings rule out one person, but only Gloss retains the count of
one essence that excludes three essences. Under Denial all four
remaining documents give the same answer to both readings of
“three hypostases”.

**Six selections work across all twenty assignments.** Each has
`382` alongside `553` for hypostasis, both witnesses to wills and
one of the six for suffering. Sharing and Denial look alike in the
table because it counts only selections that preserve *every*
distinction.

### Can one comparison survive alone?

In a fresh `python3.12 -B dialogue.py` session B starts without
documents, commitments or readings and uses explicit formulas
throughout. With no grants, as in Sharing, all four questions
return OPEN. B then moves to Denial by ruling out one person.
The denial itself returns OPEN before commitment. Afterwards
only the claim that there is one person is OPPOSED.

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

B can now tell the two senses of “one hypostasis” apart without
knowing how many persons there are. That is how far the “person”
in the gloss of *non unus* can take us on its own. In §5 we have
what the gloss lacks, an explicit count of three real subsistences.
To attribute that count to the whole synod we would need evidence
that those who accepted the explanation also affirmed the count
themselves. The local summary leaves that question open.
