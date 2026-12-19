# Constantinople II · What does “one” rule out?

Two readers ask “one incarnate nature” in consecutive exchanges.
[A gets support and B meets opposition](../../sources/06-one-nature/dialogue.txt#L4-L7).
Both accept the same document, `553`. Read the two anathemas together
to see what each reader has made the words imply.

## Start with the evidence

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
summarizes [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
The [catalog](../../sources/catalog.json) has no transcription or gloss
for `553`. Check with `python3.12 -B -m casaubon catalog --case 06`.
The English questions below belong to the dialogue language. Only local
records were consulted. The external links identify sources for further study.

For a Greek comparison, [chalcedon-natures](../../sources/catalog.json#L156-L174)
records **451**, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

Try following just *ἐν δύο φύσεσιν* to `count(natures,two)` and
*ἀδιαιρέτως* to `!divided` in the [Chalcedon reading](05-chalcedon.md).
Can the count stand alongside the denial of division in `553` too?
Leave `451` out of the session so that it supplies no premises.

## Locate the disputed step

**Anathema 7.** In the local summary the speaker moves from a distinction
of natures to separate subsistences. Test the move by asking first for
two natures, then for two subjects. The first is supported. The second
is opposed because the fragment counts one subject. The direct denial
of division gives a further check. These are separate questions. No rule
turns a count of two natures into a count of two subjects.

**Anathema 8.** Here the speaker takes “one incarnate nature” to introduce
a substance compounded from divinity and humanity. [Case 11](../../sources/11-counterpositions/README.md#L13-L14)
tests this as `fusion`. Another reader could use the same phrase to
affirm union while excluding fusion and division. A third could be
counting distinguishable natures. The phrase alone leaves the choice open.

Inspect the direct signed grants with `python3.12 -B -m casaubon source 553`.
The [editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
groups passages. Its locators limit how precisely we can attribute a premise.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

Thus the discussion of division in 7 draws on a denial filed under 4–5.
The mapping gives no separate grant lists for 7 and 8. In particular,
the numerical objection below is an inference from their joint entry.

## Replay the change of sense

From the repository root run `python3.12 -B -m casaubon run 06` for the
[original exchange](../../sources/06-one-nature/dialogue.txt). For the
short version, start `python3.12 -B dialogue.py` with no documents,
commitments or readings and paste the following [dialogue](../dialogues/README.md).
The first ten moves retain lines 2–11. The last four are hypothetical
checks. A, B and C are trial readers. They share all of `553` and choose
senses privately. Comments give the expected answers.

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
Both [English forms](../../casaubon/dialogue.py#L40-L56) use the same
`nature` setting. Switching the wording alone leaves each answer intact.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

Moving from B to C changes the grounds while preserving the verdict.
Only A’s weak reading lets “one nature” and “two natures” both receive
support here. It leaves the fuller meaning of the union undecided.
The checker judges the typed propositions. It cannot decide which sense
a historical speaker intended or pronounce an anathema on a speaker.

## Check the proof boundary

[Answers 52–54](../../agda/Sessions.agda#L691-L732) share one emitted
context. In answer 53, `proof-2` derives the signed denial of fusion.
Separately, `absent-6` maps any derivation of fusion to the empty type.
That is constructive negation of derivability. The [Agda check](../../agda/README.md#what-the-check-establishes)
covers the emitted judgments. The extra questions above run in Python.
For comparison, [answer 59](../../agda/Sessions.agda#L792-L794) in the
full exchange is `OPEN` for `suffered(father,human)`. Neither sign follows
in this fragment under these rules.
