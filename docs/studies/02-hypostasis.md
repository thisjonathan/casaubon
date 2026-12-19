# Does unity of substance settle the number of hypostases?

Ask “three hypostases” twice. If you mean three essences, both case 02
fragments oppose the claim. If you mean three personal subsistences,
only the Alexandrian fragment supplies the count. **One essence alone
leaves every available personal count open.**

## Read the two witnesses

### Tert25 · Tertullian, *Adversus Praxean* 25.1, gloss on John 10:30

The [local catalog](../../sources/catalog.json#L271) entry
`tertullian-unity` credits [The Latin Library](https://www.thelatinlibrary.com/tertullian/tertullian.praxean.shtml).
Here is the supplied transcription.

> qui tres unum sunt, non unus, quomodo dictum est, Ego et pater unum sumus, ad substantiae unitatem non ad numeri singularitatem

The catalog gloss begins “The three are one thing, not one person.”
The gloss supplies “person” for *unus*. Does *tres* therefore count
exactly three hypostases? That would require identifying the three
with the technical category in our question. The excerpt gives no
such label. Even a denial of one person would leave two and three
undecided under the [count rules](../../casaubon/corpus.py#L94).

The [case mapping](../../sources/02-hypostasis/case.json) takes
*ad substantiae unitatem* as an exact count. Its only direct grant for
`Tert25` is `count(essences,one)`. A cautious reader might stress
*non ad numeri singularitatem* and describe what the three share
without assigning any exact number to substance. The last trial below
tests the effect of withholding that grant.

### 362 · Athanasius and the Alexandrian synod

The [local account](../../sources/02-hypostasis/README.md) summarizes
the [*Tomus ad Antiochenos* §§5–6](https://www.newadvent.org/fathers/2818.htm).
In §5 the speakers distinguish three real subsistences while rejecting
three separate gods. In §6 the other party uses *hypostasis* for essence.
The parties accept each other’s explanations. The local evidence here
is a summary and mapping, with no Greek transcription for this key.
Neither external edition link was consulted.

Under “Tomus ad Antiochenos §§5–6, senses agreed” the
[three direct grants](../../sources/02-hypostasis/case.json#L7) are
`count(essences,one)`, `count(hypostases,three)` and
`sameessence(word,father)`. The mapping records the agreement together.
It does not derive the second count from the first or assign a fixed
meaning to every occurrence of *hypostasis*.

## Change the question, then change the evidence

From the repository root run `python3.12 -B dialogue.py` and paste this
block into a fresh session. The comments give the expected verdict and
typed question. T and A are hypothetical readers with no initial grants,
commitments or readings. Each selects just one document. The
[reading commands](../../casaubon/dialogue.py#L31) choose what the
English phrases count. The explicit formula for two bypasses that choice.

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

Follow the proof printed for A’s “one hypostasis” on the person reading.
`hypostasesThreeExcludesOne` takes the direct three as its premise and
derives the signed denial `!count(hypostases,one)`. The same rule scheme
excludes two. It operates only within an axis. T’s one essence excludes
two and three essences but supplies neither sign for any personal count
from one through three. `OPEN` concerns these grants and rules alone.
It tells us nothing further about Tertullian’s commitments.

The hypothetical `T uses none` removes exactly one premise because T
has no other evidence. This models only the loss of the exact count.
It leaves the positive idea of sharing unencoded. The [scope commands](../dialogues/README.md#commands)
restore T’s source on `pop`.

## Check the comparison

Run `python3.12 -B dialogue.py --common Tert25 362`. The separate closures
share one essence and the denials of two and three essences. Pooling with
`T&A ? count(hypostases,three)` would give `SUPPORTED` from A’s document
alone, hiding the difference.

For the [original exchange](../../sources/02-hypostasis/dialogue.txt),
run `python3.12 -B -m casaubon run 02`. Both invented speakers share
`362`. Lucian starts with an ambiguous question, commits on the essence
reading, then temporarily switches to person. Lines 13 and 15 give
`OPPOSED` and `SUPPORTED` across the restoration. In the
[generated answers](../../agda/Sessions.agda#L195), `proof-4` derives
the denial while `absent-1` constructively rules out a derivation of
the affirmation. Those are separate obligations. [Agda checks](../../agda/README.md#what-the-check-establishes)
the emitted contexts of the canonical judgments. The exercise above
is a separate Python replay. Neither check settles the historical reading.
