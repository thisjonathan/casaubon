# Constantinople III and Cairo · Whose “one will”?

A and B both accept the council extract. A asks how many natural
faculties of willing Christ has. B asks about the will of the single
acting subject. Which question does the council extract settle?
Keep B’s question fixed while changing just the documents B accepts.

## From a phrase to a count

Start one step earlier with [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
The catalog transcribes

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

Follow *ἐν δύο φύσεσιν* to the editorial grant `count(natures,two)`.
Does each nature have its own will? Try
`python3.12 -B -m casaubon source 451 'count(naturalwills,two)'`.
The answer is **OPEN**. Passing from natures to natural wills would
require a further premise or rule. Keep this comparison outside the dialogue.

For case 07, `python3.12 -B -m casaubon catalog --case 07` finds no
transcription or gloss for either document. The readings below use the
[local summaries](../../sources/07-wills/README.md#L5-L14) and
[editorial mapping](../../sources/07-wills/case.json). The external editions
linked here were not consulted. “One will” and “two wills” are English
[dialogue phrases](../../casaubon/dialogue.py#L36-L54).

## What each document contributes

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
Read the *Exposition of faith* just after the summary of the five synods.
The local account describes the human will following the divine.
Agreement between the wills can coexist with their distinction.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local account assigns will and energy to each nature and one personal
will to the acting subject. Look for the two counts in the same entry.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

A reader might infer one personal will from one subject, or take agreement
to mean a single natural will. The first move would give B an answer
already in `681`. No such rule connects those counts. The second runs
directly into the council’s two natural wills. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes other numbers only for the same thing counted.

## Replay the two readings

From the repository root run `python3.12 -B -m casaubon run 07` for the
[original dialogue](../../sources/07-wills/dialogue.txt#L2-L17).
For a shorter route to the disputed questions start
`python3.12 -B dialogue.py` with no documents, commitments or readings.
Paste all three groups together. The first group keeps original lines
2–5, 10–11 and 13–17. The last two groups are hypothetical tests.
A and B are trial readers. Comments give expected replies.

```text
use 681
A ? one will                     # AMBIGUOUS
A read will natural
A ? one will                     # OPPOSED
B read will personal
B ? one will                     # OPEN
B uses 2014
B ? one will                     # SUPPORTED
B ? count(naturalwills,two)      # SUPPORTED
A&B ? count(personalwills,one)   # SUPPORTED
A&B ? count(naturalwills,two)    # SUPPORTED

A ? count(personalwills,one)     # OPEN
B ? two wills                    # OPPOSED

use none
B ? one will                     # SUPPORTED
B ? two wills                    # OPPOSED
B ? count(naturalwills,two)      # SUPPORTED
B ? count(naturalwills,one)      # OPPOSED
```

**Read the first four replies to “one will” in order.** `use 681` deliberately
shares all the council grants. Each reader chooses a sense privately.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

In [lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9) A’s “two wills”
means `count(naturalwills,two)` and gets support. One operation faces a
separate count of two. The question `opposition` concerns conflict between
wills. Its **OPPOSED** verdict comes from the direct denial `!opposition`,
while `concord` has its own positive grant.

**Check who can use Cairo.** The two `A&B` questions pool premises for one
turn each. A alone still gets **OPEN** on the explicit personal question.
For comparison run `python3.12 -B dialogue.py --common 681 2014`.
The [intersection of separate closures](../dialogues/README.md#choosing-the-documents)
includes two natural wills and omits one personal will. A pooled proof can
use B’s §8 even where the documents have no common answer.

**Isolate Cairo.** `use none` clears shared documents. B retains `2014`
and the personal reading. B’s “two wills” asks `count(personalwills,two)`.
Now one personal will supplies a reason to deny two on that axis. Asking
explicitly about natural wills reverses the numbers. Cairo alone supplies
both positive counts, even though the combined replay displays `681` for
two natural wills. The [interpreter](../../casaubon/dialogue.py#L110-L131)
keeps one proof per sign.

## What the certificates cover

In [answer 61](../../agda/Sessions.agda#L806-L821), `proof-3` derives
a signed denial. Separately, `absent-1` maps any derivation of the
affirmation to the empty type. This is constructive negation of derivability.
[Answer 66](../../agda/Sessions.agda#L868-L885) requires two such absence
proofs for B’s **OPEN**. [Answer 67](../../agda/Sessions.agda#L887-L907)
uses the added grant. The separate [cairo proof](../../agda/Conversation.agda#L70-L79)
pairs both positive counts from `2014` alone.

The [Agda checks](../../agda/README.md#what-the-check-establishes) concern
emitted contexts. The additional dialogue trials run in Python. Neither
the checks nor the silence of the selected council clauses settles how
the council would have answered a question in Cairo’s personal register.
