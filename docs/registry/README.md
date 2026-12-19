# Check a source collection offline

From the repository root, inspect the direct grants in
[case 07](../../sources/07-wills/case.json) with Python 3.10 or newer.

```python
from casaubon.registry import SOURCES, discover, get_case

cases, books = discover(SOURCES)
assert cases["07"].books == ("681", "2014")
assert get_case("wills") == cases["07"]
print(books["681"].claims["count(naturalwills,two)"])
```

The result is `Exposition, natural volitions and action`. The locator comes
from the local editorial mapping. The rule excluding one natural will is a
separate inference. See the [two readings](../../sources/07-wills/README.md)
for why a question about one *personal* will stays open in the selected
681 fragment until B adds 2014.

To check a draft, pass a `pathlib.Path` to the directory containing the case
folders to `discover`. It returns fresh case and document dictionaries.
`get_case` and the CLI still use the checked-in collection loaded at import.
Follow the [source workflow](../../sources/README.md#add-a-case) to include a draft.

* Discovery visits case folders in name order, ignoring files and folders
  starting with a dot or underscore. Include `dialogue.txt` and UTF-8
  `case.json` in each case. Use a unique two-digit number and lowercase
  alphanumeric slug with optional internal hyphens. Each selector must
  identify just one case. For example, `07`, `7`, `07-wills` and `wills`
  all select the same case. Reserve `all` for replaying the collection.
* Supply exactly a nonblank string `question` and a `documents` object.
  An empty object is valid for [an exercise](../../sources/10-premises/case.json).
  Document keys are unique across cases, case-sensitive and ASCII
  alphanumeric. The dialogue reserves `seven` and `none`.
* Each document has exactly a nonblank string `title`, an HTTPS `url` with
  a host, and a nonempty `passages` object. Give each nonblank locator a
  nonempty list of signed literals. Duplicate JSON keys at any level and
  repeated signed literals within a document raise `ValueError`. Different
  documents may share grants. Input order within a case is preserved.
* After JSON escapes are decoded, the question, title, URL and passage
  locators must each be encodable as UTF-8. For example, the passage entry
  `"\ud800": ["union"]` raises `ValueError` during discovery because the
  surrogate is unpaired. The pair `"\ud800\udc00"` decodes to U+10000.
  Discovery preserves the decoded text without normalizing it, including
  Greek letters with combining accents.
* Write a predicate alone or with a nonempty comma-separated list of
  names in parentheses. Names start with a lowercase ASCII letter and
  continue with lowercase ASCII letters or digits. Use no spaces. One
  optional leading `!` marks a signed denial, as in `!opposition`.
  An empty string or a lone `!` reports the case file, document and locator.

Discovery checks structure only. It does not fetch URLs, verify editions,
read dialogue moves or decide whether a mapping is justified. For example,
the hypothetical `mind(icon)` passes the spelling check. In the loaded
corpus, `dialogue.validate()` checks vocabulary, arity and sorts and would
reject that argument. Run the following from the root to replay the
collection and compare both generated Agda files with current inputs.

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
```

The comparison does not type-check proofs. See the
[Agda guide](../../agda/README.md#what-the-check-establishes) for that step.

## Check a source link

Run this from the repository root to compare the stored link with the
decoded JSON for [681](../../sources/07-wills/case.json).

```python
import json
from casaubon.registry import SOURCES, discover

cases, books = discover(SOURCES)
path = cases["07"].folder / "case.json"
record = json.loads(path.read_text(encoding="utf-8"))["documents"]["681"]
assert books["681"].url == record["url"]
print(books["681"].url)
```

For a draft, pass its collection directory to `discover`. A rejected link
raises `ValueError` with the case file, document key and field. Discovery
keeps the spelling of accepted links, including case, explicit ports and
Unicode path text. For example, the hypothetical
`HTTPS://ExAmPle.org:443/θέλημα` stays exactly as written. A browser may
display the host in lowercase and omit the default port.

* Use HTTPS with a host and an optional port of one to five ASCII digits
  valued 1–65535. Omit credentials and percent escapes from the authority.
  Whitespace, backslashes and control characters (U+0000–001F and
  U+007F–009F) are forbidden throughout the URL.
* Write DNS names in ASCII, up to 253 characters. Each dot-separated label
  has 1–63 letters, digits or internal hyphens. Omit the trailing dot.
  Raw Unicode hosts, including `xn--bß.example` and hosts containing
  U+115F, fail before case conversion. For `xn--` labels such as
  `xn--bcher-kva`, the standard library IDNA round trip must succeed.
  The decoded label may add only lowercase Latin-1 letters à–ö and ø–ÿ
  to the ASCII repertoire. This conservative subset excludes many valid
  international names and avoids relying on browser Unicode mappings.
* Use canonical dotted decimal IPv4 or bracketed IPv6 without a zone.
  A final decimal or hexadecimal label (including bare `0x`) triggers
  the IPv4 check because browsers can interpret such names as addresses.
  For example, `127.1` and `0177.0.0.1` fail.

This offline check leaves titles untouched. It does not verify DNS, site
ownership, reachability or the meaning of a path, query or fragment.

## Find where a document is selected

From the repository root, compare the defining case with each explicit
selection in the [dialogue language](../dialogues/README.md).

```python
from casaubon.registry import DOCS, document_references, get_case

refs = document_references()
print(DOCS["681"].case)
for ref in refs["681"]:
    print(ref.case, ref.line, ref.speaker or "shared", ref.selector)
assert refs["Cyril12"] == ()
assert document_references([get_case("11")])["681"] == refs["681"][1:]
```

```text
07-wills
07-wills 2 shared 681
11-counterpositions 9 Third 681
```

[Case 07](../../sources/07-wills/dialogue.txt#L2) selects 681 for everyone.
[Case 11](../../sources/11-counterpositions/dialogue.txt#L9) reuses it for
the speaker Third in a hypothetical exercise. The definition stays in
[case 07](../../sources/07-wills/case.json). A selection alone tells you
neither which grants a proof used nor what a historical speaker believed.

Each call returns a read-only snapshot keyed by every loaded document code.
The tuples contain frozen records in case order (by default, discovery
order), then one-based line and token order. Blank lines and comments count
toward line numbers. A shared `use` has `speaker=None`. A personal `uses`
keeps the speaker's spelling. A hypothetical `use seven 681` adds a record
with `selector="seven"` under each of 325, 381, 431, 451, 553, 681 and 787,
then a second record under 681 with `selector="681"`. Repetition preserves
the written history even though the session deduplicates grants. Clearing
with `none`, replacing a list or leaving a supposition keeps earlier records.
Restoration and pooled questions add no selections.

Pass an iterable of `Case` objects to restrict the scan or try draft
transcripts against the loaded `DOCS`. This does not install draft document
definitions. Each selected file is replayed from an empty session. A rejected
command raises `ValueError` with the transcript and line, even if only one
code in a list is invalid. An unclosed supposition also fails the lookup.
Reuse the snapshot for multiple keys to avoid replaying the files again.
