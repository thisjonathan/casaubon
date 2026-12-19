# Constantinople II · What does “one” rule out?

How can a denial of fusion help establish “one incarnate nature”?
In [two successive exchanges](../../sources/06-one-nature/dialogue.txt#L4-L7)
A takes the phrase to mean union without fusion or division. B takes it
to mean fusion itself. The same denial in `553` supplies one of A’s
premises and directly opposes B’s claim.

<a id="start-with-the-evidence"></a>

## What the anathemas distinguish

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
summarizes [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
In **7** a speaker passes from distinguishing natures to dividing Christ
into separate subsistences. In **8** a speaker uses “one incarnate nature”
to introduce a substance compounded from divinity and humanity. In each
case the dispute turns on what the speaker infers from the phrase.

The [catalog](../../sources/catalog.json) has no transcription or gloss
for `553`. The English questions belong to the dialogue language. Only
local records were consulted. External links identify the recorded sources.

For a Greek comparison, [chalcedon-natures](../../sources/catalog.json#L156-L174)
records **451**, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

The [Chalcedon reading](05-chalcedon.md) assigns *ἐν δύο φύσεσιν* to
`count(natures,two)`, *ἀσυγχύτως* to `!fusion` and *ἀδιαιρέτως* to
`!divided`. Can the count stand alongside both exclusions in `553` too?
The comparison leaves `451` outside the dialogue.

<a id="locate-the-disputed-step"></a>

## Three readings of one phrase

The [editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
groups the grants by passage.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

The denial of division relevant to 7 comes from 4–5. Although
[case 11](../../sources/11-counterpositions/README.md#L13-L14) associates
fusion with 8, the mapping gives no separate lists for 7 and 8.
Their joint entry supplies both the count and the denial of fusion.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

B and C reach the same verdict on different grounds. Even a reader
who agrees with A that union excludes fusion could insist that “one”
counts distinguishable natures. That reading still conflicts with two.
A alone can affirm both “one nature” and “two natures” here because
the weak union rule leaves the number unspecified.

The distinction also matters for anathema 7. Two natures are supported,
but two subjects are opposed. The count rule excludes two subjects
on the strength of `count(subjects,one)`. No rule carries the count of
natures over to subjects. The direct denial `!divided` stands separately.

The weak reading leaves much of miaphysite Christology unspecified.
The checker cannot decide which sense a historical speaker intended
or pronounce an anathema on the speaker.

<a id="replay-the-change-of-sense"></a>

## Reproduction

These commands run offline from the repository root.

```sh
python3.12 -B -m casaubon catalog --case 06
python3.12 -B -m casaubon source 553
python3.12 -B -m casaubon run 06
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py
```

The first two show the empty catalog result and the grants and
consequences of `553`. The next two replay the original exchanges in
[case 06](../../sources/06-one-nature/dialogue.txt) and
[case 11](../../sources/11-counterpositions/dialogue.txt).
The last command starts a [dialogue](../dialogues/README.md).
Each block begins in a fresh session with no documents, commitments
or readings. Comments give the expected results.

The first ten moves retain lines 2–11 of case 06. The last four are
hypothetical checks. A, B and C are trial readers. They share all of
`553` and choose senses privately.

```text
use 553
A ? one nature              # AMBIGUOUS
A read nature union
A ? one incarnate nature    # SUPPORTED
B read nature fusion
B ? one incarnate nature    # OPPOSED
C read nature number
C ? one nature              # OPPOSED
A ? count(natures,two)      # SUPPORTED
A ? count(subjects,two)     # OPPOSED

A ? one nature              # SUPPORTED
B ? one nature              # OPPOSED
C ? one incarnate nature    # OPPOSED
A ? divided                 # OPPOSED
```

The first question produces a diagnostic before any typed judgment.
Both [English forms](../../casaubon/dialogue.py#L43-L59) use the same
`nature` setting. Switching the wording alone leaves each answer intact.

### What changes if B’s question becomes a commitment?

The [counterpositions study](11-counterpositions.md#index-by-signed-objection)
offers a test. B merely asks about fusion. In this hypothetical exchange
Mixture asserts it. Does the added premise undo A’s proof? The first
three moves retain [line 8](../../sources/11-counterpositions/dialogue.txt#L8)
and [lines 33 and 35](../../sources/11-counterpositions/dialogue.txt#L33-L35)
of case 11. The last question is an additional control.

```dialogue
Second uses 553
Mixture + fusion             # OPEN before commitment
Second&Mixture ? fusion      # BOTH
Second&Mixture ? united      # SUPPORTED
```

Before commitment neither sign follows for Mixture alone. Pooling
Mixture’s `fusion` with Second’s `!fusion` changes the verdict on fusion
from `OPPOSED` under `553` alone to `BOTH`. The denial remains available
to prove `united`. The pooled result gives no evidence that the speakers
independently agree.

### What changes when T denies fusion?

In a fresh session, T makes three hypothetical local commitments.
Using `553` would supply `!fusion` from the outset. Here T adds it only
after asking all three questions once.

```dialogue
T + union
T - divided
T + count(natures,two)
T ? united                  # OPEN
T ? fusion                  # OPEN
T ? count(natures,one)      # OPPOSED

T - fusion
T ? united                  # SUPPORTED
T ? fusion                  # OPPOSED
T ? count(natures,one)      # OPPOSED
```

At first neither sign of `united` or `fusion` follows from these grants
and rules. The denial supplies the missing premise for `united` and
directly opposes `fusion`. The count of two rules out one throughout.

<a id="check-the-proof-boundary"></a>

## What the certificates establish

[Answers 52–54](../../agda/Sessions.agda#L691-L732) share one emitted
context because all three readers rely on `553` alone. Answer 52 uses
`proof-2` to derive `united`. Answer 53 pairs that same proof of the
signed denial of fusion with `absent-6`, which maps any derivation of
fusion to the empty type. Only the latter is constructive negation of
derivability. Answer 54 derives its denial by excluding a rival count.

[Forward closure and backward certificate search](../../agda/README.md#what-the-check-establishes)
share grants and rules. Agda checks the emitted contexts. The extra
questions above run in Python. In the full exchange
[answer 59](../../agda/Sessions.agda#L792-L794) is `OPEN` for
`suffered(father,human)`. Neither sign follows in this fragment under
these rules.
