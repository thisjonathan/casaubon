# How much must each speaker report for the pooled Marian title?

Two speakers each leave *Theotokos* open. One has a single premise,
the other has two. Does that tell us whether their premises together
prove the title? In [case 10](../studies/10-premises.md) the answer
depends on **which** premise the first speaker supplies. Even a reader
interested only in the final verdict needs eight possible messages from
each speaker for the three positive premises.

## Whom did Mary bear?

In the closing explanation of *Theotokos* in Cyril’s Second letter to
Nestorius, the [indexed Greek excerpt](../../sources/catalog.json#L95-L109)
(`431`, `cyril-birth`) places τὴν ἀρχὴν τοῦ εἶναι under a denial.
The catalog gloss takes the Word’s divinity to be what did not take
its beginning from Mary. If the title asserted such an origin, the
clause would count against it. The editor records only
`!originates(mary,divine)` for this excerpt and reads the title as
identifying the person born. The [indexed source](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and [collection](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted externally.

The three affirmations come from the wider mapping for
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15). C is
`born(child,mary,human)`, I is `sameperson(child,word)` and D is
`god(word)`. The [rules](../../casaubon/corpus.py#L68-L77) combine C
and I to infer W, `born(word,mary,human)`, preserving the human respect.
W and D yield `theotokos(mary)`. The mapping withholds the title as
a grant. Giving it directly would let even a speaker without C, I or D
settle the positive question.

## What could a shorter report hide?

The [original dialogue](../../sources/10-premises/dialogue.txt) starts
without documents, grants or readings. A gives C and B gives D. B and
the pool answer OPEN. Inside `push`, B adds I. The following deletion
of surrounding moves retains the three questions at that point.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
```

The replay gives OPEN, OPEN, SUPPORTED as predicted. Replacing A’s C
with I preserves both grant counts and both private verdicts but gives
OPEN in the pool. Repeating B’s identity grant cannot supply a birth.
Comparison of separate conclusions misses the original proof because
pooling joins grants before inference.

In the original, A next supplies N, the signed denial
`!theotokos(mary)`. The title becomes BOTH and origin remains OPEN.
The exercise imports no document, including Cyril’s denial about origin.
After `pop` the pool again gives OPEN for the title. OPEN means neither
sign follows in this fragment. N differs from the constructive proof
in [Conversation.neither](../../agda/Conversation.agda) that a solo
derivation of the title at the earlier stage is impossible.

## Which private states can share a message?

Each speaker independently takes any subset of the indicated grants,
including none. A grant may occur at both voices. Each sends one
deterministic message based only on that subset. A reader must recover
the exact pooled verdict from the two messages for every ordered pair.
The speakers may use different codes. There is no interaction or
additional report of personal verdicts.

For CID the messages are ∅, C, I, D, CI, CD, ID and CID. A reader
takes their union and tests for all three letters. To see why even
seven messages fail, consider any two different subsets at A. B can
supply exactly the other two premises besides a letter on which they
differ. For instance ID tests C, CD tests I and CI tests D. Only the
subset containing the chosen letter now gives support. If A sent the
same message in both cases the reader would see identical inputs.
Exchanging A and B gives the other lower bound.

What if W itself can be granted? The Catholic–Assyrian declaration
(`1994`) has both W and the title in the local mapping for
[Union and Marian titles](../../sources/04-ephesus/case.json#L37-L48).
This hypothetical variation admits W alone as an extra input.
It might seem to require a fourth bit. Yet for this one question each
speaker can replace W by CI in the message and remove duplicates.
Either contribution completes the birth step with every partner.
For each choice of D present or absent, the four birth reports are

| Report | Private grants among C, I and W |
| --- | --- |
| ∅ | ∅ |
| C | C |
| I | I |
| CI | CI, W, CW, IW, CIW |

This substitution does not infer C or I from W. It discards the
difference between a granted and a derived birth. Ignoring W altogether
fails with D opposite W versus D opposite ∅. The original three tests
still separate all eight reports since the partner can withhold W.

Allowing N independently at either voice doubles each alphabet. The
reader also needs to know whether either message carries N. A partner
with CID and no denial distinguishes its absence from its presence by
SUPPORTED versus BOTH. Differences in positive support remain visible
even with a denial. Thus three fixed bits per speaker suffice and are
necessary without N, four with N.

## Exhaustive check

| Inputs | States each | Pairs | Messages each | OPEN | SUPPORTED | OPPOSED | BOTH |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CID | 8 | 64 | 8 | 37 | 27 | 0 | 0 |
| CIDN | 16 | 256 | 16 | 37 | 27 | 111 | 81 |
| CIDW | 16 | 256 | 8 | 85 | 171 | 0 | 0 |
| CIDWN | 32 | 1024 | 16 | 85 | 171 | 255 | 513 |

The [test](../../tests/test_inquiry_minimal_pool.py) declares both
speakers even for empty subsets. It runs a fresh dialogue per cell,
counts distinct full rows and columns separately, and compares every
answer with the private code above. It checks the distinguishing
partners for every pair of states at each voice, stopping after the
four complete tables. From the repository root the offline command is

```sh
python3.12 -B -m unittest tests.test_inquiry_minimal_pool
```

[Pooling.agda](../../agda/Pooling.agda) rules out combining personal
title verdicts alone. `TitleObservations.reconstruct` characterizes
CID, and its omission trials show why each named question matters.
`WordBirthObservations.noOriginalPredictor` shows why the old questions
even with personal titles miss W. The [proof guide](../laws/Conversation.md#which-questions-recover-the-pooled-proof)
leaves arbitrary encodings open. The distinguishing partners answer
that question and explain how an indispensable new observation can
leave the minimum alphabet unchanged.

The alphabet bounds and trials with N are outside those Agda results.
Forward closure and backward certificates share inputs. Agda checks
the emitted contexts. These hypothetical distributions establish
neither historical attribution nor a minimum for interactive questioning,
other grants or recovery of the proof itself.
