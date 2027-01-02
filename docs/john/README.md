# Reading John in Greek and Latin

John 15:26 says “from the Father” twice. Does it make the same claim
twice? We can hear the repetition in English and trace it in both
[full local volumes](../../sources/_texts/README.md). The unaccented
Greek of Westcott and Hort repeats *παρα του πατρος*, and the
Clementine Vulgate repeats *a Patre*. In both texts the first
“from the Father” belongs to Jesus’ promise “I will send”
(*πεμψω*, *mittam*). By the second, the subject has changed.
It is the Spirit who “proceeds” (*εκπορευεται*, *procedit*).

Suppose we want to know whether the Spirit proceeds from the Father alone. Only
the second occurrence bears directly on that question. To check where the
subject changes, we can compare the full verses with the shorter passages in
the catalog. The last row of the table gives the description of the Spirit that
follows the promise of sending in each language.

The [catalog](../../sources/catalog.json) quotes [Westcott and Hort 1881, via Bible Hub](https://biblehub.com/wht/john/1.htm)
for chapter 1 and the [Westcott and Hort 1881 row](https://biblehub.com/texts/john/15-26.htm)
for 15:26. The [Vatican’s Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)
supplies the Latin excerpts. Its *qui a Patre procedit* also appears
in the Clementine verse, but the two Latin editions are distinct.
The parallels establish neither a manuscript genealogy nor the Greek
exemplar of the Latin translation.

There is a further difference between what we can quote and what we can infer.
The catalog transcriptions preserve case and accents in NFC and stop before the
next punctuation mark. The English glosses and the readings they suggest are
editorial choices.

| Passage | Greek | Latin |
| --- | --- | --- |
| 1:1, final clause | `john-word-grc` · καὶ θεὸς ἦν ὁ λόγος | `john-word-la` · et Deus erat Verbum |
| 1:14, opening clause | `john-flesh-grc` · Καὶ ὁ λόγος σὰρξ ἐγένετο | `john-flesh-la` · Et Verbum caro factum est |
| 15:26, Spirit of truth | `john-spirit-grc` · τὸ πνεῦμα τῆς ἀληθείας ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται | existing `john-spirit` · Spiritum veritatis, qui a Patre procedit |

The first two rows show how an English gloss can bring out a choice
of subject. Although ὁ λόγος and Verbum come last in the final clause
of 1:1, we put “the Word” before the verb in “and the Word was God”.
The opening of 1:14 reads “And the Word became flesh” in our gloss.
On this reading the subject stays the same as the verb changes
from ἦν and erat (“was”) to ἐγένετο and factum est (“became”).
To ask `god(word)` of these verses we would still have to identify
their subject with the Son named by `word` in a council’s argument.

Of the six excerpts, only the Latin of 15:26 has a premise
attached to it in the catalog. Under the document key `John1526`,
[Case 13](../../sources/13-procession/case.json) records what we
take *qui a Patre procedit* in the Nova Vulgata to warrant. We grant
that the Spirit proceeds from the Father, so `proceeds(spirit,father)`
is **SUPPORTED**. The earlier promise of sending supplies no second
premise.

Reading “from the Father” as “from the Father alone” would add
`soleorigin(spirit,father)` and so exclude any contribution by the
Son. A count of one principle of procession would also need a separate
premise. With `John1526` alone, both questions are **OPEN** because
in each case the rules yield neither the claim nor its denial.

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
of case or accents. The search for `15:26` includes metadata,
so it finds both excerpts by their locators. Only `john-spirit`
shows `[John1526]`. The three `source` commands use that document
key to ask what follows from the same Latin passage each time.

In the answer about the Father alone, the **BLOCKED** line explains
why a rule for *denying* the claim cannot apply. To infer that denial,
`jointnotsole` needs the premise that the Father and Son together
are the Spirit’s origin. Our reading of the passage supplies no such
premise. The verdict at the head of the answer is still **OPEN**.

In a freshly generated [offline reader](../reader/README.md) with
JavaScript enabled, open `desk.html#john-spirit,john-spirit-grc`.
The grant appears under **A only**. Comparing ἐκπορεύεται with
procedit adds no premises. Agda checks
proofs in [emitted contexts](../../agda/README.md#what-the-check-establishes)
and cannot settle the reading.
