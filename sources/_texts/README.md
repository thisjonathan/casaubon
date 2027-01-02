# John in Greek and Latin

What can we learn by reading a quotation in its original setting? In John 15:26
the clause about procession occurs in a verse that also speaks of sending.
Gregory quotes the clause in [Oration 31, section 8](first1k/README.md), where
he asks whether the Spirit is a creature. The two contexts give a reader
different reasons to look closely at the same words.

Both local texts of John can be read directly or searched from the repository
root without a server, download, database, or installation. Each file has one
numbered record per line, including the Greek marker at 5:4.

| Local text | Digital source and attribution | Presentation |
| --- | --- | --- |
| [Greek, Westcott and Hort 1881](john-wh.txt) | [Maurice A. Robinson, maintained by Ulrik Sandborg-Petersen](https://github.com/byztxt/greektext-westcott-hort/tree/91473892d7f36f1227e5c24f8d994d1da40311ad), public domain | The text-only file uses a Latin keyboard encoding. We transcode letters to Greek, join wrapped lines and preserve the brackets. No accents, punctuation or conjectured words have been added. |
| [Latin, Clementine Vulgate](john-clementine.txt) | [eBible.org, latVUC](https://ebible.org/Bible/details.php?id=latVUC), public domain | We select the JOH rows and remove the book prefix. Spelling, ligatures, punctuation and brackets follow the supplied text. |

```sh
python3 -m casaubon.library 1:14
python3 -m casaubon.library 15:26 --json
python3 -m casaubon.library 1 --edition wh --search λόγος
python3 -m casaubon.library --edition clementine --search 'a Patre procedit'
```

Search ignores case and combining accents. References select **numbers within each
edition**. The output groups the editions separately. A number cannot guarantee
parallel wording. For example, compare the end of Greek chapter 6 at 6:71 with
Latin 6:72. Greek 11:57 shares material with the end of Latin 11:56. Greek 5:4
has a number but no words in the supplied file. Neither text fills gaps in the other.

## From a catalog excerpt to the surrounding text

For the procession clause, compare `python3 -m casaubon catalog john-spirit` with
`python3 -m casaubon.library 15:26`. Read the earlier clause about sending before
returning to the relative clause. The [catalog](../catalog.json) preserves the exact
accented Greek or Latin excerpt and the edition used for the reading. The Latin
catalog witness for John 15:26 comes from the [Nova Vulgata](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html).
The bundled full Latin text is a separate witness. Shared wording does not identify
the editions. The [case](../13-procession/README.md) continues to use its own
document key, locator and signed grant. Nothing in these volumes adds a rule or grant.

## Reproduce the files

This optional import is only for maintainers. Use the pinned [Greek archive](https://codeload.github.com/byztxt/greektext-westcott-hort/zip/91473892d7f36f1227e5c24f8d994d1da40311ad)
and the [Latin VPL archive](https://ebible.org/Scriptures/latVUC_vpl.zip).
The [importer](../../scripts/import_john.py) verifies the SHA-256 of each input
member and rejects other releases. The Latin download may change in place.
No upstream archive is required for ordinary use or verification.

```sh
python3 scripts/import_john.py wh.zip latVUC_vpl.zip new-texts
diff new-texts/john-wh.txt sources/_texts/john-wh.txt
diff new-texts/john-clementine.txt sources/_texts/john-clementine.txt
python3 -m unittest tests.test_library
```
