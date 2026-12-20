# What follows from “proceeds from the Father”?

In [Oration 31](tlg2022.tlg011.1st1K-grc1.xml), §8, Gregory of Nazianzus
quotes the language of [John 15:26](../README.md). He goes on to say
*οὐ κτίσμα*, “no creature”. A reader who stops at the relative clause
misses the inference Gregory makes. The [procession study](../../../docs/studies/13-procession.md)
asks a different question. Does naming the Father settle how many
principles there are?

The [offline reader](../../../casaubon/patristics.py) lists the editions
with no arguments. A key selects a text. The numbers select a division
in that particular edition. Search ignores case and accents.

```sh
python3 -m casaubon.patristics
python3 -m casaubon.patristics oration-31 8
python3 -m casaubon.patristics oration-31 --search εκπορευεται
python3 -m casaubon.patristics decrees-grc 1.1
python3 -m casaubon.patristics decrees-lat 1.1
```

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
Project's [First1KGreek collection](https://github.com/OpenGreekAndLatin/First1KGreek/tree/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data),
distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
Each TEI header retains its contributor credits, publication statement,
printed source and license. The [manifest](editions.json) pins the
upstream commit and SHA-256 digest of every file. For example, the
[Greek text of Oration 31](https://github.com/OpenGreekAndLatin/First1KGreek/blob/07e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
uses the first two parts of the filename as its upstream directories.

The reading view of these texts is also available under CC BY-SA 4.0.
It prints the numbered divisions' paragraphs, including embedded
quotations, with whitespace collapsed. It omits headings, notes and
text marked for deletion. Printed line-end hyphens and quotation marks
can interrupt a search. The XML preserves the apparatus and the markup
needed to check a reading. These digital editions have not been
collated here against the printed pages or manuscripts.
