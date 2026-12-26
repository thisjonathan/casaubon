# Which echoes of John disappear with the notes?

Who has ever prayed to the Spirit? Gregory of Nazianzus voices an
objection in [Oration 31 §12](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1065-L1078)
and answers it by considering what it means to pray *through* the Spirit.
A search for three different words from [John 15:26](../../sources/_texts/john-wh.txt#L681)
can bring a reader here. Yet the third word, *ἐμοῦ*, comes from
[note 17](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1164-L1165).
Where the Gospel speaks of bearing witness “about me”, the note directs
us to [§4](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L388-L390)
for “with me”. The search has counted the same pronoun despite the
change of speaker and the different work the pronoun does.

Could we catch such leads by flagging every apparatus that itself
matches the verse? In §12 the reading shares only *περί* and *πνεῦμα*
with the verse after filtering. The notes share *πνεῦμα* and *ἐμοῦ*.
Neither reaches three. Across two verses in the baseline search,
removing notes costs eleven verse–section pairs. **In nine of those
pairs neither part qualifies alone.** A search of the notes in
isolation would miss them.

## What counts as a match?

The [concordance guide](../concordance/README.md) follows one verb
from the Gospel to Gregory. Here the question is whether words from
different parts of an edition can jointly recommend a section. I use
the whole promise in John 15:26 and a second, shorter query, the opening
of the Gospel [at 1:1](../../sources/_texts/john-wh.txt#L1), where the
spelling of *αρχη* makes a difference. Both come from the local
[Westcott and Hort Greek file](../../sources/_texts/README.md).

Each verse is compared with every numbered reading section in Gregory
of Nazianzus, *Orations* 28 and 31 (Mason, 1899, `oration-28` and
`oration-31`, 31 and 33 sections), and Athanasius, *On the Incarnation*
(Robertson, second edition, 1893, `incarnation`, 331 sections).
The unit is the XML division even when a note comments on earlier
material. Prose means paragraph text outside marked quotations.
The reading adds all `q` or `quote` contents. Notes form a separate
set across the division, including notes inside paragraphs and beside
them. Headings are excluded. These boundaries describe markup, leaving
authorship and unmarked speech to the reader.

A lead requires at least three distinct whole words in common, in
any order and at any distance within the section. Repetition cannot
supply a third word. With the verse fixed, let R and N be the sets of
matching words in the reading and notes. At any threshold k, removal
loses a lead exactly when **|R| < k ≤ |R| + |N ∖ R|**, since only new
words increase the score. This also explains what happens when marked
quotations are added to prose. The [pooling theorem](theory.md#one-theorem-about-all-selections)
asks when individual answers suffice for a union. Here the threshold
is an observation on vocabulary, outside the registered deductive
closure. Its failure to distribute over union requires no new inference rule.

## How stable are the losses?

The baseline drops the iota subscript and omits the folded forms of
`ο η το οι αι τα του της των τω τη τοις ταις τον την τους τας και δε`.
This also removes homographs. “Keep” retains every word. Words start
with a letter and continue through letters and marks. Both searches
ignore case and accents, unifying the two sigmas. “Drop” removes the
iota subscript with the combining marks after Unicode decomposition.
“Write” first turns it into an ordinary iota by case folding. Neither
search repairs line breaks or inflections.

Each row covers all 395 sections. **All** adds notes to the reading.
**Mixed** counts lost leads where notes alone also fall short.
The final column gives every loss by oration and section. The scan
stops after all eight rows, with no limit on returned matches.

| John | Stops | Iota | Prose | Quotes | Notes | Reading | All | Mixed | Lost |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 15:26 | omit | drop | 20 | 0 | 3 | 20 | 23 | 2 | 31.5, 31.12, 31.21 |
| 15:26 | omit | write | 19 | 0 | 3 | 19 | 22 | 2 | 31.5, 31.12, 31.21 |
| 15:26 | keep | drop | 243 | 8 | 36 | 257 | 257 | 0 | — |
| 15:26 | keep | write | 243 | 8 | 36 | 257 | 257 | 0 | — |
| 1:1 | omit | drop | 76 | 2 | 7 | 81 | 89 | 7 | 28.10, 28.11, 28.15, 31.5, 31.17, 31.27, 31.32, 31.33 |
| 1:1 | omit | write | 75 | 1 | 7 | 80 | 87 | 6 | 28.10, 28.11, 28.15, 31.5, 31.17, 31.32, 31.33 |
| 1:1 | keep | drop | 282 | 12 | 36 | 292 | 293 | 0 | 28.25 |
| 1:1 | keep | write | 282 | 12 | 36 | 292 | 293 | 0 | 28.25 |

Keeping common words almost eliminates losses because so many readings
already qualify. Even the one remaining loss is new. Conversely, the
same three losses for 15:26 under both spellings conceal a change in
the number of surviving leads. For 1:1 the difference reaches the loss
list itself. [Oration 31 §26](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2415-L2417)
describes how the Spirit comes to the disciples by degrees, at the
beginning of the Gospel (*ἐν ἀρχῇ*), after the Passion and after
the ascent. [Note 4 in §27](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2444-L2455)
repeats the phrase and pairs each occasion with a manifestation of
the Spirit. That correspondence gives us reason to read the note
with §26 even though the XML places it in §27. Writing the iota
breaks the match with *αρχη* in both places.

What if we keep the baseline spelling and assign just this note to
the passage it explains? The reading in §27 supplies *εν* and *ην*.
Only the note adds *αρχη*, whereas §26 already has all three words
without notes. Moving the note therefore removes one mixed lead
without creating another. For John 1:1 only 31.27 leaves the loss
list, bringing losses from eight to seven and mixed losses from
seven to six. With John 15:26 unchanged, this hypothetical editorial
assignment yields ten losses across both verses, eight of them mixed.
Either change takes §27 off the list. Only writing the iota also
costs us a lead in the reading of §26 itself.

## Can a higher threshold isolate the citation?

At [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L739-L744)
Gregory cites the procession clause before arguing that the Spirit
is no creature. At [Oration 28 §28](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L3097-L3100)
he asks where ice comes from. Both sections score four against 15:26
after filtering and eight otherwise, with either spelling and with or
without notes. No cutoff on that score can separate them. Restricting
the search to marked quotations would lose Gregory’s citation too.
Conversely, the marked words that match 1:1 in
[*On the Incarnation* 3.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L113)
include an opening attributed there to Moses. A quotation boundary
cannot identify the source.

The three editions also limit the comparison. Only the orations have
notes, while only Athanasius has marked quotations. We cannot separate
the effect of an editor’s practice from differences between authors by
comparing their totals. These are leads for reading, with no estimate of influence or of how
many allusions escape detection. The [case 13 mapping](../../sources/13-procession/case.json#L4-L12)
still takes `proceeds(spirit,father)` from the Nova Vulgata relative
clause under `John1526`. Reading the Father as the sole source would
add `soleorigin(spirit,father)`, which remains OPEN in that fragment.
The Greek file and the three reader keys supply no grants.

The short forms above follow the local [Open Greek and Latin editions](../../sources/_texts/first1k/README.md)
from [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
Isolated words have accents normalized for display. English renderings
are tentative local glosses. The XML and printed spellings in the files
are unchanged. Printed volumes and manuscripts were not consulted.

The [offline test](../../tests/test_inquiry_concordance_noise.py) checks
the table against reader offsets and a separate parsing of the XML.

```sh
python3.12 -B -m unittest tests.test_inquiry_concordance_noise
```
