# Reuse the historical catalog as TEI P5 XML

From the repository root, use Python 3.10 or later. The exporter runs offline
with the standard library. Choose a new file in an existing directory.

```sh
python3 -B -m casaubon.tei --output catalog.xml
python3 -B -m unittest -v tests.test_tei tests.test_tei_roundtrip tests.test_tei_selection
```

Without `--output`, the command writes the same UTF-8 XML bytes to standard
output for piping. Use `--output` once for exclusive creation. Repeating it,
even with the same path, exits with status 2 before writing XML or creating
any file. Shell redirection can truncate an existing file before Python starts.

The exporter loads the whole [catalog](../../sources/catalog.json) and builds
the XML before opening the file. Existing files and symbolic links are refused.
A write failure such as a full disk can leave an incomplete new file.

## Export a selection

Use an exact, case-sensitive document key and an excerpt language together
to export just the Latin rendering of the Nicaea profession. Check the
result against the local catalog, then ask about the mapped denial.

```sh
python3.12 -B -m casaubon.tei --document 325 --language la --output nicaea-la.xml
python3.12 -B -m casaubon.tei --inspect nicaea-la.xml --compare-catalog
python3.12 -B -m casaubon source 325 'created(word)'
```

The file contains only `nicaea-latin` and one document record for `325`.
The source query still uses the full local fragment for `325`. Exporting a
selection changes neither the grants nor the reading of *non factum*.

```sh
python3.12 -B -m casaubon.tei --document 325
python3.12 -B -m casaubon.tei --language la
python3.12 -B -m casaubon.tei --unlinked --language grc
```

The first command keeps both languages and shares one bibliography record
across three passages. The second keeps all Latin passages, including those
without mappings. The third keeps only unmapped Greek passages and omits
the back matter. Use `--unlinked` instead of `--document` for these rows.

Filters apply only to export. Use `--document` and `--language` at most
once each. Repeating either option, even with the same value, exits with
status 2 before writing XML or creating a file. Choose one language
(`grc` or `la`) or omit it for both.

The exporter validates the entire catalog, keeps matching
rows in catalog order and includes only the documents they reference.
Without filters it exports the full catalog. An unknown key or an empty
intersection such as `--document Tert25 --language grc` exits with status 2
before writing XML or creating a file. Inspection requires a nonempty body.

## Inspect a local export

After exporting above, inspect the passages in file order and follow the
Nicaea example to a typed question.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml
python3.12 -B -m casaubon source 325 'created(word)'
```

Use `--inspect` once per invocation. Repeating it, even with the same path,
exits with status 2 before reading either file and prints nothing to standard
output. This also applies with `--compare-catalog`.

Inspection reads the file and local registry without writing files or adding
grants. It cannot be combined with `--output`. If validation fails, it exits
with status 2, reports the filename and context, and prints no passages.

Look for **οὐ ποιηθέντα** and **non factum** in the
[local catalog](../../sources/catalog.json). The
[Greek edition](https://www.fourthcentury.com/urkunde-24/) and
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
are cited separately. The second command returns `OPPOSED` because document
325 directly denies creation at Profession §1. If making and creation are
distinguished, these phrases alone would no longer justify that mapping.

Use `tei.parse` on bytes to recover a tuple of validated `catalog.Passage`
records. Compare every field of a fresh full export, then round-trip a
selection in its own order.

```python
from pathlib import Path
from casaubon import catalog, tei

rows = tei.parse(Path("catalog.xml").read_bytes())
assert rows == catalog.load()
pair = tuple(catalog.search(rows, document="325", grant="!created(word)"))
assert [p.id for p in pair] == ["nicaea-son", "nicaea-latin"]
assert tei.parse(tei.render(iter(pair))) == pair
```

`tei.render` preserves input order and requires unique passage IDs within
each selection. Repeating an ID raises `ValueError` naming that ID before
any XML is returned. The two passages above have distinct IDs and share
one bibliography entry for document `325`.

The reader accepts this project's UTF-8 XML 1.0 profile with zero or one
leading byte order mark (BOM). A second BOM is rejected before checking
the optional XML declaration. Namespace prefixes, attribute order and
indentation between elements may vary. Leaf text retains its spaces.
DTDs, comments, processing instructions, extra markup, duplicate IDs and
empty catalogs are rejected.

The reader applies the catalog rules, then compares the entire tree with
a fresh export of the recovered rows. This checks the header, note order,
references, grant locators and document list against the current registry.
Stale mappings can raise `ValueError`. Use local catalog-sized files because
both trees must fit in memory. Valid editorial changes can pass ordinary
inspection.

## Compare a selection with the checked-in catalog

To check the records in a local export against [sources/catalog.json](../../sources/catalog.json),
add `--compare-catalog` to `--inspect`.

```sh
python3.12 -B -m casaubon.tei --inspect catalog.xml --compare-catalog
```

After profile validation, the command looks up each passage by ID and
compares every recovered field exactly, including spaces and grant order.
A nonempty subset in any passage order is fine. On success it prints the
usual inspection output in file order. Unknown IDs and changed fields are
reported by passage on standard error with exit status 2 and no passage
output. Neither input is modified.

For example, hypothetically deleting `non` from `natum non factum` while
keeping the gloss and grants would pass ordinary inspection. Comparison
would flag `nicaea-latin` and `excerpt`. A match establishes agreement with
the current local records only. It cannot establish completeness, verify
the cited edition or justify the editorial reading.

## Reading the profile

The default namespace is `http://www.tei-c.org/ns/1.0`. English is the
default language for the editorial apparatus. The header records the title,
local editorial responsibility, publication status and source description.
Each `text/body/div[@type='passage']` represents one row in catalog order.
Read the following paths relative to that division.

| Path | Meaning |
| --- | --- |
| `@xml:id` | Stable catalog ID, unchanged |
| `p/cit/quote` | Exact transcription as character data, with `xml:lang` set to `grc` or `la` |
| `p/cit/bibl/title`, `edition`, `citedRange`, `ptr/@target` | Work, edition, passage locator and edition URL, all within the citation's `bibl` |
| `p/note[@type='gloss']` | Local English gloss |
| `p/note[@type='reading']` | Local interpretation, including qualifications |
| `@corresp` | Optional fragment link to the mapped document |
| `p/note[@type='grant']` | One per selected direct grant in order. Read the signed formula from `code` and its registry locator from `seg[@type='locator']` |

All three note types point to the header's `#local.editor` via `resp`.
The document for every grant comes from the containing division.
Resolve `#doc.KEY` against `text/back/div/listBibl/bibl`. Each referenced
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

For example, `nicaea-son` and `nicaea-latin` cite different editions in
different languages. Both point to `#doc.325` and carry `!created(word)` at
`Profession §1` in the [local mapping](../../sources/01-nicaea/case.json).
The shared reading treats making as creation. The two citations do not
establish independent formal premises. A leading `!` records signed denial.
The export adds no constructive negations, deductions, verdicts or Agda
certificates. Absence of a grant says nothing about the author's position.

## Read a transcription with ElementTree

```python
import xml.etree.ElementTree as ET

ns = {"t": "http://www.tei-c.org/ns/1.0", "xml": "http://www.w3.org/XML/1998/namespace"}
tree = ET.parse("catalog.xml")
entry = tree.find("./t:text/t:body/t:div[@xml:id='nicaea-son']", ns)
print(entry.findtext("t:p/t:cit/t:quote", namespaces=ns))
```

Read the parsed text without trimming or folding accents. XML escaping
changes the serialized spelling of special characters. The tests parse
the export, compare the fields against every validated row and registry
mapping, check unique IDs and internal references, and exercise escaping,
Unicode and file creation. These are XML well-formedness and local profile
checks only. No external TEI schema or Schematron validation was performed.
The exporter never fetches URLs or verifies editions, translations or readings.
