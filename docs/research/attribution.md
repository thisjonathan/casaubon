# Who endorses prior absence?

[Investigations](README.md) · [Case 01](../studies/01-nicaea.md) · [Executable check](../../tests/test_research_attribution.py)

Suppose we know that Arius and Nicaea share no verdict in favour of
either sign of prior absence, and that together they supply both.
Can we recover which witness affirms it? **Reversing both attributions
preserves those observations.** Even with the rest of each document
intact, we need evidence tied to a name.

## What the words supply

The Greek and the editorial glosses below come from the
[local catalog](../../sources/catalog.json). Edition links identify
provenance. I consulted neither external editions nor the variant
Greek column mentioned in the catalog.

**`Arius` · §4, opening clause** · [arius-before](https://www.fourthcentury.com/urkunde-1/)

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

The [case notes](../../sources/01-nicaea/README.md) distinguish the
close of the letter (*Church History* I.4) from an earlier report of
an opponent. Isolate the first alternative, begetting. The absence
expressed by οὐκ ἦν is already inside the predicate. On the reading
that Arius speaks for himself, he grants `priorabsence(word)` directly.
Taking this too as mere report would remove that grant.

**`325` · Closing anathemas, second reported proposition** · [nicaea-before](https://www.fourthcentury.com/urkunde-24/)

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

The ending matches, but the infinitive differs from γεννηθῇ and the
alternatives are missing. This comparison cannot establish verbatim
borrowing. The catalog supplies the frame omitted here. The council
condemns the quoted view, hence the direct `!priorabsence(word)` in
Closing anathemas §2. Reading the excerpt alone as assent would give
agreement with Arius. A bare report would leave only Arius committed.

## Can the conflict be assigned from the verdicts?

The [comparison guide](../compare/README.md) varies the council's
reading and [Hidden bridges](hidden-bridges.md) locates the original
clash. [Witnesses](witnesses.md) minimizes documents for fixed readings.
Here both attributions can vary. Which verdicts suffice to reconstruct
the ordered pair if the proof labels are hidden?

Ask only `priorabsence(word)`, with no phrase readings. Each observation
costs one verdict. A and C use the letter and council separately.
Shared intersects their signed closures. Pool closes the combined
premises. Keep the [other grants](../../sources/01-nicaea/case.json)
fixed. Both grant `begotten(word,father)`, A also grants `beforeages(word)`,
and C also grants `!created(word)`, `sameessence(word,father)` and `god(word)`.

Each position (A first) grants the proposition (+), denies it (-) or
omits it (0). Only `+-` is the documented mapping. All eight other
rows are counterfactual replacements or suppressions in private copies.
No [rule](../../casaubon/corpus.py) uses or concludes either sign.
Thus direct sign intersection and union predict the following results,
checked against separate and pooled forward closure.

| Assignment | A | C | Shared | Pool |
| --- | --- | --- | --- | --- |
| `++` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `+-` | SUPPORTED | OPPOSED | OPEN | BOTH |
| `+0` | SUPPORTED | OPEN | OPEN | SUPPORTED |
| `-+` | OPPOSED | SUPPORTED | OPEN | BOTH |
| `--` | OPPOSED | OPPOSED | OPPOSED | OPPOSED |
| `-0` | OPPOSED | OPEN | OPEN | OPPOSED |
| `0+` | OPEN | SUPPORTED | OPEN | SUPPORTED |
| `0-` | OPEN | OPPOSED | OPEN | OPPOSED |
| `00` | OPEN | OPEN | OPEN | OPEN |

Shared and Pool together distinguish exactly the six unordered pairs.
Pool gives the signs present and Shared detects repetition. With both
signs present they must be split, since each side has at most one.
Swapping sides preserves both operations. Thus for the observed clash
one additional named verdict suffices and zero cannot suffice.

For all nine ordered assignments the **unique smallest set is A and C**.
Each alone has three values and no single column has more than four.
The two named verdicts read off both signs or omissions. In column order
the six pairs AC, A–Shared, A–Pool, C–Shared, C–Pool and Shared–Pool
distinguish 9, 5, 7, 5, 7 and 6 classes respectively. For example,
A and Pool cannot separate `++` from `+0`. Allowing both signs on one
side would break even unordered recovery. A clash confined to A with C
silent would also give OPEN and BOTH.

## What the reader can recover

The [original dialogue](../../sources/01-nicaea/dialogue.txt) starts
empty. Retain only the document choices and the two distinguishing
questions to get this legal reduction.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
```

Expect SUPPORTED then OPPOSED. The original pooled proof also names
both sources. Those labels provide information beyond the verdict.
Even the full four columns cannot identify the act of quoting.
Try this hypothetical control in a fresh empty session.

```text
Voice ~ priorabsence(word)
Voice ? priorabsence(word)
```

Delete the first move and repeat. REPORTED disappears, but the question
still returns OPEN. The report adds no grant, so every context built
from the same commitments has the same consequences. OPEN records a
gap in this fragment. A signed denial differs from a constructive
proof that affirmation is impossible.

## Offline reproduction

From the root, the test exhausts all nine assignments and all 16 subsets
of the four columns, including the empty set. Outside this grid it checks
only the single inconsistent letter example and the report deletion.

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_research_attribution
```

[Agda](../../agda/README.md) checks the [emitted contexts](../../agda/Sessions.agda)
for the original judgments. Forward closure and backward certificates
share inputs. The counterfactuals are Python checks only. The historical
choice of speaker still depends on the framing of each passage.
