<a id="reuse-the-historical-catalog-as-tei-p5-xml"></a>

# What survives when we export only the catalog excerpts?

**Who says that the Son once did not exist?** The words *πρὶν γεννηθῆναι
οὐκ ἦν* occur in the [Nicene anathemas](../../sources/catalog.json#L64-L78).
The catalog gloss reads “Before he was begotten he was not.” Read as the
council’s own assertion, the sentence would commit Nicaea to the very
position it condemns. The TEI `quote` element alone cannot tell us
which voice we hear.

Casaubon’s TEI P5 export preserves the editor’s reason for assigning a
denial to Nicaea. **It cannot restore the words around the quotation.**
To see what those words can do, we can follow the same phrase into a
different argument for which the whole chapter is available locally.

## Whose question is it?

In [Athanasius, *Against the Arians* I.12](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L584-L590),
the phrase comes at the end of a question. Who has ever seen light
without its radiance, Athanasius asks, so as to say such a thing about
the Son? On this reading, the analogy challenges the very
possibility of the interval the quoted words suggest. The question
gives us a reason to distinguish the speaker from the position he voices.

In William Bright’s edition (1884), the chapter is a `div` of type
`textpart` with `n="12"`. A marginal `note` beside the image of radiance
refers to Hebrews 1:3. The [offline reader](../../sources/_texts/first1k/README.md)
keeps the question and omits the marginal reference. The XML retains both.
This parallel supplies neither the text of the council’s anathema nor
evidence of dependence. The reader key `arians-1` adds no document to
the calculus.

The Greek phrase above follows the catalog and also occurs unchanged in
I.12. The local XML comes from Open Greek and Latin’s
[First1KGreek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The account of the question is a tentative local paraphrase.

## Why does the sign change?

For `nicaea-before`, the exported division represents one catalog record.
Its `citedRange` identifies the second reported proposition in the closing
anathemas of [Urkunde 24](https://www.fourthcentury.com/urkunde-24/),
Greek text after Dossetti. The `reading` note explains the condemnation,
while the `grant` note locates `!priorabsence(word)` at
[Closing anathemas §2 of document `325`](../../sources/01-nicaea/case.json#L14-L16).
These are two ways of locating the passage, one in the cited edition
and the other in the local account of what the council denies.

The distinction matters when we ask whether the Son once lacked existence.
In [Arius’s letter, §4](../../sources/catalog.json#L17-L31), the editors
take the first of several alternatives as his own claim, so `Arius`
supports `priorabsence(word)`. For `325` the answer is `OPPOSED`.
The Greek negative belongs to the proposition in question. The further
denial, marked by `!`, belongs to the council’s response to it.
The [study of the two witnesses](../studies/01-nicaea.md) follows the
consequences of bringing those answers together.

## Reading the profile

The default namespace is `http://www.tei-c.org/ns/1.0`. English is the
default language for the editorial apparatus. The header records the title,
local editorial responsibility, publication status and source description.
Each `text/body/div[@type='passage']` represents one row in catalog order.
The paths below start there.

| Path | Meaning |
| --- | --- |
| `@xml:id` | Stable catalog ID, unchanged |
| `p/cit/quote` | Exact transcription as character data, with `xml:lang` set to `grc` or `la` |
| `p/cit/bibl/title`, `edition`, `citedRange`, `ptr/@target` | Work, edition, passage locator and edition URL, all within the citation's `bibl` |
| `p/note[@type='gloss']` | Local English gloss |
| `p/note[@type='reading']` | Local interpretation, including qualifications |
| `@corresp` | Optional fragment link to the mapped document |
| `p/note[@type='grant']` | One per selected direct grant in order. The signed formula appears in `code` and its registry locator in `seg[@type='locator']` |

All three note types point to the header's `#local.editor` via `resp`.
The document for every grant comes from the containing division.
`#doc.KEY` points into `text/back/div/listBibl/bibl`. Each referenced
document appears once in first-use order, with the original key in `n`,
registry title in `title`, registry URL in `ptr/@target` and repository path
in `note[@type='mapping']`. The dots keep generated IDs distinct from catalog
IDs and the prefix accommodates numeric keys.

Catalog-only entries such as `john-word-la` (John 1:1) retain their citations,
glosses and readings but have no `corresp` or grant notes. An entirely
unlinked selection has no back matter.

`tertullian-unity` points to `#doc.Tert25`. The [case 02 mapping](../../sources/02-hypostasis/case.json)
reads *ad substantiae unitatem* as one essence and supplies the direct grant
`count(essences,one)`. Exporting this passage alone includes a bibliography
entry for `Tert25` in the back matter.

The [Greek profession](https://www.fourthcentury.com/urkunde-24/) and its
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
show why two citations can supply a single premise. Although `nicaea-son`
and `nicaea-latin` cite different editions, both point to `#doc.325`.
Reading *οὐ ποιηθέντα* and *non factum* as excluding creation licenses
the same `!created(word)` at [Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Distinguishing making from creation would leave that mapping in need of
another justification.

The sign `!` records a direct denial here. It supplies no constructive
proof that an affirmation is impossible. The export carries selected
direct grants only, so a missing grant tells us little about the author’s
position. Deductions, verdicts and Agda certificates lie outside the file.

## Working with the files

The examples run offline from the repository root with Python 3.10 or
later and the standard library. The first command opens the chapter with
the edition reader. Only Casaubon’s own catalog exports belong in
`tei.parse` or `--inspect`. The two source queries consult the registered
fragments independently.

```sh
python3.12 -B -m casaubon.patristics arians-1 12
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

The full export below creates `catalog.xml` for the inspection and Python
examples. Each output path must be new and its directory must exist.

```sh
python3 -B -m casaubon.tei --output catalog.xml
python3 -B -m unittest -v tests.test_tei tests.test_tei_roundtrip tests.test_tei_selection
```

The exporter validates the whole [catalog](../../sources/catalog.json)
and builds the XML before opening a file. Exclusive creation refuses
existing files and symbolic links. A failed write can leave an incomplete
new file. Without `--output`, the same UTF-8 bytes go to standard output.
Shell redirection can truncate a file before Python starts.

### Export a selection

```sh
python3.12 -B -m casaubon.tei --document 325 --language la --output nicaea-la.xml
python3.12 -B -m casaubon.tei --inspect nicaea-la.xml --compare-catalog
python3.12 -B -m casaubon source 325 'created(word)'
```

Only `nicaea-latin` and its document record for `325` travel in this
selection. The source query still returns `OPPOSED` on the full local
fragment. Export filters change no grants.

```sh
python3.12 -B -m casaubon.tei --document 325
python3.12 -B -m casaubon.tei --language la
python3.12 -B -m casaubon.tei --unlinked --language grc
```

The first selection keeps two Greek passages and one Latin passage under one
bibliography record. The second includes even unmapped Latin passages.
The third restricts the export to unmapped Greek passages and therefore
has no back matter.

`--document` takes the exact, case-sensitive key of one registered document.
In `catalog.search`, `seven` selects the seven councils and `none` selects
an empty collection. The TEI exporter rejects both as unknown document keys.
To select passages without a document mapping, use `--unlinked`.

`--document` and `--unlinked` are mutually exclusive. Either can accompany
`--language` (`grc` or `la`, both by default).
Matching rows retain catalog order and only referenced documents appear.
An unknown key, an empty intersection such as `--document Tert25 --language grc`
or a repeated `--output`, `--document` or `--language` (even with identical
values) exits with status 2 before XML output or file creation.

### Inspect a local export

To read the Spirit clause of the creed attributed to Constantinople I
offline, export document `381` to a new file and compare it with the
[local passage](../../sources/catalog.json#L79-L94).

```sh
python3.12 -B -m casaubon.tei --document 381 --output creed-381.xml
PYTHONIOENCODING=ascii:replace python3.12 -B -m casaubon.tei --inspect creed-381.xml --compare-catalog
```

With or without `--compare-catalog`, successful inspection writes UTF-8
bytes to standard output even when Python’s text streams use ASCII.
Each formatted passage ends with a blank line. A terminal or program
reading the output needs to decode it as UTF-8 to display the Greek
and Latin transcriptions correctly.

For the full export above, the inspection lists the passages in file
order. The separate source query asks what the Nicene fragment denies.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml
python3.12 -B -m casaubon source 325 'created(word)'
```

Inspection checks the file against the local registry without writing
files or adding grants. It excludes export filters and `--output`.
Repeating `--inspect` even for the same path, with or without
`--compare-catalog`, exits with status 2 before reading either file and
leaves standard output empty. Validation failures report the filename and
context with status 2 and no passages.

```python
from pathlib import Path
from casaubon import catalog, tei

rows = tei.parse(Path("catalog.xml").read_bytes())
assert rows == catalog.load()
pair = tuple(catalog.search(rows, document="325", grant="!created(word)"))
assert [p.id for p in pair] == ["nicaea-son", "nicaea-latin"]
assert tei.parse(tei.render(iter(pair))) == pair
```

`tei.parse` recovers a tuple of validated `catalog.Passage` records from
bytes. Here the full export recovers every field. The pair illustrates
how `tei.render` preserves input order even when two IDs share one
bibliography entry. Repeating a passage ID raises `ValueError` naming
that ID before any XML is returned.

The reader accepts this project's UTF-8 XML 1.0 profile with zero or one
leading byte order mark (BOM). A second BOM is rejected before checking
the optional XML declaration. Namespace prefixes, attribute order and
indentation between elements may vary. Leaf text retains its spaces.
DTDs, comments, processing instructions, extra markup, duplicate IDs and
empty catalogs are rejected.

The reader applies the catalog rules, then compares the entire tree with
a fresh export of the recovered rows. This checks the header, note order,
references, grant locators and document list against the current registry.
Stale mappings can raise `ValueError`. Both trees must fit in memory,
so the reader is intended for local catalog-sized files.

### Compare a selection with the checked-in catalog

Deleting `non` from `natum non factum` while leaving the gloss and grants
intact could pass ordinary inspection. The following stronger check would
flag `nicaea-latin` and `excerpt` in such an altered export.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml --compare-catalog
```

After profile validation, the command looks up each passage by ID and
compares every recovered field exactly, including spaces and grant order.
A nonempty subset in any passage order is fine. On success it prints the
usual inspection output in file order. Unknown IDs and changed fields are
reported by passage on standard error with exit status 2 and no passage
output. Neither input is modified.

A match establishes agreement with the current local records only.
It cannot establish completeness, verify the cited edition or justify
the editorial reading.

### Read a transcription with ElementTree

```python
import xml.etree.ElementTree as ET

ns = {"t": "http://www.tei-c.org/ns/1.0", "xml": "http://www.w3.org/XML/1998/namespace"}
tree = ET.parse("catalog.xml")
entry = tree.find("./t:text/t:body/t:div[@xml:id='nicaea-son']", ns)
print(entry.findtext("t:p/t:cit/t:quote", namespaces=ns))
```

XML escaping can change the serialized spelling of special characters.
The parsed text preserves spaces and accents. The tests check every row
and registry mapping, unique IDs, references, escaping, Unicode and file
creation. These checks cover XML well-formedness and the local profile.
No external TEI schema or Schematron validation was performed. The exporter
never fetches URLs or verifies editions, translations or readings.
