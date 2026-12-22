# Does unity of substance settle the number of hypostases?

At Alexandria in 362, how could those who spoke of one [*hypostasis*](../glossary/theology.md#hypostasis)
accept the explanation of those who defended “three hypostases”?
Had both parties been counting essences, one would have ruled out
three. But the speakers who defended three were counting personal
subsistences. On the question of how many there are, **one essence
leaves the count open**.

The distinction makes room for reconciliation. Whether either party
had reason to affirm the other’s count is a further question.
Tertullian’s gloss on John 10:30 shows why it matters. As we read
the two passages here, both yield one essence. Yet only the
Alexandrian agreement supplies a count of personal subsistences,
even though Tertullian’s Latin already says *tres*.

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

Tertullian puts *tres* and *unum* side by side. The [local catalog](../../sources/catalog.json#L271)
credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml)
for the passage transcribed under `tertullian-unity`.

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

The catalog gloss begins “The three are one thing, not one person.”
“Person” supplies a noun for *unus* that we might be tempted to
carry back to *tres*. But to take the three as three hypostases is to
give them a technical name the excerpt lacks. Even if we take
*non unus* to deny one person, the [count rules](../../casaubon/corpus.py#L94)
give us no reason to choose between two and three.

Tertullian is more explicit about what the unity concerns. He
names substance, and the [case mapping](../../sources/02-hypostasis/case.json)
takes *ad substantiae unitatem* as an exact count. Hence the sole
premise granted directly to `Tert25` is `count(essences,one)`. Even
here *non ad numeri singularitatem* gives a cautious reader pause.
Unity might describe what the three share without assigning an
exact number even to substance.

### 362 · Athanasius and the Alexandrian synod

At Alexandria the bishops could ask the speakers themselves what
they counted. According to the [local account](../../sources/02-hypostasis/README.md)
of the [*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm),
the party questioned in §5 distinguishes three real subsistences
while rejecting three separate gods. The other party, speaking in
§6 of one *hypostasis*, means one essence. The account reports that
each party accepted the other’s explanation. Neither had to give
up its number to do so.

How much can we then attribute to the agreement as a whole? Under
“Tomus ad Antiochenos §§5–6, senses agreed” the [three direct grants](../../sources/02-hypostasis/case.json#L7)
for `362` are `count(essences,one)`, `count(hypostases,three)` and
`sameessence(word,father)`. This reading credits the agreement with
both counts without fixing the sense of every occurrence of
*hypostasis*. The warrant for counting three personal subsistences
comes from the explanation in §5 and would disappear if we kept
only the count of essences.

For `362` we have a summary and a mapping, with no local Greek
transcription. Neither external edition was consulted. We can see
why the speakers’ explanations matter by turning to a Greek argument
about how much the manner of counting can tell us.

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

Suppose a speaker who affirms one essence tries out the other
party’s sense of *hypostasis*. In the first two rows, one hypostasis
and “three hypostases” are rival counts of essences. In the remaining
rows the speaker counts personal subsistences. Each formula names
what is being counted before giving the number, so that across a
row we ask precisely the same question of Tertullian and the synod.

| Question | `Tert25` | `362` |
| --- | --- | --- |
| `count(essences,one)` | SUPPORTED | SUPPORTED |
| `count(essences,three)` | OPPOSED | OPPOSED |
| `count(hypostases,one)` | OPEN | OPPOSED |
| `count(hypostases,two)` | OPEN | OPPOSED |
| `count(hypostases,three)` | OPEN | SUPPORTED |

Both witnesses rule out three essences on the strength of the
one essence they affirm. Why, then, does only `362` rule out one
personal subsistence? The answer lies in the last row. From the
grant of three hypostases `hypostasesThreeExcludesOne` derives the
signed denial `!count(hypostases,one)`. The same scheme excludes
two. In each case the exclusion extends only to rival counts of
the same kind of thing.

That restriction explains all three instances of `OPEN` under
`Tert25`. For each personal count from one through three, neither
the claim nor its denial follows from the selected grants and rules.
How far Tertullian himself would have gone remains undecided.

The [study of wills](07-wills.md#replay-the-two-readings) tests the
same inference with the numbers reversed. Although `681` and `2014`
both grant two natural wills, `681` alone leaves the question of one
personal will open. Cairo §8 supplies that count directly. How much
can the Latin supply? We can try taking *tres* to count personal
subsistences and then ask how far a denial drawn from *non unus*
would take us without that reading of *tres*.

## Check the comparison

### Reproduction · one extra premise

On the stronger reading, *tres* counts personal subsistences.
In a fresh `python3.12 -B dialogue.py` session from the repository
root, T starts without documents, commitments or readings. After
selecting `Tert25`, T adds one hypothetical premise. The explicit
formulas keep the questions fixed on either side of that move.
Comments give the expected verdicts.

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
and three essences. Their common conclusions go no further.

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

The [generated answers](../../agda/Sessions.agda#L195) show what it
takes to establish `OPPOSED` at line 13. One proof, `proof-4`, derives
the signed denial. A second, `absent-1`, maps any derivation of the
affirmation to the empty type. Forward closure and backward
certificate search share premises and rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the emitted contexts of the canonical judgments, while the additional
trials above run in Python. Neither check settles how far the parties
went in accepting one another’s language.

## Which witnesses survive a change of editor?

Where Lucian’s change of reading takes him from support to opposition,
the same change for a reader of Tertullian leads from support to
silence. Either difference suffices to tell the readings apart.
That is why both witnesses figure in the search for
[minimum selections](../research/witnesses.md#why-two-become-five)
of documents that distinguish the readings. How much could we still
learn from the two passages if an editor hesitated over **both** the
Alexandrian agreement and the Latin count?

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
control from the case file. The summary alone does not establish R,
which by itself entails neither count. Although the [local XML inventory](../../sources/_texts/first1k/README.md)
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

Agreement and Three give identical answers to all four questions,
though they differ in what warrants the count of three. At Alexandria
the speakers explain what they count. In the Latin it is the editor
who assigns a technical sense to *tres*. Essence and Substance also
agree with one another, this time in leaving the personal count open.
Even so, each distinguishes the senses of both phrases. Against the
two open answers stand support for one essence and opposition to
three essences.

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

The seven phrases yield eleven pairs of readings, each pair belonging
to a single phrase. For each pair we need at least one document in
the selection that gives the two readings different verdicts. If the
distinction is to survive the loss of any one document, we need two
distinct witnesses for that pair. This is the [deletion theorem](../../agda/Separation.agda#L103)
applied to each phrase. It explains why the reversal of signs can
disappear from the results below. Whenever a document distinguishes
exactly the same pairs as before, every selection has the same
witnesses for each pair, even after any deletions.

The [finite check](../../tests/test_foundations_hypostasis.py) compares
full verdicts using [`assess` and `distinctions`](../research/observations.md).
Under the registered mapping it examines subsets of the 22 keys
from size zero through the first successes, at two documents for
the first requirement and five for the second. The trial mappings
can only remove distinctions relative to that baseline. Since no
selection that failed there can succeed in a trial, we need retest
only the original winners.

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

B can distinguish the two senses of one hypostasis even though
denying one person leaves the number of personal subsistences
undecided. At Alexandria the speakers in §5 supply what the denial
lacks by counting three real subsistences. Those who spoke of one
essence could accept that explanation without giving up their own
number. Whether they also made the count of three their own is
more than the local summary can settle.
