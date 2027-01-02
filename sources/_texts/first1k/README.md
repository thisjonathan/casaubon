# What follows from “proceeds from the Father”?

In [Oration 31](tlg2022.tlg011.1st1K-grc1.xml), §8, Gregory of Nazianzus
quotes the language of [John 15:26](../README.md). He goes on to say
*οὐ κτίσμα*, “no creature”. A reader who stops at the relative clause
misses the inference Gregory makes. The [procession study](../../../docs/studies/13-procession.md)
asks a different question. Does naming the Father settle how many
principles there are?

To follow Gregory’s inference in context, we can use the [offline
reader](../../../casaubon/patristics.py) to find the quotation and read the
whole of §8. Running the reader without arguments lists the editions. A key
selects a text, and a number selects a division within that edition. When the
location is uncertain, a search finds the word regardless of case or accents.

```sh
python3 -m casaubon.patristics
python3 -m casaubon.patristics oration-31 8
python3 -m casaubon.patristics oration-31 --search εκπορευεται
python3 -m casaubon.patristics decrees-grc 1.1
python3 -m casaubon.patristics decrees-lat 1.1
```

## Does the same verb raise the same question?

```sh
python3 -m casaubon.patristics --concordance εκπορευεται --limit 3 --width 60
python3 -m casaubon.patristics oration-28 28
python3 -m casaubon.patristics oration-31 8
python3 -m casaubon source John1526 'soleorigin(spirit,father)'
```

The first match in [Oration 28](tlg2022.tlg008.1st1K-grc1.xml), §28,
comes among questions about snow, dew and ice. The two matches in
Oration 31, §8, belong to the Gospel quotation and Gregory’s argument
about the Spirit. The last command asks about a separate witness.
The [case 13 mapping](../../13-procession/case.json) grants
`proceeds(spirit,father)` from the Nova Vulgata relative clause.
An exclusive reading would add `soleorigin(spirit,father)`. That question
is `OPEN` in the selected John fragment. Neither Greek occurrence adds a grant.

The concordance searches all 13 editions in [manifest](editions.json)
order, then in reader section order and from left to right, including
overlapping substrings. Each line gives the reader key, local reference,
edition URN, match offsets and a context window. The key and reference
reopen the section. Offsets count Unicode code points from zero in the
reading text, excluding the end position. Paragraph breaks count as one
newline and display as spaces in the window.

`--limit` allows 1–1000 matches (default 20). A further hit triggers a
truncation notice and stops the scan. `--width` allows 1–240 code points
(default 80) including the match, excluding the labels. Windows can cut
through adjacent words. The search rejects an empty term after trimming
and folding, or a term or original match too long for the window.
These options apply only to `--concordance`, used without a key or section.
The same search in Python returns `hits` and a `truncated` flag.

```python
from casaubon.patristics import concordance
result = concordance("Nicomedensium", limit=1, width=60)
print(result["hits"][0]["reference"], result["truncated"])  # 1.1 False
```

**Whose words are in the window?** At 1.1 the [Greek edition](tlg2035.tlg003.1st1K-grc1.xml)
puts a reference to Schwartz in a footnote. Searching for `Nachr` there
finds nothing in the reading text. A concordance search for `Schwartz`
does find [Latin 1.1](tlg2035.tlg003.1st1K-lat1.xml). The bibliographic
credit sits inside the opening paragraph before Constantine’s address.
The reader excludes marked notes and deletions, but only the context
can distinguish such editorial prose and quoted voices from the speaker.

## Where does the text come from?

| Author or collection in the edition | Work and local XML | Reader keys | Printed source |
| --- | --- | --- | --- |
| Eusebius of Caesarea | [Against Marcellus](tlg2018.tlg007.1st1K-grc1.xml) and [Letter to Flacillus](tlg2018.tlg008.1st1K-grc1.xml) | `marcellus`, `flacillus` | Erich Klostermann, *Eusebius Werke* 4 (1906) |
| Gregory of Nazianzus | Theological orations [27](tlg2022.tlg007.1st1K-grc1.xml), [28](tlg2022.tlg008.1st1K-grc1.xml), [29](tlg2022.tlg009.1st1K-grc1.xml), [30](tlg2022.tlg010.1st1K-grc1.xml), [31](tlg2022.tlg011.1st1K-grc1.xml) | `oration-27` through `oration-31` | Arthur James Mason (1899) |
| Athanasius of Alexandria | [On the Incarnation](tlg2035.tlg002.1st1K-grc1.xml) | `incarnation` | Archibald Robertson, 2nd ed. (1893) |
| Athanasius of Alexandria | Orations against the Arians [I](tlg2035.tlg130.1st1K-grc1.xml), [II](tlg2035.tlg131.1st1K-grc1.xml), [III](tlg2035.tlg132.1st1K-grc1.xml) | `arians-1` through `arians-3` | William Bright (1884) |
| *De decretis*, excerpts cataloged under Athanasius | [Greek](tlg2035.tlg003.1st1K-grc1.xml) and [Latin translation](tlg2035.tlg003.1st1K-lat1.xml) | `decrees-grc`, `decrees-lat` | Loeschke and Heinemann, *Gelasius Kirchengeschichte* (1918) |

**Who is speaking?** The last pair bears the title *De decretis Nicaenae
synodi (Chapters 41 and 42)* in both headers. At 1.1 Constantine
addresses the church at Nicomedia. The Greek file continues after 1.17
with a separate address to Theodotus at 2.1. The Latin file ends at
1.17. The two headers alone would obscure that difference. None of the
thirteen files automatically supplies a premise to the formal cases.

## Editions and reuse

The XML files are unmodified copies from the Open Greek and Latin
Project's [First1KGreek collection](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data),
distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Each TEI header retains its contributor credits, publication statement,
printed source and license. The [manifest](editions.json) pins the
upstream commit and SHA-256 digest of every file. For example, the
[Greek text of Oration 31](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
uses the first two parts of the filename as its upstream directories.

The reading view of these texts is also available under CC BY-SA 4.0.
It prints the numbered divisions' paragraphs, including embedded
quotations, with whitespace collapsed. It omits headings, notes and
text marked for deletion. Printed line-end hyphens and quotation marks
can interrupt a search. The XML preserves the apparatus and the markup
needed to check a reading. These digital editions have not been
collated here against the printed pages or manuscripts.
