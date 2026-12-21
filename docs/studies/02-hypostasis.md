# Does unity of substance settle the number of hypostases?

At Alexandria in 362, how could those who spoke of one *hypostasis*
accept the explanation offered by those who defended “three hypostases”?
If both parties were counting essences, one would rule out three.
But those who spoke of three explained that they were counting
personal subsistences. On that reading **one essence leaves the count
open**.

The distinction makes room for reconciliation. What gives either party
reason to affirm the other’s count? Tertullian’s gloss on John 10:30
brings the difficulty into focus. Both passages, as read here, yield
one essence. Yet only the Alexandrian agreement supplies a count of
personal subsistences, even though Tertullian’s Latin already says
*tres*.

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

Tertullian puts *tres* and *unum* side by side. The [local catalog](../../sources/catalog.json#L271)
credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml)
for the passage transcribed under `tertullian-unity`.

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

The catalog gloss begins “The three are one thing, not one person.”
“Person” supplies a noun for *unus*. It is tempting to carry that
noun back to *tres*. Yet to take the three as three hypostases is
to give them a technical label the excerpt lacks. Even if we take
*non unus* to deny one person, the [count rules](../../casaubon/corpus.py#L94)
leave us without a reason to choose between two and three.

There is firmer ground for saying what the unity concerns. Tertullian
names substance, and the [case mapping](../../sources/02-hypostasis/case.json)
reads *ad substantiae unitatem* as an exact count. Hence the sole
premise granted directly to `Tert25` is `count(essences,one)`. Even
here *non ad numeri singularitatem* gives a cautious reader pause.
Unity might describe what the three share without assigning an exact
number even to substance.

### 362 · Athanasius and the Alexandrian synod

At Alexandria the bishops can ask the speakers themselves what they
count. In the [local account](../../sources/02-hypostasis/README.md)
of the [*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm),
the party questioned in §5 distinguishes three real subsistences while
rejecting three separate gods. When the other party speaks of one
*hypostasis* in §6, it means one essence. Each accepts the other’s
explanation. Neither has to give up its number to do so.

How much of this exchange belongs to the agreement as a whole? Under
“Tomus ad Antiochenos §§5–6, senses agreed” the [three direct grants](../../sources/02-hypostasis/case.json#L7)
for `362` are `count(essences,one)`, `count(hypostases,three)` and
`sameessence(word,father)`. This reading credits the agreement with
both counts without fixing the sense of every occurrence of
*hypostasis*. The warrant for three subsistences lies in the
explanation in §5. It would be lost if we kept only the count of
essences.

For `362` we have a summary and a mapping, with no local Greek
transcription. Neither external edition was consulted. The importance
of the reported explanations becomes clearer in a passage where we
can follow an argument about counting in Greek.

## Does counting things together tell us their nature?

In [Oration 31 §18](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1537)
Gregory of Nazianzus lets his interlocutor put the case for inferring
something about essence from the very way we count. The English
renderings here are tentative local glosses.

> Συναριθμεῖται, φής, τὰ ὁμοούσια·

“Things of the same essence, you say, are counted together.” On the
rule signalled by “you say”, the interlocutor reserves separate
enumeration for things unlike in essence. A listener could then tell
what a speaker believed about essence simply by attending to the
choice between “three” and “one, one, one”. Gregory asks where his
opponent got such a rule. Has he forgotten what number indicates?

> πᾶς ἀριθμὸς τῆς ποσότητος τῶν ὕπο κε ὑποκειμένων μέν ὢν ἐστὶ δηλωτικός, οὐ τῆς φύσεως τῶν πραγμάτων ;

“Every number indicates the quantity of the things in question,
not their nature?” The gloss follows the contrast between quantity
and nature, leaving the awkward sequence *ὕπο κε ὑποκειμένων* as
transmitted in the XML. Gregory’s examples put pressure on the rule
from both sides. He counts a lion, a goat and a cock together as three
despite their differences, and finds two cherubim counted singly
despite their likeness.

There is a trap here for the comparison with Alexandria. In Gregory’s
“one, one, one” each unit is named separately. In §6 the Alexandrian
“one” gives a total. If *hypostasis* always meant essence, §5’s three
would contradict that total. Gregory helps us see why the numeral
alone cannot resolve the difficulty. The speakers’ explanations
tell us what each party counts *as a hypostasis*. The comparison
establishes no dependence between the texts, and Gregory supplies
neither a definition for the parties nor a grant in case 02.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
the key in `python3.12 -B -m casaubon.patristics oration-31 18`.
The XML header dates Arthur James Mason’s printed source to 1899 and
the digital publication to 2014. Neither dates the oration. The two
Greek extracts reproduce the local §18 with whitespace collapsed,
from [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Change the question, then change the evidence

What happens if a speaker who has affirmed one essence tries out the
other party’s sense of *hypostasis*? In the first two rows, one
hypostasis and “three hypostases” are rival counts of essences.
In the remaining rows the word refers to personal subsistences.
Each formula names what is being counted before giving the number.
Reading across keeps the question fixed as we pass from Tertullian
to the synod.

| Question | `Tert25` | `362` |
| --- | --- | --- |
| `count(essences,one)` | SUPPORTED | SUPPORTED |
| `count(essences,three)` | OPPOSED | OPPOSED |
| `count(hypostases,one)` | OPEN | OPPOSED |
| `count(hypostases,two)` | OPEN | OPPOSED |
| `count(hypostases,three)` | OPEN | SUPPORTED |

In `362` the same speaker can affirm one essence and deny that there
is only one personal subsistence. The first two rows cannot explain
that denial, since `Tert25` gives precisely the same answers there.
The reason appears in the last row. From three hypostases the rule
`hypostasesThreeExcludesOne` derives the signed denial
`!count(hypostases,one)`. The same scheme excludes two. Each
exclusion concerns only the kind of thing counted.

That restriction explains the three occurrences of `OPEN` under
`Tert25`. For every personal count from one through three, neither
the claim nor its denial follows from these grants and rules.
Tertullian’s further commitments remain undecided.

The [study of wills](07-wills.md#replay-the-two-readings) tests the same
inference with the numbers reversed. Although `681` and `2014` both
grant two natural wills, `681` alone leaves the question of one
personal will open. Cairo §8 supplies that count directly. Here too
the second count needs evidence of its own. We can see how much the
Latin would have to bear by trying the two steps suggested by the
gloss separately.

## Check the comparison

### Reproduction · one extra premise

The stronger reading assigns *tres* to personal subsistences. In a
fresh `python3.12 -B dialogue.py` session from the repository root,
T begins without documents, commitments or readings and adds one
hypothetical premise after selecting `Tert25`. Explicit formulas keep
the questions fixed. Comments give the expected verdicts.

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

The `+` move reports `OPEN` before recording T’s assumption. Once T
commits to three, the answers on these counts match Alexandria’s
without importing `362`. The evidence for one essence has stayed the
same throughout.

### Reproduction · denying one person

The weaker reading takes *non unus* to deny one person while leaving
*tres* unclassified. A fresh `python3.12 -B dialogue.py` session gives
T the same empty start, free of the earlier assumption of three.

```dialogue
T uses Tert25
T ? count(hypostases,one)   # OPEN
T - count(hypostases,one)
T ? count(hypostases,one)   # OPPOSED
T ? count(hypostases,two)   # OPEN
T ? count(hypostases,three) # OPEN
T ? count(essences,one)     # SUPPORTED
```

Before adding T’s sole hypothetical commitment, the `-` move checks
`!count(hypostases,one)` and reports `OPEN`. The two trials now agree
in ruling out one person while retaining the one essence supplied by
`Tert25`. Only the first picks three.

### Reproduction · can the other two Alexandrian grants recover three?

The converse trial begins with Alexandria and withholds just the count
of persons. In a fresh `python3.12 -B dialogue.py` session A starts
without documents, commitments or readings and takes the other two
grants of `362` as hypothetical commitments. Both additions report
`OPEN` before commitment. A then fixes the personal reading for the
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

Even agreement that the Word and Father are of the same essence
leaves both personal questions open in this fragment. Adding `362`
supplies just one new formula. Three comes directly from the document,
and `hypostasesThreeExcludesOne` supplies the denial of one.

### Reproduction · the two witnesses separately

In another fresh session the hypothetical readers T and A begin with
no grants, commitments or readings. Each selects one document and
tries both senses in turn. The [reading commands](../../casaubon/dialogue.py#L31)
determine what the English phrases count, while the explicit formula
for two bypasses that choice.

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

The last turns test the cautious reading of *unitatem*. Withholding
T’s sole premise with `T uses none` leaves even one essence open.
This captures the loss of an exact count, though the trial cannot
express the positive idea of sharing. Of the [scope commands](../dialogues/README.md#commands),
`push` opens the supposition and `pop` restores T’s source.

Immediately after T’s final question in this same session,
`T&A ? count(hypostases,three)` pools the premises for one turn.
The answer is `SUPPORTED` on the strength of A’s document alone.
The difference between the witnesses reappears as soon as they
answer separately. `T ? three hypostases` still returns `OPEN` and
`A ? three hypostases` returns `SUPPORTED`.

### Reference · common conclusions and the original exchange

To find what each document supports independently,
`python3.12 -B dialogue.py --common Tert25 362` compares their
conclusions. Only one essence and the denials of two and three
essences follow from each.

The [original exchange](../../sources/02-hypostasis/dialogue.txt),
replayed by `python3.12 -B -m casaubon run 02`, gives both invented
speakers the same document, `362`, so that we can hear the difference
their readings make. They take the explanations in reverse order.
Lucian’s first question is `AMBIGUOUS` until he specifies what he is
counting. He commits to one essence and Eusebius to three personal
subsistences. Both claims already have support in their shared source.

Lucian then borrows Eusebius’s sense of the word while keeping his own
number. At line 13 “one hypostasis” is `OPPOSED` because it now counts
the very things Eusebius has counted as three. Restoring Lucian’s
essence reading at line 15 gives `SUPPORTED`. His earlier commitment
to one essence has stood throughout.

The [generated answers](../../agda/Sessions.agda#L195) separate two
parts of the verdict at line 13. While `proof-4` derives the denial,
`absent-1` maps any derivation of the affirmation to the empty type.
Forward closure and backward certificate search share premises and
rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the emitted contexts of the canonical judgments. The additional trials
above run in Python. Neither check settles how far the parties went
in accepting one another’s language.

## Which witnesses survive a change of editor?

Lucian’s change of reading takes us from support to opposition. A
reader of Tertullian can also tell the senses apart, though the move
there is from support to silence. Both differences count in choosing
the [minimum selections](../research/witnesses.md#why-two-become-five)
of documents that distinguish the readings. How much of that work
could the two passages still do if an editor hesitated over **both**
the Alexandrian agreement and the Latin count?

### What did the parties agree to count?

The word *real* in the report of §5 matters. It weighs in favour of
an ontological reading of `362` on which the synod, in accepting the
two explanations, commits itself to both counts. Yet one party might
recognise what the other means by *hypostasis* and allow that usage
without adopting the other’s count as a formula of its own. On this
reading of verbal accommodation we have to distinguish what each
party said from what the two affirmed together.

Three trial mappings make the difference precise. **Agreement** credits
the synod with both registered counts, **E** (`count(essences,one)`)
and **H** (`count(hypostases,three)`). **Essence** accepts the §6
identification and counts one essence while treating the number in
§5 as the speakers’ own formulation. **Accommodation** extends that
caution to both parties. It withholds both numbers from the joint
agreement even though the summary reports them.

All three retain **R** (`sameessence(word,father)`) as a control from
the case file. The summary alone does not independently establish R,
and R by itself entails neither count. The [local XML inventory](../../sources/_texts/first1k/README.md)
includes other works under Athanasius but supplies no *Tomus* text
to settle the scope of assent.

For `Tert25` the question of whose words we are reading arises within
a single sentence. *Ego et pater unum sumus* belongs to the quotation
within the [25.1 excerpt](../../sources/catalog.json#L271-L283).
The [Clementine text of John 10:30](../../sources/_texts/john-clementine.txt#L468)
also has *unum sumus*, while the surrounding contrast *unum … non unus*
belongs to Tertullian’s explanation. The verse supplies no technical
noun for *tres*. This [edition of John](../../sources/_texts/README.md)
serves only for comparison. The catalog wording stands and the
comparison adds no grant.

**Substance** retains the registered E. **Sharing** gives enough weight
to *non ad numeri singularitatem* to withhold E. Its empty list shows
the limits of the available predicates. If we carry the supplied
“person” in the gloss into the technical count of personal subsistences,
we can add **D** (`!count(hypostases,one)`) to either reading. Adding
it to Substance gives **Gloss**, while adding it to Sharing gives
**Denial**. Neither step commits us to a positive personal count.
As a further stress test, **Three** assigns *tres* to H alongside E.
Here D follows by exclusion without a further direct grant.

Each row gives a complete hypothetical replacement for one document’s
grants. The comparison for each number runs **within the same row**,
from essence to person.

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

Agreement and Three give identical answers to all four questions.
Yet what §5 supplies by an explanation, Three supplies by assigning
a technical sense to *tres*. Conversely, Essence and Substance both
leave the personal count open. They still distinguish the two senses
of each phrase because one essence is supported and three essences
are opposed.

Neither local record requires a decision about synodal assent to
go with a particular reading of the Latin. We therefore allow each
of the three choices for `362` to accompany any of the five for
`Tert25`, keeping the choice for each document fixed across both
numbers. The [Agda lemma Independent.combine](../../agda/Observations.agda)
explains the risk. If each document admits a choice that gives the
same verdict to both readings of a fixed phrase, independent choices
let all those ties occur together. The lemma warrants neither the
independence assumption nor the mappings.

In 13 of 15 assignments a single witness in this two-document
collection distinguishes both phrases. In the other two even the
pair fails. Accommodation with Sharing loses both distinctions,
whereas Accommodation with Denial loses only “three hypostases”.
The difference turns on what a denial can do in the absence of
either positive count.

### Which minimum selections still work across all seven phrases?

Only `362` and `Tert25` vary in these trials. The other 20 keys keep
their registered mappings. Under the original readings, four of the
22 documents can each distinguish the senses of both hypostasis
phrases. Of these four, `362`, `Tert25`, `382` and `553`, only the
last two work across all 15 choices.

For the full vocabulary, each of the eleven pairs of readings of the
same phrase must receive different verdicts in at least one selected
document. To survive the loss of any one document, each pair needs
two such witnesses. The [finite check](../../tests/test_foundations_hypostasis.py)
uses [`assess` and `distinctions`](../research/observations.md) with
full verdicts. Under the registered mapping it examines subsets of
the 22 keys from size zero through the first successful sizes, two
and five respectively. Since the trials can only remove distinctions
relative to that baseline, a selection that failed there cannot
succeed in a trial. Only the original winners need retesting.

**Both minimum pairs survive every choice.** Each combines `553` with
`681` or `2014`, so neither needs the disputed passages. The cost of
uncertainty appears when we ask for a second witness. Each entry
below counts how many of the 18 minimum five-document selections
still work after every possible single deletion.

| 362 / Tert25 | Substance | Gloss | Three | Sharing | Denial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agreement | 18 | 18 | 18 | 12 | 12 |
| Essence | 18 | 18 | 18 | 12 | 12 |
| Accommodation | 12 | 12 | 12 | 6 | 6 |

The identical rows for Agreement and Essence show why withdrawing
the personal count alone costs no selections. As long as `362` keeps
one essence, it can still distinguish both phrases if `553` disappears.
The same work falls to `Tert25` or `382` in the other selections.
These three alternatives for a single place account for the steps
from 18 to 12 to 6.

**Six work without knowing either editor’s choice.** Each contains
`553`, `681`, `2014` and `382`, plus one witness to suffering from
`431`, `Nestorius`, `Cyril12`, `Leo28`, `451` or `Gregory101`.

The choice of `382` matters even when a verdict appears unchanged.
Suppose `Tert25` takes its place and `451` is the fifth member.
Changing Gloss to Denial leaves the claim of one person OPPOSED.
But once `553` is lost, all four remaining documents tie
the readings of “three hypostases”. What we lost in dropping the
count of substance was the reason to exclude three essences.

### Can one comparison survive alone?

What remains of the distinction once we have given up the count of
substance? In a fresh `python3.12 -B dialogue.py` session B begins
with no books, commitments or readings. Explicit formulas take B
from Sharing to Denial. All four initial questions return OPEN, as
does the denial itself before commitment. Afterwards only the claim
that there is one person is OPPOSED.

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

Removing the four questions about three leaves the smallest exchange
that shows both readings of “one” before and after the change from
the same empty start. The answers move from OPEN / OPEN to OPEN / OPPOSED.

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

B can now distinguish the senses of one hypostasis without being
able to say how many personal subsistences there are. Even an
explicit denial of one person leaves that question unanswered.
At Alexandria the party in §5 supplies what the denial lacks by
counting three real subsistences. Unity of substance leaves room
for that answer. Whether both parties made it their own is just
what the local summary leaves us to judge.
