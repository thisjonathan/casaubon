# Constantinople III and Cairo · Whose “one will”?

What changes when “one will” names the will of the acting subject
instead of a natural faculty? The two natural wills in the selected
clauses of Constantinople III rule out a single natural will. They
leave the personal question open. Cairo retains both natural wills
and attributes one personal will to the acting subject.

## From a phrase to a count

The catalog entry [chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, transcribes Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The editor maps it
to `count(natures,two)` and reads the four adverbs as constraints on
the union. The quotation neither counts wills nor distinguishes the
later senses of “will” at issue here.

The [Chalcedon study](05-chalcedon.md) lets us test whether a wider
reading of the Definition closes that gap. The fragment `451` adds,
among other grants, one subject and union to the five grants of the
excerpt. Even then, both `count(naturalwills,two)` and
`count(personalwills,one)` remain **OPEN**. The [proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
illustrates a possible extra premise. If each nature has a will and
the will identifies its nature of origin, the two natures must have
distinct wills. That hypothetical argument concerns natural faculties alone.

## Whose will at Nicomedia?

What if “will” names the Son himself? In chapter 1, section 1 of the
[Greek edition](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml)
(`decrees-grc` 1.1), Constantine writes to the church at Nicomedia.
After speaking of the Father he turns to the Son, “υἱὸν δέ, τοῦτ᾿”,
then “τὴν τοῦ πατρὸς βούλησιν”. The
[Latin translation](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml)
(`decrees-lat` 1.1) makes the connection explicit with *hoc est* in
“filium autem, hoc est voluntatem patris”. My tentative local gloss
of the Latin is “the Son, that is, the Father’s will”. The Greek
genitive *τοῦ πατρὸς* likewise answers “whose?”

Both XML headers list Athanasius of Alexandria under
*De decretis Nicaenae synodi (Chapters 41 and 42)*. The salutations
identify Constantine as the speaker. Transmission of his words gives
us no separate endorsement by Athanasius. The translation helps us
read the Greek but adds no independent vote for a count.

One might hear a personal count here because the singular “will”
designates one person. But “the Son is called the Father’s will”
and “the Son has one will” reverse the Son’s role in the sentence.
The latter makes him the bearer of what we count. Neither version
enumerates the wills of the acting Christ or distributes faculties
between his natures. Neither reader key supplies a case grant.

In this hypothetical trial B first reports that proposed personal
count (`~`), then accepts it (`+`). With only `681` shared, the report
leaves the personal question **OPEN**. B’s commitment alone makes it
**SUPPORTED**. One natural will remains **OPPOSED** throughout.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B dialogue.py <<'END'
use 681
B ~ count(personalwills,one)
B ? count(personalwills,one)
B + count(personalwills,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
END
```

The [reader guide](../../sources/_texts/first1k/README.md) identifies
Loeschke and Heinemann’s *Gelasius Kirchengeschichte* (1918). The XML
publication statements date to 2016. Neither date belongs to the address.
The [manifest](../../sources/_texts/first1k/editions.json) supplies the revision
for these short excerpts from Open Greek and Latin’s First1KGreek
[Greek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml)
texts, 1.1, p. 193, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The two Greek snippets omit the intervening line break and `>` marker.
Spelling is unchanged.

## What each document contributes

The catalog has no transcription or gloss for either case 07 document.
The evidence here consists of the [local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English [dialogue phrases](../../casaubon/dialogue.py#L39-L57).
The external links identify editions that were not consulted.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods, the human will follows the divine. That description
distinguishes the will that follows from the one it follows. To equate
their agreement with a single natural will would contradict the explicit
count of two.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local account assigns will and energy to each nature and one personal
will to the acting subject. Both counts occur together in §8.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

Both mappings grant one subject, two natural wills and two operations.
Why not infer one personal will from the unity of the subject? On that
reading, the first passage of `681` would already settle the question,
and Cairo would merely repeat the result. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes other numbers only for the same thing counted. No rule carries
a count from subjects to wills. The distinctive evidence in §8 is the
direct attribution of one personal will.

## Replay the two readings

A and B are trial readers. They deliberately share all the grants of
`681` so that the evidence stays fixed while each chooses a sense
privately. B then adds `2014` without changing the question.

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

### Reproduction

From the repository root, the first two queries check the wider
Chalcedon reading outside the dialogue. The catalog search returns no
excerpts. The final commands replay the [original dialogue](../../sources/07-wills/dialogue.txt#L2-L17)
and compare the documents independently.

```sh
python3.12 -B -m casaubon source 451 'count(naturalwills,two)'
python3.12 -B -m casaubon source 451 'count(personalwills,one)'
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
python3.12 -B dialogue.py --common 681 2014
```

For the shorter replay, start `python3.12 -B dialogue.py` with no
documents, commitments or readings. Paste all three groups together.
The first retains original lines 2–5, 10–11 and 13–17. The last two
are hypothetical tests. Comments give expected replies.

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

**Who can use Cairo?** The two `A&B` questions pool premises for one
turn each. A alone still gets **OPEN** on the explicit personal question.
The [intersection of separate closures](../dialogues/README.md#choosing-the-documents)
includes two natural wills and omits one personal will. A pooled proof can
use B’s §8 even where the documents have no common answer.

**Cairo alone.** `use none` clears shared documents. B retains `2014`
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

Forward closure and backward certificate search use the same grants
and rules. The [Agda checks](../../agda/README.md#what-the-check-establishes) concern
emitted contexts. The additional dialogue trials run in Python. Neither
the checks nor the silence of the selected council clauses settles how
the council would have answered a question in Cairo’s personal register.
