<a id="reuse-the-historical-catalog-as-tei-p5-xml"></a>

# What survives when we export only the catalog excerpts?

**Who says that the Son once did not exist?** The [Nicene anathemas](../../sources/catalog.json#L64-L78)
include the words *πρὶν γεννηθῆναι οὐκ ἦν*. The catalog gloss reads
“Before he was begotten he was not.” If we took that sentence for the
council’s own assertion, we would credit Nicaea with the very position
it condemns.

In Casaubon’s TEI P5 export, `nicaea-before` names the excerpt.
Its `quote` element contains just the Greek printed above. The link
to `#doc.325` takes us to a bibliography entry for the creed.
That entry identifies the document without reproducing the rest
of the anathema. How do we know that the council rejects the claim?

The editor’s `reading` note tells us that the council condemns it.
**To check that judgment we need the words that frame the
quotation.** The citation tells us where to look for them in the creed.

Athanasius uses the same phrase in a chapter we have in full.
There we can see how much turns on where we begin quoting. When
we return to Nicaea, we can trace how the editor’s reading of the
anathema puts the council at odds with Arius.

## Whose question is it?

In [Athanasius, *Against the Arians* I.12](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L584-L590),
the same Greek words come at the end of a question.
Who has ever seen light without its radiance, Athanasius asks, so as
to say such a thing about the Son? On this tentative local paraphrase,
the analogy challenges the very possibility of an interval when the
Son did not exist. If we began the quotation at *πρὶν*, we would lose
the comparison with light that gives us reason to hear those words
as a position Athanasius rejects.

The [offline reader](../../sources/_texts/first1k/README.md) opens
the work under the key `arians-1` without adding a document to the
calculus. It displays the question but omits a marginal `note`
beside the image of radiance. The note refers to Hebrews 1:3.

Both the question and the note survive in the local XML. The whole
chapter of William Bright’s edition (1884) occupies a `div` of type
`textpart` with `n="12"` in Open Greek and Latin’s
[First1KGreek edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

The comparison with light helps us understand why Athanasius
quotes the phrase. It supplies neither the text of the council’s
anathema nor evidence that one text depends on the other.

## Why does the sign change?

How, then, does the council introduce the proposition? In the entry
`nicaea-before`, the citation’s `citedRange` directs us to the second
reported proposition in the closing anathemas of
[Urkunde 24](https://www.fourthcentury.com/urkunde-24/), Greek text
after Dossetti. We have consulted only the local catalog for this
quotation. To check the council’s wording we would need to read the
surrounding Greek in that edition.

We can already see what the editor has taken as a premise, or *grant*.
The `grant` note pairs `!priorabsence(word)` with
[Closing anathemas §2 of document `325`](../../sources/01-nicaea/case.json#L14-L16).

Why add a sign of denial when the Greek already says *οὐκ ἦν*?
The claim `priorabsence(word)` includes that negative. It means that
the Son, identified with the Word, once did not exist. The `!` records
the council’s rejection of **that whole claim** on the editor’s reading.
The denial alone supplies no constructive proof that the affirmation
cannot follow from the council’s premises under the rules.

In the catalog excerpt from [Arius’s letter, §4](../../sources/catalog.json#L17-L31),
πρὶν (before) introduces a list of alternatives. The clause ends
with οὐκ ἦν (he was not). The editors read this clause
as Arius’s own account and isolate the first alternative, “begotten”,
for comparison with the creed. On that reading, Arius affirms that
the Son did not exist before he was begotten. The editors therefore
grant `priorabsence(word)` without the `!`.

Both registered fragments affirm that the Father begot the Son.
To see where they disagree, we put the claim about his prior absence
to each fragment separately. Only the affirmation follows for `Arius`
(`SUPPORTED`) and only the denial for `325` (`OPPOSED`).
The [study of the two witnesses](../studies/01-nicaea.md) follows
the consequences of pooling their premises.

## Reading the profile

In the XML, the passage whose `@xml:id` is `nicaea-before` gives us
two locators. The one beside the quotation tells us where to check
the Greek in the cited edition. The one beside the signed premise
tells us where to check the grant in Casaubon’s registry.

Each path in the table starts at `text/body/div[@type='passage']`.
The exporter writes one such division per selected catalog row in
catalog order. The default namespace is `http://www.tei-c.org/ns/1.0`,
and the editorial apparatus defaults to English. The header records
the title, local editorial responsibility, publication status, and
source description.

| Path | Meaning |
| --- | --- |
| `@xml:id` | Stable catalog ID, unchanged |
| `p/cit/quote` | Exact transcription as character data, with `xml:lang` set to `grc` or `la` |
| `p/cit/bibl/title`, `edition`, `citedRange`, `ptr/@target` | Work, edition, passage locator and edition URL, all within the citation's `bibl` |
| `p/note[@type='gloss']` | Local English gloss |
| `p/note[@type='reading']` | Local interpretation, including qualifications |
| `@corresp` | Optional fragment link to the mapped document |
| `p/note[@type='grant']` | One per selected direct grant in order. The signed formula appears in `code` and its registry locator in `seg[@type='locator']` |

The `resp` attribute on all three types of note credits the header’s
`#local.editor`. To find the document to which the editor attributes
a grant, follow the enclosing division’s `@corresp` to `#doc.KEY` in
`text/back/div/listBibl/bibl`. Each referenced document appears once,
in first-use order. The prefix accommodates numeric keys, and the dot
distinguishes generated IDs from catalog IDs.

For example, if we export `tertullian-unity` alone, its link leads
to `#doc.Tert25` in the back matter. The record gives the original
key `Tert25` in `n`, the registry title in `title`, the registry URL in
`ptr/@target`, and the repository path in `note[@type='mapping']`.
The editor reads *ad substantiae unitatem* as one essence. We can
follow that path to the [case 02 mapping](../../sources/02-hypostasis/case.json)
to check the corresponding grant, `count(essences,one)`.

Catalog-only entries such as `john-word-la` (John 1:1) retain their
citations, glosses, and readings but have no `corresp` or grant notes.
If every entry in the selection is unlinked, the file has no back matter.

Two excerpts can also point to the same document. The entries
for the [Greek profession](https://www.fourthcentury.com/urkunde-24/) and its
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm),
`nicaea-son` and `nicaea-latin`, cite different editions, but both
point to `#doc.325`. The editor reads *οὐ ποιηθέντα* and *non factum*
as excluding creation. On that reading, both entries cite the same
grant, `!created(word)`, at [Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Distinguishing making from creation would leave that mapping in need of
another justification.

Could we reconstruct all the premises of the profession from these
two entries? The English gloss of the Greek begins with “Begotten”
and that of the Latin with “Born”. Yet neither entry lists
`begotten(word,father)`, which the editor also grants at Profession §1.
Even the full catalog export carries only the direct grants selected
for each excerpt. The case mapping lists the other premises the
editor draws from the profession.

This limit on what we can recover matters for the opening question.
In `nicaea-before` we find the denial `!priorabsence(word)`.
Before we can say `OPPOSED`, we must also establish that the affirmation
does not follow under the rules from the full set of premises for
`325`, including those the export omits. The export contains
no deductions, verdicts, or Agda certificates.

## Working with the files

The edition reader opens Athanasius’s chapter so we can read the
quotation in context. The two `source` commands ask separately
whether Arius’s letter and the Nicene creed support the claim
that the Son once did not exist.

Run the examples offline from the repository root with Python 3.10 or
later and the standard library. Use the name of that interpreter in
place of `python3` or `python3.12` as needed. Use `tei.parse` and
`--inspect` only with Casaubon’s catalog exports.

```sh
python3.12 -B -m casaubon.patristics arians-1 12
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

Under `SUPPORTED`, the first `source` command cites the close of
Arius’s letter in *Church History* I.4. Under `OPPOSED`, the second
prints `!priorabsence(word)  ←  325 · Closing anathemas §2`. The arrow
points back to the passage that supplies the denial.

Create `catalog.xml` for the later examples, then run the tests for
exporting, recovering, and selecting passages. Each output path must
be new, and its directory must exist.

```sh
python3 -B -m casaubon.tei --output catalog.xml
python3 -B -m unittest -v tests.test_tei tests.test_tei_roundtrip tests.test_tei_selection
```

The exporter validates the whole [catalog](../../sources/catalog.json)
and builds the XML before opening the output file. It refuses to
overwrite existing files or follow symbolic links at the output path.
A failed write can leave an incomplete new file. Without `--output`,
the exporter sends the same UTF-8 bytes to standard output. Shell
redirection can truncate a file before Python starts.

### Export a selection

What would a reader miss if we exported only the Latin excerpt
from the Nicene creed? We can check that selection against the
catalog, then put the question of the Word’s creation to the full
registered fragment for `325`.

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

We can widen the selection by dropping either filter. We can also
look for passages in a given language that have no document link.

```sh
python3.12 -B -m casaubon.tei --document 325
python3.12 -B -m casaubon.tei --language la
python3.12 -B -m casaubon.tei --unlinked --language grc
```

For `325`, the two Greek passages and one Latin passage share a single
bibliography record. Filtering by Latin alone includes unmapped passages.
The last command keeps only unmapped Greek passages, leaving no back matter.

Use an exact, case-sensitive registry key with `--document`. The exporter
rejects both `seven` and `none`, which select the seven councils and the
empty collection in `catalog.search`. For unmapped passages use `--unlinked`
instead of `--document`. These mutually exclusive options each allow
`--language` (`grc` or `la`, both by default). The exporter preserves
catalog order and lists only the documents the selection references.

The exporter exits with status 2 before writing XML or creating a file
if the key is unknown or the filters leave no passages, as with
`--document Tert25 --language grc`. Repeating `--output`, `--document`,
or `--language` has the same effect, even with identical values.

### Inspect a local export

Inspection lets us read the selected passages offline and check their
links against the local registry without writing files or adding grants.
To check the wording as well, export the Spirit clause of the creed
attributed to Constantinople I (document `381`) to a new file, then
compare it with the [local passage](../../sources/catalog.json#L79-L94).

```sh
python3.12 -B -m casaubon.tei --document 381 --output creed-381.xml
PYTHONIOENCODING=ascii:replace python3.12 -B -m casaubon.tei --inspect creed-381.xml --compare-catalog
```

Inspection lists passages in file order, each followed by a blank line.
With or without `--compare-catalog`, decode standard output as UTF-8
even when Python’s text streams use ASCII.

The full export lets us trace both Nicene denials to their clauses.
We can then compare the citations for creation with the passage
`source` cites for its verdict.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml
python3.12 -B -m casaubon source 325 'created(word)'
```

In the inspection output for `nicaea-before`, the line marked `Reading`
explains the condemnation. Below the path to the case mapping,
`!priorabsence(word)  ←  Closing anathemas §2` records the grant.
For `nicaea-son` and `nicaea-latin`, the grant `!created(word)`
points to Profession §1. The separate `source` command cites that
same clause for its verdict on creation.

Inspection excludes export filters and `--output`. If `--inspect`
appears twice, even for the same path, the command exits with status 2
before reading either file and leaves standard output empty. This holds
with or without `--compare-catalog`. On validation failure, the command
reports the filename and context, exits with status 2, and prints no
passages.

The Python example checks every recovered field against the catalog,
then asks whether both citations for `!created(word)` survive a
second export in the same order.

```python
from pathlib import Path
from casaubon import catalog, tei

rows = tei.parse(Path("catalog.xml").read_bytes())
assert rows == catalog.load()
pair = tuple(catalog.search(rows, document="325", grant="!created(word)"))
assert [p.id for p in pair] == ["nicaea-son", "nicaea-latin"]
assert tei.parse(tei.render(iter(pair))) == pair
```

The function `tei.parse` returns a tuple of validated `catalog.Passage`
records. Even when two IDs share a bibliography entry, `tei.render`
preserves input order. If a passage ID occurs twice, `tei.render`
raises `ValueError` naming that ID before returning any XML.

Which differences in the XML leave the recovered text unchanged?
Namespace prefixes, attribute order, and indentation between elements
may vary. The reader preserves spaces in leaf text. It accepts this
project’s UTF-8 XML 1.0 profile with zero or one leading byte order
mark (BOM). It rejects a second BOM before checking the optional XML
declaration. It also rejects DTDs, comments, processing instructions,
extra markup, duplicate IDs, and empty catalogs.

After applying the catalog rules, the reader compares the entire tree
with a fresh export of the recovered rows. It checks the header, note
order, references, grant locators, and document list against the current
profile and registry. Stale mappings can raise `ValueError`. Use local
catalog-sized files since both trees must fit in memory.

### Compare a selection with the checked-in catalog

If a copy of `catalog.xml` lost `non` from `natum non factum`, the
altered Latin could pass inspection despite contradicting the gloss.
The fresh export would repeat the file’s own transcription. With
`--compare-catalog`, the reader checks the wording against the local
catalog and would flag `nicaea-latin` and `excerpt` even if the gloss
and grants were unchanged.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml --compare-catalog
```

After profile validation, the command compares every recovered field
by passage ID, including spaces and grant order. It accepts any nonempty
subset in any order and prints the usual output in file order. If it
finds unknown IDs or changed fields, it lists them by passage on standard
error, exits with status 2, and prints no passages. Neither input changes.

A match therefore establishes agreement with the current local catalog
only for the entries present. Even a perfect match for `nicaea-before`
leaves us dependent on the editor’s account of the condemnation until
we check the wording in the cited edition.

### Read a transcription with ElementTree

To quote just the Greek clause on the Son, use `xml:id` to find
`nicaea-son` and read its `quote` element in the TEI namespace.

```python
import xml.etree.ElementTree as ET

ns = {"t": "http://www.tei-c.org/ns/1.0", "xml": "http://www.w3.org/XML/1998/namespace"}
tree = ET.parse("catalog.xml")
entry = tree.find("./t:text/t:body/t:div[@xml:id='nicaea-son']", ns)
print(entry.findtext("t:p/t:cit/t:quote", namespaces=ns))
```

XML escaping can change the serialized spelling of special characters.
The parsed text preserves the spaces and accents of the catalog
transcription.

The tests check every row and registry mapping, unique IDs, references,
escaping, Unicode, and file creation. These checks cover XML
well-formedness and the local profile. No external TEI schema or
Schematron validation was performed. The exporter never fetches URLs
or verifies editions, translations, or readings.
