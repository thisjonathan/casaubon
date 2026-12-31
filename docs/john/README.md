# Reading John in Greek and Latin

John 15:26 says “from the Father” twice. Does it make the same claim
twice? Follow *παρα του πατρος* in the unaccented Greek of Westcott
and Hort alongside *a Patre* in the Clementine Vulgate. In both
[full local volumes](../../sources/_texts/README.md), Jesus first promises
“I will send” (*πεμψω*, *mittam*). Then the subject changes. It is
the Spirit who “proceeds” (*εκπορευεται*, *procedit*).

The [catalog](../../sources/catalog.json) quotes [Westcott and Hort 1881, via Bible Hub](https://biblehub.com/wht/john/1.htm)
for chapter 1 and the [Westcott and Hort 1881 row](https://biblehub.com/texts/john/15-26.htm)
for 15:26. The [Vatican’s Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the Latin excerpts. These separate transcriptions preserve case
and accents in NFC and stop before the next punctuation mark. The English
glosses and readings are editorial.

| Passage | Greek | Latin |
| --- | --- | --- |
| 1:1, final clause | `john-word-grc` · καὶ θεὸς ἦν ὁ λόγος | `john-word-la` · et Deus erat Verbum |
| 1:14, opening clause | `john-flesh-grc` · Καὶ ὁ λόγος σὰρξ ἐγένετο | `john-flesh-la` · Et Verbum caro factum est |
| 15:26, Spirit of truth | `john-spirit-grc` · τὸ πνεῦμα τῆς ἀληθείας ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται | existing `john-spirit` · Spiritum veritatis, qui a Patre procedit |

Although ὁ λόγος and Verbum come last in the final clause of 1:1,
the editors read “the Word” as the subject there as in 1:14. Read “and the
Word was God” alongside “And the Word became flesh” and listen for
the shift from ἦν and erat (“was”) to ἐγένετο and factum est (“became”).
To ask `god(word)` of these verses we would still have to identify
their subject with the Son named by `word` in a council’s argument.

The parallels establish neither a manuscript genealogy nor the Greek
exemplar of the Latin translation. Of the six excerpts, only the Latin
of 15:26 has a document key and a grant.

The last row takes us back to the second “from the Father”, where
John describes the Spirit’s origin. [Case 13](../../sources/13-procession/case.json)
uses the Latin *qui a Patre procedit* as its one premise for `John1526`, so
`proceeds(spirit,father)` is **SUPPORTED**. The earlier promise of
sending supplies no second premise. Reading “from the Father” as
“from the Father alone” would add `soleorigin(spirit,father)`.
A count of one principle would also need a separate premise. Both
questions are **OPEN** in this fragment because neither claim nor
its denial follows under the rules.

## Try it offline

From the repository root (Python 3.10 or later), read 15:26 with
`python3 -m casaubon.library 15:26`. The [collection browser](../collection/README.md)
embeds both versions in the HTML file.
Open `#transcription-john-spirit-grc` and expand
**Read John 15:26 offline in Greek and Latin**.

```sh
python3 -B -m casaubon catalog --language grc --word λογος
python3 -B -m casaubon catalog --language la --word verbum
python3 -B -m casaubon catalog '15:26'
python3 -B -m casaubon source John1526 'proceeds(spirit,father)'
python3 -B -m casaubon source John1526 'soleorigin(spirit,father)'
python3 -B -m casaubon source John1526 'count(principles,one)'
```

`--word` finds both chapter 1 clauses in each language and also
`vincent-union` in Latin. It matches whole excerpt words regardless
of case or accents. The locator search includes metadata.

In a freshly generated [offline reader](../reader/README.md) with
JavaScript enabled, open `desk.html#john-spirit,john-spirit-grc`.
Comparing ἐκπορεύεται with procedit adds no premises. Agda checks
proofs in [emitted contexts](../../agda/README.md#what-the-check-establishes)
and cannot settle the reading.
