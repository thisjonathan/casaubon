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

### Reference · common conclusions and the original exchange

`python3.12 -B dialogue.py --common Tert25 362` returns one essence and
the denials of two and three essences. After the preceding dialogue,
`T&A ? count(hypostases,three)` pools the premises for one turn.
Its `SUPPORTED` comes from A’s document alone and hides the difference.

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
