<a id="reuse-the-historical-catalog-as-tei-p5-xml"></a>

# What survives when we export only the catalog excerpts?

**Who says that the Son once did not exist?** The [Nicene anathemas](../../sources/catalog.json#L64-L78)
include the words *πρὶν γεννηθῆναι οὐκ ἦν*. The catalog gloss reads
“Before he was begotten he was not.” If we took that sentence for the
council’s own assertion, we would credit Nicaea with the very position
it condemns.

In Casaubon’s TEI P5 export, `nicaea-before` names the excerpt.
Its `quote` element contains just the Greek printed above. The link
to `#doc.325` identifies the creed in the bibliography, but knowing
where the words occur still leaves us to decide whose view they
express. We learn of the condemnation from the editor’s `reading`
note. **To check that judgment we need the words that frame the
quotation.** The citation tells us where to look for them in the creed.

In a passage from Athanasius we have the whole chapter and can see
how much turns on where we begin quoting. Back at Nicaea, we can
trace the editor’s reading of the missing context to the answer
Casaubon gives about the Son.

## Whose question is it?

In [Athanasius, *Against the Arians* I.12](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L584-L590),
the same Greek words come at the end of a question.
Who has ever seen light without its radiance, Athanasius asks, so as
to say such a thing about the Son? On this tentative local paraphrase,
the analogy challenges the very possibility of an interval when the
Son did not exist. If we began the quotation at *πρὶν*, we would lose
the comparison with light that gives us reason to hear those words
as a position Athanasius rejects.

The whole chapter survives locally as a `div` of type `textpart` with
`n="12"` in William Bright’s edition (1884). The [offline reader](../../sources/_texts/first1k/README.md)
keeps the question but omits a marginal `note` beside the image of
radiance referring to Hebrews 1:3. Both survive in the local XML from
Open Greek and Latin’s
[First1KGreek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

The question tells us how Athanasius introduces the phrase. It supplies
neither the text of the council’s anathema nor evidence of dependence.
The reader key `arians-1` opens the work for reading and adds no
document to the calculus.

## Why does the sign change?

For `nicaea-before`, the citation’s `citedRange` locates the second
reported proposition in the closing anathemas of
[Urkunde 24](https://www.fourthcentury.com/urkunde-24/), Greek text
after Dossetti. We have used the local catalog here. To check how the
council introduces the proposition, we would need to read the surrounding
Greek in that edition.

We can already see what the editor has taken as a premise, or *grant*.
The `grant` note pairs `!priorabsence(word)` with
[Closing anathemas §2 of document `325`](../../sources/01-nicaea/case.json#L14-L16).
Why add a sign of denial when the Greek already says *οὐκ ἦν*?
The claim `priorabsence(word)` includes that negative. It means that
the Son, identified with the Word, once did not exist. The `!` records
the council’s rejection of **that whole claim** on the editor’s reading.
It supplies no constructive proof that an affirmation is impossible.

In [Arius’s letter, §4](../../sources/catalog.json#L17-L31), the editors
take the first of several alternatives, “begotten”, as part of Arius’s
own account. They therefore grant `priorabsence(word)` without the `!`.
When we put the same claim to each registered fragment separately,
only the affirmation follows for `Arius` (`SUPPORTED`) and only the
denial for `325` (`OPPOSED`).

The [study of the two witnesses](../studies/01-nicaea.md) follows the
consequences of bringing those answers together.

## Reading the profile

To trace the denial in the XML, we start with the passage whose
`@xml:id` is `nicaea-before`. The table shows where to find the
edition locator beside the quotation and the registry locator beside
the signed premise. Each path starts at `text/body/div[@type='passage']`,
one division per catalog row in catalog order. The default namespace is
`http://www.tei-c.org/ns/1.0` and the editorial apparatus defaults to
English. The header records the title, local editorial responsibility,
publication status, and source description.

| Path | Meaning |
| --- | --- |
| `@xml:id` | Stable catalog ID, unchanged |
| `p/cit/quote` | Exact transcription as character data, with `xml:lang` set to `grc` or `la` |
| `p/cit/bibl/title`, `edition`, `citedRange`, `ptr/@target` | Work, edition, passage locator and edition URL, all within the citation's `bibl` |
| `p/note[@type='gloss']` | Local English gloss |
| `p/note[@type='reading']` | Local interpretation, including qualifications |
| `@corresp` | Optional fragment link to the mapped document |
| `p/note[@type='grant']` | One per selected direct grant in order. The signed formula appears in `code` and its registry locator in `seg[@type='locator']` |

All three note types identify the header’s `#local.editor` via `resp`.
To find which document supplies a grant, follow the enclosing
division’s `@corresp` to `#doc.KEY` in `text/back/div/listBibl/bibl`.
Each referenced document appears once, in first-use order. The prefix
accommodates numeric keys and the dot distinguishes generated IDs from
catalog IDs.

Exporting `tertullian-unity` alone puts `#doc.Tert25` in the back matter.
The record gives the original key `Tert25` in `n`, registry title in
`title`, registry URL in `ptr/@target`, and repository path in
`note[@type='mapping']`. That path leads to the [case 02 mapping](../../sources/02-hypostasis/case.json),
where the editor reads *ad substantiae unitatem* as one essence and
grants `count(essences,one)`.

Catalog-only entries such as `john-word-la` (John 1:1) retain their
citations, glosses, and readings but have no `corresp` or grant notes.
An entirely unlinked selection has no back matter.

The [Greek profession](https://www.fourthcentury.com/urkunde-24/) and its
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
show why two citations can supply a single premise. Although `nicaea-son`
and `nicaea-latin` cite different editions, both point to `#doc.325`.
Reading *οὐ ποιηθέντα* and *non factum* as excluding creation licenses
the same `!created(word)` at [Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Distinguishing making from creation would leave that mapping in need of
another justification.

The agreement extends to what the two entries leave out. The English
gloss of the Greek begins with “Begotten” and that of the Latin with “Born”.
Yet neither entry lists `begotten(word,father)`, which the editor also
grants at Profession §1. Even the full catalog export carries only the
direct grants selected for each excerpt. We need the case mapping to
recover the other premises the editor draws from the profession.

To reproduce Casaubon’s answer to the opening question, we start
from the full set of premises for `325`.
The file gives us `!priorabsence(word)`, but before we can say
`OPPOSED` we must also establish that the affirmation does not follow
from the registered fragment under its rules. The export contains
no deductions, verdicts, or Agda certificates.

## Working with the files

Run the examples offline from the repository root with Python 3.10 or
later and the standard library. Use the name of that interpreter in
place of `python3` or `python3.12` as needed. The edition reader opens
Athanasius’s chapter. Only Casaubon’s catalog exports belong in
`tei.parse` or `--inspect`.

```sh
python3.12 -B -m casaubon.patristics arians-1 12
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

The two `source` commands query the registered fragments separately.
Under `SUPPORTED` the first cites the close of Arius’s letter in
*Church History* I.4. Under `OPPOSED` the second prints
`!priorabsence(word)  ←  325 · Closing anathemas §2`. The arrow
points back to the passage that supplies the denial.

Create `catalog.xml` for the examples below. Each output path must be
new and its directory must exist.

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

The file contains only `nicaea-latin` and the bibliography entry for
`325`. A reader can recover the denial of creation but would miss the
condemnation in the closing anathemas. Filtering leaves the registered
grants intact, so the source query still returns `OPPOSED` for
`created(word)` on the full local fragment.

```sh
python3.12 -B -m casaubon.tei --document 325
python3.12 -B -m casaubon.tei --language la
python3.12 -B -m casaubon.tei --unlinked --language grc
```

For `325` the two Greek passages and one Latin passage share a single
bibliography record. Filtering by Latin alone includes unmapped passages.
The last command keeps only unmapped Greek passages, leaving no back matter.

Use an exact, case-sensitive registry key with `--document`. The exporter
rejects both `seven` and `none`, which select the seven councils and the
empty collection in `catalog.search`. For unmapped passages use `--unlinked`
instead of `--document`. These mutually exclusive options each allow
`--language` (`grc` or `la`, both by default). Selections preserve catalog
order and include only referenced documents.

An unknown key, an empty intersection such as `--document Tert25 --language grc`,
or a repeated `--output`, `--document`, or `--language` (even with identical
values) exits with status 2 before XML output or file creation.

### Inspect a local export

To read the Spirit clause of the creed attributed to Constantinople I
offline, export document `381` to a new file and compare it with the
[local passage](../../sources/catalog.json#L79-L94).

```sh
python3.12 -B -m casaubon.tei --document 381 --output creed-381.xml
PYTHONIOENCODING=ascii:replace python3.12 -B -m casaubon.tei --inspect creed-381.xml --compare-catalog
```

Inspection lists passages in file order, each followed by a blank line.
With or without `--compare-catalog`, decode standard output as UTF-8
even when Python’s text streams use ASCII. The commands below display
the full export and separately query the Nicene fragment.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml
python3.12 -B -m casaubon source 325 'created(word)'
```

In the inspection output for `nicaea-before`, the line marked `Reading`
explains the condemnation. Below the path to the case mapping,
`!priorabsence(word)  ←  Closing anathemas §2` records the grant.
The separate `source` command asks about creation, the claim denied
in both versions of the profession.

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

Here `tei.parse` recovers every field from the bytes as a tuple of
validated `catalog.Passage` records. Even when two IDs share a bibliography
entry, `tei.render` preserves input order. A repeated passage ID raises
`ValueError` naming that ID before any XML is returned.

The reader accepts this project's UTF-8 XML 1.0 profile with zero or one
leading byte order mark (BOM). A second BOM is rejected before checking
the optional XML declaration. Namespace prefixes, attribute order, and
indentation between elements may vary. Leaf text retains its spaces.
DTDs, comments, processing instructions, extra markup, duplicate IDs, and
empty catalogs are rejected.

After applying the catalog rules, the reader compares the entire tree
with a fresh export of the recovered rows. It checks the header, note
order, references, grant locators, and document list against the current
profile and registry. Stale mappings can raise `ValueError`. Use local
catalog-sized files since both trees must fit in memory.

### Compare a selection with the checked-in catalog

Because the fresh export uses the file’s own transcription, deleting
`non` from `natum non factum` could pass inspection despite contradicting
the gloss. The stronger check below would flag `nicaea-latin`
and `excerpt` even if the gloss and grants were unchanged.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml --compare-catalog
```

After profile validation, the command compares every recovered field
by passage ID, including spaces and grant order. It accepts any nonempty
subset in any order and prints the usual output in file order. Unknown
IDs and changed fields appear by passage on standard error with status 2
and no passage output. Neither input changes.

A match therefore establishes agreement with the current local catalog
only for the entries present. Even a perfect match for `nicaea-before`
leaves us dependent on the editor’s account of the condemnation until
we check the wording in the cited edition.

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
and registry mapping, unique IDs, references, escaping, Unicode, and file
creation. These checks cover XML well-formedness and the local profile.
No external TEI schema or Schematron validation was performed. The exporter
never fetches URLs or verifies editions, translations, or readings.
