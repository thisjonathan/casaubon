# Does unity of substance settle the number of hypostases?

How much does one essence tell us about “three hypostases”? If
*hypostasis* means essence, one rules out three. If it means a personal
subsistence, **one essence leaves the count open**. Both local readings
grant one essence. Only the Alexandrian agreement supplies a second
count, even though Tertullian’s Latin already says *tres*.

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

The [local catalog](../../sources/catalog.json#L271) entry
`tertullian-unity` credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml).
Its transcription reads

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

The catalog gloss begins “The three are one thing, not one person.”
“Person” supplies a noun for *unus*. The temptation is to carry that
noun back to *tres* and take the three as three hypostases. That step
would settle the personal count. Yet even a denial of one person would
leave two and three undecided under the [count rules](../../casaubon/corpus.py#L94).
The excerpt gives the three no technical label.

The [case mapping](../../sources/02-hypostasis/case.json) takes
*ad substantiae unitatem* as an exact count. The sole direct grant for
`Tert25` is `count(essences,one)`. A more cautious reading stresses
*non ad numeri singularitatem*. Unity might describe what the three
share without assigning an exact number even to substance.

### 362 · Athanasius and the Alexandrian synod

In the [local account](../../sources/02-hypostasis/README.md) of the
[*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm),
the speakers in §5 distinguish three real subsistences while rejecting
three separate gods. The other party in §6 uses *hypostasis* for essence.
Each accepts the other’s explanation. Here the evidence is a summary
and mapping. There is no local Greek transcription for this key.
Neither external edition was consulted.

The [three direct grants](../../sources/02-hypostasis/case.json#L7)
under “Tomus ad Antiochenos §§5–6, senses agreed” are
`count(essences,one)`, `count(hypostases,three)` and
`sameessence(word,father)`. The mapping preserves both explanations
without fixing the sense of every occurrence of *hypostasis*. The
reason to count three subsistences comes from §5. It would disappear
if all we retained were the count of essences.

## Does counting things together tell us their nature?

In [Oration 31 §18](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1537)
Gregory of Nazianzus gives his interlocutor the first word. The English
renderings here are tentative local glosses.

> Συναριθμεῖται, φής, τὰ ὁμοούσια·

“Things of the same essence, you say, are counted together.” The
“you say” marks the rule Gregory is about to challenge. His interlocutor
reserves separate enumeration for things unlike in essence. On that
account, the choice between “three” and “one, one, one” would reveal
what the speaker believed about essence. Gregory asks where this rule
came from. Has his opponent forgotten what number indicates?

> πᾶς ἀριθμὸς τῆς ποσότητος τῶν ὕπο κε ὑποκειμένων μέν ὢν ἐστὶ δηλωτικός, οὐ τῆς φύσεως τῶν πραγμάτων ;

“Every number indicates the quantity of the things in question,
not their nature?” The awkward sequence *ὕπο κε ὑποκειμένων* stands
as transmitted in the XML. The gloss follows the contrast between
quantity and nature. Gregory counts a lion, a goat and a cock together
as three despite their differences. Conversely, he finds two cherubim
counted singly despite their likeness.

At Alexandria the speakers have to explain what they count *as a
hypostasis*. If the term always meant essence, §5’s three would
contradict §6’s one. The reported explanations give grounds for
distinguishing the two counts. Gregory’s examples show why a numeral
alone cannot supply those grounds. His “one, one, one” enumerates
units separately, whereas the Alexandrian “one” gives a total on
the essence reading. The comparison establishes no dependence between
the texts. Gregory supplies neither a definition for the parties nor
a grant in case 02.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
the key in `python3.12 -B -m casaubon.patristics oration-31 18`.
The XML header dates Arthur James Mason’s printed source to 1899 and
the digital publication to 2014. Neither dates the oration. The two
Greek extracts reproduce the local §18 with whitespace collapsed,
from [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Change the question, then change the evidence

Changing the sense of “three hypostases” changes the question. Holding
the personal sense fixed reveals where the witnesses differ.

| Question | `Tert25` | `362` |
| --- | --- | --- |
| `count(essences,one)` | SUPPORTED | SUPPORTED |
| `count(essences,three)` | OPPOSED | OPPOSED |
| `count(hypostases,one)` | OPEN | OPPOSED |
| `count(hypostases,two)` | OPEN | OPPOSED |
| `count(hypostases,three)` | OPEN | SUPPORTED |

In `362`, `hypostasesThreeExcludesOne` derives the signed denial
`!count(hypostases,one)` from three hypostases. The same rule scheme
excludes two. It stays within the kind counted. In `Tert25` neither
sign follows for any personal count from one through three. `OPEN`
describes the reach of these grants and rules alone. It leaves
Tertullian’s further commitments undecided.

The [study of wills](07-wills.md#replay-the-two-readings) tests the same
inference with the numbers reversed. Both `681` and `2014` grant two
natural wills. Does that settle whether there is one personal will?
The question remains open with `681` alone. Cairo §8 supplies one
personal will directly. In each comparison the second count needs
evidence of its own.

## Check the comparison

### Reproduction · one extra premise

The counterfactual reading of *tres* takes just one new commitment.
In a fresh `python3.12 -B dialogue.py` session from the repository root,
T starts without documents, commitments or readings. Explicit formulas
keep the questions fixed. Comments give expected verdicts.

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

The `+` move reports `OPEN` before recording T’s assumption. It
gives T the Alexandrian answers on these counts without importing
`362` or changing the evidence for one essence.

### Reproduction · denying one person

What if T takes *non unus* to deny one person but leaves *tres*
unclassified? Start a fresh `python3.12 -B dialogue.py` session so
the earlier assumption of three does not carry over.

```dialogue
T uses Tert25
T ? count(hypostases,one)   # OPEN
T - count(hypostases,one)
T ? count(hypostases,one)   # OPPOSED
T ? count(hypostases,two)   # OPEN
T ? count(hypostases,three) # OPEN
T ? count(essences,one)     # SUPPORTED
```

The `-` move checks `!count(hypostases,one)` (`OPEN`) before adding it
as T’s sole hypothetical commitment. Both trials rule out one person.
Only the first picks three. In both, `Tert25` still supplies one essence.

### Reproduction · can the other two Alexandrian grants recover three?

In a fresh `python3.12 -B dialogue.py` session A begins without documents,
commitments or readings. Two hypothetical commitments retain everything
in `362` except the personal count. Both additions report `OPEN` before
commitment. The reading then stays fixed.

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

Even with the Word and Father explicitly of the same essence, neither
personal count follows in this fragment. Adding `362` supplies just one
new formula. Three is now a direct grant and the denial of one follows
by `hypostasesThreeExcludesOne`.

### Reproduction · the two witnesses separately

In another fresh session, hypothetical readers T and A begin with no
grants, commitments or readings. Each selects one document. The
[reading commands](../../casaubon/dialogue.py#L31) determine what the
English phrases count. The formula for two bypasses that choice.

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

The counterfactual `T uses none` withholds T’s sole premise. Even one
essence becomes open, as on the cautious reading of *unitatem*. This
trial cannot express the positive idea of sharing. The
[scope commands](../dialogues/README.md#commands) restore T’s source on `pop`.

In this same two-witness session, immediately after T’s final question,
`T&A ? count(hypostases,three)` pools the premises for one turn.
Its `SUPPORTED` comes from A’s document alone. Asked separately again,
`T ? three hypostases` still returns `OPEN` and `A ? three hypostases`
returns `SUPPORTED`.

### Reference · common conclusions and the original exchange

`python3.12 -B dialogue.py --common Tert25 362` compares the witnesses
independently. Only one essence and the denials of two and three essences
follow from each document.

`python3.12 -B -m casaubon run 02` replays the
[original exchange](../../sources/02-hypostasis/dialogue.txt).
The invented speakers share `362` to hold the evidence fixed and take
the explanations in reverse order. Lucian’s first question is
`AMBIGUOUS`. He commits to one essence and Eusebius to three personal
subsistences. Lucian’s temporary switch to the personal reading makes
“one hypostasis” `OPPOSED` at line 13. Restoring the essence reading
gives `SUPPORTED` at line 15.

In the [generated answers](../../agda/Sessions.agda#L195) for line 13,
`proof-4` derives the denial. Separately, `absent-1` maps any derivation
of the affirmation to the empty type. Forward closure and backward
certificate search share premises and rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the emitted contexts of the canonical judgments. The additional trials
above run in Python. Neither check settles the historical reading.

## Which witnesses survive a change of editor?

The [minimum selections](../research/witnesses.md#why-two-become-five)
depend on what counts as a distinction. Even silence about personal
subsistences can distinguish the two readings if the fragment settles
the corresponding question about essence. What if an editor hesitates
over **both** the Alexandrian agreement and the Latin count?

### What did the parties agree to count?

On an ontological reading of `362`, acceptance of the two explanations
commits the synod to both counts. The report of *real* subsistences in
§5 weighs in favour of this reading. Yet a party can accept another's
usage without adopting its count as a formula of its own. On this
reading of verbal accommodation, what can an editor safely attribute
to the agreement as a whole?

Three trial mappings hold **R** (`sameessence(word,father)`) fixed as
a control from the case file. The summary alone does not independently
establish that relation. **Agreement** retains the registered counts
**E** (`count(essences,one)`) and **H** (`count(hypostases,three)`).
**Essence** accepts the §6 identification and counts one essence but
treats the §5 number as the speakers' own formulation. **Accommodation**
applies that caution to both parties. It withholds both numbers even
though the summary reports them. This is a stress test of attribution
to the joint agreement. R by itself entails neither count. The
[local XML inventory](../../sources/_texts/first1k/README.md) includes
other works under Athanasius. It supplies no *Tomus* text to adjudicate
the scope of assent.

For `Tert25`, the words *Ego et pater unum sumus* belong to the
quotation within the [25.1 excerpt](../../sources/catalog.json#L271-L283).
The [Clementine text of John 10:30](../../sources/_texts/john-clementine.txt#L468)
also has *unum sumus*. The surrounding contrast *unum … non unus*
belongs to Tertullian's explanation. The verse supplies no technical
noun for *tres*. This [edition of John](../../sources/_texts/README.md)
provides a comparison only. The catalog wording stands and no grant
is added.

**Substance** is the registered E. **Sharing** takes *non ad numeri
singularitatem* seriously enough to withhold E. Its empty list records
the limits of these predicates. **Gloss** and **Denial** respectively
add **D** (`!count(hypostases,one)`) to those two readings. Both carry
the supplied “person” in the gloss over to the technical personal axis.
That extra step need not license a positive count. **Three** goes
further as a stress test, assigning *tres* to H alongside E. Here D
follows by exclusion and costs no direct grant.

The table gives complete hypothetical replacements. For each number
the two columns compare essence and person **within the same row**.

| Mapping | Grants | One essence | One person | Three essences | Three persons |
| --- | --- | --- | --- | --- | --- |
| Agreement | R E H | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED |
| Essence | R E | SUPPORTED | OPEN | OPPOSED | OPEN |
| Accommodation | R | OPEN | OPEN | OPEN | OPEN |
| Substance | E | SUPPORTED | OPEN | OPPOSED | OPEN |
| Gloss | E D | SUPPORTED | OPPOSED | OPPOSED | OPEN |
| Three | E H | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED |
| Sharing | — | OPEN | OPEN | OPEN | OPEN |
| Denial | D | OPEN | OPPOSED | OPEN | OPEN |

The scope of synodal assent and the force of a Latin gloss are
different editorial decisions. Neither local record requires them to
move together. The trial therefore crosses all three rows for `362`
with all five for `Tert25`, keeping each choice fixed across both
numbers. In this two-document collection a single witness always
suffices when separation of both phrases is possible. In 13 of 15
assignments at least one row distinguishes both. Accommodation with
Sharing loses both distinctions. Accommodation with Denial loses
only “three hypostases”. Even selecting both documents then fails.
The [Agda lemma Independent.combine](../../agda/Observations.agda)
explains why local ties for a fixed pair can coexist under independent
choices. It cannot warrant the independence assumption or the mappings.

### Which minimum selections still work across all seven phrases?

The [finite check](../../tests/test_foundations_hypostasis.py) uses
[`assess` and `distinctions`](../research/observations.md) with full
verdicts. All other 20 keys stay fixed. For the two hypostasis phrases
alone, the four baseline singletons are `362`, `Tert25`, `382` and
`553`. Only the last two work across all 15 choices. For the full
vocabulary a selection must distinguish
each of the eleven within-phrase pairs in at least one document.
Survival after any one deletion requires two such documents per pair.
The test enumerates subsets of the 22 keys from size zero through
the first successful sizes, two and five respectively, under the
registered mapping. Every trial only removes distinctions relative
to that baseline. Thus only the original winners need retesting.

**Both minimum pairs survive every choice.** Each uses `553` with
`681` or `2014`. Neither depends on the disputed witnesses. The table
counts how many of the 18 minimum five-document selections still
work after every possible single deletion.

| 362 / Tert25 | Substance | Gloss | Three | Sharing | Denial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agreement | 18 | 18 | 18 | 12 | 12 |
| Essence | 18 | 18 | 18 | 12 | 12 |
| Accommodation | 12 | 12 | 12 | 6 | 6 |

**Six work without knowing either editor's choice.** Each contains
`553`, `681`, `2014` and `382`, plus one witness to suffering from
`431`, `Nestorius`, `Cyril12`, `Leo28`, `451` or `Gregory101`.
In the original 18, the place occupied by `382` could also go to
`362` or `Tert25`. That witness must distinguish both hypostasis
phrases if `553` disappears. For example, with `Tert25` instead of
`382` and `451` as the fifth member, changing Gloss to Denial leaves
the answer about one person OPPOSED. Yet after losing `553`, all
four remaining documents tie the readings of “three hypostases”.
The lost distinction depended on counting substance.

### Can one comparison survive alone?

In a fresh `python3.12 -B dialogue.py` session B starts with no books,
commitments or readings. Explicit formulas take B from Sharing to
Denial. The first four questions all return OPEN. The denial itself
is OPEN before commitment. Afterwards only the personal one is OPPOSED.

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

Deleting the four questions about three leaves the smallest exchange
showing both readings of “one” before and after the change, from the
same empty start. The answers go from OPEN / OPEN to OPEN / OPPOSED.

```dialogue
B ? count(essences,one)
B ? count(hypostases,one)
B - count(hypostases,one)
B ? count(essences,one)
B ? count(hypostases,one)
```

The mapping tables, selections and both transcripts are Python checks
from the repository root.

```sh
python3.12 -B -m unittest tests.test_foundations_hypostasis
```
