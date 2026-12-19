# Reading John in Greek and Latin

Read the [full local volumes](../../sources/_texts/README.md) with
`python3 -m casaubon.library 15:26`. The unaccented Greek and Clementine Latin
volumes provide context for the separately transcribed clauses below.
In the [collection browser](../collection/README.md), open
`#transcription-john-spirit-grc` and expand **Read John 15:26 offline in Greek and Latin**.
Both verses are embedded in the HTML file.

The Greek excerpts follow [Westcott and Hort 1881, via Bible Hub](https://biblehub.com/wht/john/1.htm)
for chapter 1 and the [Westcott and Hort 1881 row](https://biblehub.com/texts/john/15-26.htm)
for 15:26. The [Vatican’s Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the Latin excerpts. The
[catalog](../../sources/catalog.json) preserves case and accents in NFC and stops
before the next punctuation mark. The English glosses and readings are editorial.

| Passage | Greek | Latin |
| --- | --- | --- |
| 1:1, final clause | `john-word-grc` · καὶ θεὸς ἦν ὁ λόγος | `john-word-la` · et Deus erat Verbum |
| 1:14, opening clause | `john-flesh-grc` · Καὶ ὁ λόγος σὰρξ ἐγένετο | `john-flesh-la` · Et Verbum caro factum est |
| 15:26, Spirit of truth | `john-spirit-grc` · τὸ πνεῦμα τῆς ἀληθείας ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται | existing `john-spirit` · Spiritum veritatis, qui a Patre procedit |

Follow ὁ λόγος and Verbum across the first two rows. The glosses keep
“the Word” as subject while ἦν and erat (“was”) give way to ἐγένετο and
factum est (“became”). A reader might then ask `god(word)`. Identifying
this subject with the Son named by `word` in a council’s argument is a
further choice. The five new entries have no document key or grants.
The parallels establish neither a manuscript genealogy nor the Greek
exemplar of the Latin translation.

## Try it offline

Run from the repository root with Python 3.10 or later.

```sh
python3 -B -m casaubon catalog --language grc --word λογος
python3 -B -m casaubon catalog --language la --word verbum
python3 -B -m casaubon catalog '15:26'
python3 -B -m casaubon source John1526 'proceeds(spirit,father)'
python3 -B -m casaubon source John1526 'soleorigin(spirit,father)'
python3 -B -m casaubon source John1526 'count(principles,one)'
```

`--word` searches whole excerpt words ignoring case and accents. Both
searches find the two chapter 1 clauses in their language. Latin also finds
`vincent-union`. The locator search includes metadata. To compare the last
row in the [offline reader](../reader/README.md), open a freshly generated
`desk.html#john-spirit,john-spirit-grc` with JavaScript enabled.

Compare ἐκπορεύεται and procedit. [Case 13](../../sources/13-procession/case.json)
maps only the Latin relative clause to `John1526`. It directly grants
`proceeds(spirit,father)` (**SUPPORTED**). The earlier statement about
sending supplies no second premise. Reading “from the Father” as “from
the Father alone” would add `soleorigin(spirit,father)`. Counting principles
requires a separate premise. Both questions are **OPEN** in this fragment,
so neither sign follows here. Comparing the two cards adds no premises.
Agda checks [emitted contexts](../../agda/README.md#what-the-check-establishes)
and cannot settle the reading.
