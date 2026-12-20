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
