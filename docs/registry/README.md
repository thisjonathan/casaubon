# Check a source collection offline

When does one personal will become a premise in [case 07](../studies/07-wills.md)?
The case names both Constantinople III and Cairo from the outset. Only
Cairo supplies the personal count, and the trial reader B selects Cairo at
[line 13](../../sources/07-wills/dialogue.txt#L13). Neither document has
a transcription in the local catalog.

## What belongs to the case?

A **case** pairs a question with a trial dialogue. The
[registry](../../casaubon/registry.py) reads the question and document
definitions from [case.json](../../sources/07-wills/case.json).
Discovery checks that [dialogue.txt](../../sources/07-wills/dialogue.txt)
exists. Replay reads its moves. The [case README](../../sources/07-wills/README.md)
gives the historical reading behind the choices. Discovery reads neither
that commentary nor the catalog.

A **document** is a selected fragment with a key, a title, a source link
and signed grants grouped by locator. The key belongs to the whole
collection. Case 07 defines `681` once, and [case 11](../../sources/11-counterpositions/dialogue.txt#L9)
can select it again. If every definition in a case counted as a shared
premise, both readers would have Cairo’s answer from the start. The
dialogue instead shares only `681` so that A and B can vary the meaning
of “will” against the same evidence.

A **catalog passage** has its own identifier. The [catalog reader](../../casaubon/catalog.py)
loads [sources/catalog.json](../../sources/catalog.json) separately.
A linked passage names a document key and can cite a subset of its direct
grants. An unlinked passage has `document: null` and no grants.

For example, [chalcedon-natures](../../sources/catalog.json#L156-L174)
transcribes *ἐν δύο φύσεσιν* from the Definition, “Final confession,
four adverbs” (Early Church Texts · Greek text). The local English gloss
begins “Recognized in two natures”. The editor links the numeral to
`count(natures,two)` under [`451`, Definition, final confession](../../sources/05-chalcedon/case.json#L11-L25).
The same grant occurs in [`681`, Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15).
Matching by formula alone would make the Greek of Chalcedon appear to
document the wording of Constantinople III. The key keeps the two
attributions distinct. The external editions were not consulted here.

## Example · One will

In the [local account of the Exposition](../../sources/07-wills/README.md#L5-L14),
the human will follows the divine. The [mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
records agreement (`concord`), a direct denial (`!opposition`) and two
natural wills. “One will” is the trial readers’ English question.

* Before A chooses a sense, **AMBIGUOUS** signals that the question
  still admits two readings.
* A asks about `count(naturalwills,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101)
  derives its denial from two natural wills, giving **OPPOSED**.
* B asks about `count(personalwills,one)`. Neither sign follows in this
  fragment of `681`, so the answer is **OPEN**.
* B keeps the reading and adds `2014`. The [Cairo mapping, §8](../../sources/07-wills/case.json#L34-L39)
  grants one personal will alongside two natural wills. B now gets
  **SUPPORTED** even though the catalog still has no excerpt for either key.

Could one acting subject already imply one personal will? On that
hypothesis, the grant `count(subjects,one)` in `681` would settle B’s
question before Cairo. The rule excludes rival counts of the same
thing. No rule transfers the count from subjects to wills.
The [local summary of Cairo §8, p. 5](../../sources/07-wills/README.md#L7)
attributes the personal will to the acting subject explicitly.

### Reproduction

From the repository root, the first search returns the Greek passage
and the second returns no matching excerpts. The third command replays
the [full dialogue](../../sources/07-wills/dialogue.txt#L2-L17).

```sh
python3.12 -B -m casaubon catalog chalcedon-natures
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
```

For the four responses above, start `python3.12 -B dialogue.py` with no
documents, commitments or readings. Enter lines 2–5, 10–11 and 13–14
of the original dialogue.

```plaintext
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

## Contributor reference

### Discover cases and documents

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

Each call to `discover` returns fresh case and document dictionaries.
The following checks apply to both the checked-in sources and
[draft collections](#look-up-a-draft-case).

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
  nonempty list of occurrences. A signed literal alone records a grant
  whose argumentative role remains unspecified. One claim can occur at
  several locators. An exact duplicate within a passage or a duplicate
  JSON key at any level raises `ValueError`. Input order is preserved.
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

When discovery encounters an invalid literal, such as an empty string
or a lone `!`, it reports the case file, document, locator and zero-based
index within that passage’s list. For example, if document `X` has
`"p": [null, null]`, the first error ends with
`X passage 'p' has invalid literal None at index 0`. Changing the list
to `["union", null]` moves the error to index 1. With `["union", "!fusion"]`,
discovery accepts both grants in order.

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

### When one claim occurs twice

In [Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm)
the council calls Mary Mother of God while discussing two births in
Anathema 2. In Anathema 6 it explains why the title applies. The
[registered reading](../../sources/06-one-nature/case.json) grants the title
in 6 alone. This alternative illustrates the two entries inside
`passages`, omitting the other grants for clarity.

```json
{
  "Anathemas 2–3": [
    {"literal": "theotokos(mary)", "role": "presupposed", "grant": true,
     "speaker": "council", "grammar": "apposition"}
  ],
  "Anathema 6": [
    {"literal": "theotokos(mary)", "role": "argued", "grant": true,
     "speaker": "council", "grammar": "predicate"}
  ]
}
```

An annotated entry requires `literal`, `role` and a Boolean `grant`.
The roles are `asserted`, `presupposed`, `quoted`, `conceded` and
`argued`. The optional speaker and grammatical description are
nonblank strings. Whether an occurrence supplies a premise is a
separate editorial choice. A quotation with `"grant": false` remains
visible in `Document.occurrences` and the annotated `source --json`
report without putting the quoted claim into the speaker’s argument.

`Document.claims` retains the first granting locator for a single
proof and older exports. `grant_locations()` lists every distinct
grant and locator pair. `passage_grants()` groups the grants by
passage. The [proof search](../../casaubon/provenance.py) can use
either occurrence. A passage withdrawal can leave the claim in place,
whereas withdrawing the document’s grant removes both routes.
The [256 selections](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds)
show the cost of keeping only the first or the second occurrence.

### Look up a draft case

Suppose a draft uses the number `07` for a different question. From the
repository root, this offline example creates a temporary collection and
looks up the draft by all four selectors.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from casaubon.registry import discover, get_case

with TemporaryDirectory() as directory:
    root = Path(directory)
    folder = root / "07-x"
    folder.mkdir()
    (folder / "case.json").write_text('{"question":"?","documents":{}}', encoding="utf-8")
    (folder / "dialogue.txt").touch()
    draft, books = discover(root)
    for key in ("07", "7", "07-x", "x"):
        assert get_case(key, cases=draft) is draft["07"]
    print(get_case("07", cases=draft).name, get_case("07").name)
```

The output is `07-x 07-wills`. The keyword-only argument `cases` confines
lookup to the supplied mapping, even when it is empty. A missing selector
raises `ValueError`, as does a selector owned by two different cases in a
combined mapping. Several spellings can still identify the same case.

Without that argument, `get_case` and the CLI use the collection loaded
at import. Looking up a draft neither installs its documents for replay
nor validates their vocabulary. The [source workflow](../../sources/README.md#add-a-case)
explains how to include a draft in the collection.

### Check a source link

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

After JSON decoding, `discover` applies Python’s `str.isprintable()` to
the whole URL, including the path, query and fragment. A literal zero-width
space (U+200B) fails this check even though Python does not count it as
whitespace. Its percent-encoded UTF-8 spelling `%E2%80%8B` survives in a
path because discovery leaves percent escapes intact and every character
in that spelling is printable. A Greek letter followed by a combining
acute accent (U+0301) also passes, and the two code points stay separate.

The same U+200B can appear in a title. Titles still have to be nonblank
and encodable as UTF-8, but the URL printability check does not apply to
them. This draft keeps the title fixed while varying only the path.

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from casaubon.registry import discover

with TemporaryDirectory() as directory:
    root = Path(directory)
    folder = root / "01-draft"
    folder.mkdir()
    (folder / "dialogue.txt").touch()
    title = "A\u200bB"
    draft = {"title": title, "passages": {"p": ["union"]}}
    case = {"question": "?", "documents": {"X": draft}}
    for url in ("https://a/\u200b", "https://a/%E2%80%8B", "https://a/θε\u0301λημα"):
        draft["url"] = url
        (folder / "case.json").write_text(json.dumps(case), encoding="utf-8")
        try:
            _, books = discover(root)
        except ValueError as error:
            assert not url.isprintable() and "must be printable" in str(error)
        else:
            assert url.isprintable()
            assert (books["X"].url, books["X"].title) == (url, title)
```

Only the first URL raises `ValueError`. This offline check does not verify
DNS, site ownership, reachability or the meaning of a path, query or fragment.

### IPv6 links in the source index

The [source index](../index/README.md) preserves the brackets around
an IPv6 address in both document and catalog links. The shortest example
is `[Edition](https://[::])`. In `https://[2001:db8::1]:1/[x]` the second
pair belongs to the path. The index writes
`[Edition](https://[2001:db8::1]:1/%5Bx%5D)` while both source records
keep the original spelling.

### Find where a document is selected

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
[case 07](../../sources/07-wills/case.json). A selection alone establishes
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
definitions. Reuse the snapshot for multiple keys to avoid replaying the
files again.

The lookup decodes each transcript as UTF-8 before replaying it from an
empty session. Even a damaged byte in a comment stops the lookup without
returning a partial mapping. The resulting `ValueError` names the transcript
(for example, `15-second/dialogue.txt`) and includes the codec diagnostic
with its byte position. Its `__cause__` is the original `UnicodeDecodeError`.
Once decoding succeeds, a rejected command raises `ValueError` with the
transcript and line, even if only one code in a list is invalid. An unclosed
supposition also fails the lookup.
