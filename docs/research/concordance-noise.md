# Which echoes of John disappear with the notes?

Who has ever prayed to the Spirit? Gregory of Nazianzus voices an
objection in [Oration 31 §12](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1065-L1078)
and answers it by considering what it means to pray *through* the Spirit.
In [John 15:26](../../sources/_texts/john-wh.txt#L681)
Jesus promises that the Spirit will bear witness “about me”. How did
that “me” find its way into a discussion of prayer?

In John, *περί* and *ἐμοῦ* stand side by side. In §12 Gregory uses
*περί* when he promises to discuss what is unwritten. To find *ἐμοῦ*
we have to turn to [note 17](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1164-L1165),
counting the notes in §12 in the order they appear in the XML.
Mason directs us back to [§4](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L388-L390),
where Gregory considers what it would mean to rank the Spirit “with me”.
Mason’s cross-reference gives us no reason to think Gregory quotes
Jesus’ promise in §12.

Yet §12 turns up if we look for at least three distinct words from
the verse anywhere in a section, including its notes. Once we set
aside common words, Gregory’s text supplies *περί* and *πνεῦμα*.
The notes repeat *πνεῦμα*, which we count only once, and add
*ἐμοῦ*. Each part supplies two words and together they supply three.
Searching the notes alone would miss the editor’s part in this match.

How often does a match depend on combining the two? We can see
how much turns on where we put a note and how we spell a word
by following a second apparent echo, this time of John 1:1. Then
we can ask whether requiring more words would help us pick out
a passage where Gregory expressly cites the Gospel.

## What counts as a match?

The [concordance guide](../concordance/README.md) follows one verb
from the Gospel to Gregory. Here we take two whole verses from the
local [Westcott and Hort Greek file](../../sources/_texts/README.md),
the promise in John 15:26 and the shorter opening of the Gospel
[at 1:1](../../sources/_texts/john-wh.txt#L1). We compare each verse with the
same 395 numbered sections, first with their notes and then without.
Gregory’s *Orations* 28 and 31 contribute 31 and 33 respectively
(Mason, 1899, `oration-28` and `oration-31`), and Athanasius’s
*On the Incarnation* contributes 331 (Robertson, second edition, 1893,
`incarnation`).

We call the paragraph prose together with any marked
quotations (`q` or `quote`) the **reading**. We exclude headings and
count notes inside or beside paragraphs wherever the XML places
them, even if they explain an earlier section. These boundaries
record markup, leaving authorship open. Words can occur in any order
and at any distance within the section.

In the baseline search we omit common words and drop the iota
subscript. Removing the notes then costs us three matches for John
15:26 and eight for John 1:1. Of these eleven verse–section pairs,
two involve *Oration* 31 §5, which drops out for both verses.
**Nine of the eleven losses are mixed**, like §12, where neither
the reading nor the notes alone reach three.
Only in the other two would a search of the notes alone recover
the match.

Let R and N be the sets of distinct whole words the reading and notes
respectively share with the verse. The reading scores |R|, the number
of words in R. Only words in N ∖ R raise that score, since we have
already counted the rest. In §12 this gives two plus one. Removing the
notes therefore costs us a match at threshold k exactly when
**|R| < k ≤ |R| + |N ∖ R|**. The same reasoning applies when we add
marked quotations to prose.

The [pooling theorem](theory.md#one-theorem-about-all-selections)
asks when separate conclusions suffice to tell us what follows from
combined premises. Here two reports of “below three” leave us
guessing even if we know that each part scored two. If the notes
repeated both words from the reading, we would still have only two.
In §12 they repeat just one. The cutoff measures
word overlap outside Casaubon’s rules of inference.

## How stable are the losses?

The baseline (“omit” under **Stops**) excludes
`ο η το οι αι τα του της των τω τη τοις ταις τον την τους τας και δε`,
including any other words spelled alike after normalization. “Keep”
retains every word. “Drop”, the baseline, removes the iota subscript
under the last letter of *ἀρχῇ* along with the other combining marks
after Unicode decomposition, giving *αρχη*
as in John 1:1. “Write” first converts it to an ordinary iota by case
folding, giving *αρχηι*. All searches ignore case and accents, treat
both sigmas alike, and take a word to begin with a letter and continue
through letters and marks. None repairs line breaks or inflections.

The first five counts in each row give the number of sections out
of 395 that qualify in each search, with no cap on matches. Comparing
**All** (the reading with notes) with **Reading** gives the number
of losses. **Lost** identifies them by oration and section, and
**Mixed** counts those that also fall short in **Notes**.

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

Keeping common words lets so many readings qualify on their own that
only one loss remains, at 28.25, a section absent from both baseline
lists. With common words omitted, the two spellings give the same
three losses for 15:26 even though the number of qualifying readings
falls from 20 to 19. For 1:1 the spelling changes the list itself.
Why does 31.27 disappear?

In [Oration 31 §26](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2415-L2417)
Gregory describes how the Spirit comes to the disciples by degrees, at the
beginning of the Gospel (*ἐν ἀρχῇ*), after the Passion, and after
the ascent. [Note 4 in §27](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2444-L2455)
repeats the phrase and pairs each occasion with a manifestation of
the Spirit. That correspondence gives us reason to read the note
with §26 even though the XML places it in §27.

Suppose we move just that note to §26 and keep the baseline spelling.
The reading in §27 supplies *εν* and *ην*, leaving the note to supply
*αρχη*. Since §26 already has all three, moving the note costs §27
its lead without creating another. For John 1:1 that brings losses
from eight to seven and mixed losses from seven to six. John 15:26
is unchanged, giving ten losses across both verses, eight of them mixed.

Writing the iota produces the same shorter list for a different reason.
It breaks the match with *αρχη* in both the note and Gregory’s own
words. Only this change costs us the lead in the reading of §26.

## Can a higher threshold isolate the citation?

At [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L739-L744)
Gregory appeals to the Gospel, cites the clause about the Spirit
proceeding from the Father, and argues from it that the Spirit is no
creature. At [Oration 28 §28](../../sources/_texts/first1k/tlg2022.tlg008.1st1K-grc1.xml#L3097-L3100)
the same verb serves to ask where ice comes from. Against 15:26 both
sections score four with common words omitted and eight with them
kept, with either spelling and with or without notes.
With common words omitted, a threshold of four keeps both passages.
Raising it to five excludes both.
No cutoff on that score can separate them.

Restricting the search to marked quotations would lose Gregory’s
citation altogether. Yet under the baseline settings it would retain
an apparent echo of John 1:1 in
[*On the Incarnation* 3.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L113).
We learn from the surrounding sentence that Athanasius attributes
the opening to Moses. A quotation mark cannot identify the source.

Only the orations have notes in these files, and only Athanasius has
marked quotations. Their totals cannot separate editorial practice
from differences between writers, measure influence, or tell us how
many allusions we missed.

Gregory uses the clause to argue about the Spirit’s status. Whether
the clause names the Father as the sole source is a different question.
The [case 13 mapping](../../sources/13-procession/case.json#L4-L12)
takes `proceeds(spirit,father)` from the Nova Vulgata relative clause
under `John1526`. An exclusive reading would add `soleorigin(spirit,father)`.
The question remains OPEN because neither answer follows from this
Latin fragment under the current rules. The Greek file and the three reader
keys supply no premises.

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
