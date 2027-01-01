# Check a source collection offline

The Third Council of Constantinople counts two natural wills in Christ.
In the local account of §8 of the Cairo agreement, we find the same
count and a further claim that Christ has **one personal will**.
If [case 07](../studies/07-wills.md) includes both texts, why does
the question of one personal will remain open when B first asks it?

The two readers, A and B, begin with only the selected clauses from
the council. That lets us compare two meanings of “will” on the
same evidence. When B adds Cairo at
[line 13](../../sources/07-wills/dialogue.txt#L13), we can hold the
meaning fixed and see what a second witness contributes. To tell which
witness answers B, we need to know how the case records §8.

## What belongs to the case?

A **case** pairs a question with a trial dialogue. The
[registry](../../casaubon/registry.py) reads the question and document
definitions from [case.json](../../sources/07-wills/case.json).
The **document** with the key `2014` gives a title, a source link, and
the editor’s reading of two **passages** from the Cairo agreement.
Each passage has an address, or *locator*. The editor lists four claims
under `§8, natural faculties and personal will`. The fourth entry,
`count(personalwills,one)`, records one **occurrence** of the claim
that Christ has one personal will.

Whether an occurrence supplies a premise depends on the editor’s
reading. A writer may quote a claim without endorsing it. Here the
editor reads Cairo as affirming the claim and records it as a **grant**.
The reader who selects `2014` can therefore use the personal count as
a premise along with the other grants from both passages.

The key tells us which document supplies a grant even when a reader
selects it in another case. For instance, case 07 defines the council
document `681` once, and [case 11](../../sources/11-counterpositions/dialogue.txt#L9)
can select it again. To find out who actually selects each document in
case 07, we need the moves in [dialogue.txt](../../sources/07-wills/dialogue.txt).
When the registry discovers cases, it checks only that this file exists.
It reads neither the historical commentary in the
[case README](../../sources/07-wills/README.md) nor the catalog.

The locator tells us where to look in the agreement. To see whether
we have the words of §8 here, we need the catalog. The
[catalog reader](../../casaubon/catalog.py) loads transcribed excerpts
separately from [sources/catalog.json](../../sources/catalog.json).
Each **catalog passage** has its own identifier. A linked excerpt names
a document key and may cite a subset of its direct grants. An unlinked
excerpt has `document: null` and no grants. Neither document in case 07
has a local catalog transcription. We can trace B’s answer to the
editor’s reading of §8, but we cannot check its wording in the catalog.

For comparison, [chalcedon-natures](../../sources/catalog.json#L156-L174)
transcribes *ἐν δύο φύσεσιν* from Chalcedon’s Definition, “Final confession,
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
records agreement (`concord`), a direct denial of opposition
(`!opposition`), and two natural wills. What, then, could the trial
readers mean by “one will”?

Their English question first comes back **AMBIGUOUS**. They might
count the faculties of Christ’s two natures or ask about the will
of the person who acts. A chooses the first reading,
`count(naturalwills,one)`, and gets **OPPOSED**. The council counts
two, so the [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes one.

B asks about `count(personalwills,one)`. If one acting subject implied
one personal will, the council’s `count(subjects,one)` would settle the
question. But the rule excludes rival counts only of the same thing.
No rule transfers the count from subjects to wills. B gets **OPEN**
because neither the personal count nor its denial follows from this
fragment of `681` under these rules.

B keeps the personal reading. At line 13, `B uses 2014` adds Cairo
to B’s evidence alone. Both readers still have the council. The
[local summary of Cairo §8, p. 5](../../sources/07-wills/README.md#L7)
attributes one personal will to the acting subject explicitly.
The dialogue now answers **SUPPORTED** and shows why on the next line.

In `count(personalwills,one) ← 2014 · §8, natural faculties and personal will`,
the claim stands on the left. On the right, the document key and
locator take us back to the fourth entry in the
[Cairo mapping, §8](../../sources/07-wills/case.json#L34-L39).
A needed a rule to exclude one natural will, whereas B can cite a
direct grant of one personal will. When B asks about two natural wills
at line 15, the answer still cites the council. Sharing Cairo from
the start would have hidden what the council alone left open.

### Reproduction

Run these commands from the repository root. The first search returns
the Greek passage under `451`. The second reports `No matching excerpts.`
for case 07. The third command replays the
[full dialogue](../../sources/07-wills/dialogue.txt#L2-L17).
Compare B’s answers at lines 11 and 14 to see how a document with no
catalog excerpt can still supply a premise.

```sh
python3.12 -B -m casaubon catalog chalcedon-natures
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
```

To isolate the four replies to `one will`, start `python3.12 -B dialogue.py`
with no documents, commitments, or readings. Enter lines 2–5, 10–11,
and 13–14 of the original dialogue.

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

The result, `Exposition, natural volitions and action`, locates the
editor’s grant of two natural wills. The denial of one natural will
comes from a rule. See the [two readings](../../sources/07-wills/README.md)
for why that inference leaves the personal count open in `681`.

Each call to `discover` returns fresh case and document dictionaries.
These requirements also apply to [draft collections](#look-up-a-draft-case).

* **Folders.** Supply at least one case. Discovery visits folders in
  name order, ignoring all files and any folder starting with a dot or
  underscore. Each case needs `dialogue.txt` and a UTF-8 `case.json`.
  Name the folder with a unique two-digit number, a hyphen and a slug
  of lowercase ASCII letters or digits, with single internal hyphens
  allowed. Each selector must identify just one case. For example,
  `07`, `7`, `07-wills` and `wills` all select the same case. Reserve
  `all` for replaying the collection.
* **Case.** Give `case.json` exactly two fields, a nonblank string
  `question` and a `documents` object. The latter may be empty, as in
  [an exercise](../../sources/10-premises/case.json). Document keys are
  unique across cases, case-sensitive and made of one or more ASCII
  letters or digits. The dialogue reserves `seven` and `none`.
* **Document.** Supply exactly a nonblank string `title`, an HTTPS
  `url` with a host and a nonempty `passages` object. Each nonblank
  locator names a nonempty list of occurrences. A signed claim written
  as a string (a *literal*) counts as a grant with its role unspecified.
  For other uses, supply an annotated entry as shown below. A claim can
  recur at different locators. An exact duplicate occurrence within a
  passage or a duplicate JSON key at any level raises `ValueError`.
  Discovery preserves input order.
* **Text.** After JSON decoding, the question, title, URL and passage
  locators must each be encodable as UTF-8. For example, the passage entry
  `"\ud800": ["union"]` raises `ValueError` during discovery because the
  surrogate is unpaired. The pair `"\ud800\udc00"` decodes to U+10000.
  Discovery preserves the decoded text without normalizing it, including
  Greek letters with combining accents.
* **Literals.** Write a predicate name alone or follow it with a nonempty
  comma-separated list of names in parentheses. Each name starts with a
  lowercase ASCII letter and continues with lowercase ASCII letters or
  digits. Use no spaces. One optional leading `!` marks a signed denial,
  as in `!opposition`.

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

In Anathema 2 of [Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm)
the council calls Mary Mother of God while discussing two births.
In Anathema 6 it explains why the title applies. The
[registered reading](../../sources/06-one-nature/case.json) of `553`
grants `theotokos(mary)` only in 6, where a reader would look for a
defence of the title.

A reader collecting uses of the title could also count the earlier
passage, where the council takes it for granted. Here are both entries
inside `passages` on that reading, omitting the other grants.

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
Choose `asserted`, `presupposed`, `quoted`, `conceded` or `argued` for
`role`. The only optional fields, `speaker` and `grammar`, take nonblank
strings encodable as UTF-8.

**Role and endorsement are separate decisions.** Both occurrences
above have `"grant": true` despite their different roles. A council
might also quote an opponent in order to reject a claim. With
`"role": "quoted"` and `"grant": false`, the occurrence remains visible
in `Document.occurrences` and the annotated `source --json` report.
It supplies neither the claim nor its denial. The editor must grant
the denial separately to make it a premise.

For a single proof and older exports, `Document.claims` keeps the
first granting locator. In the alternative above that would be
`Anathemas 2–3`, hiding the passage that explains the title.
`grant_locations()` lists every distinct grant and locator pair,
while `passage_grants()` groups grants by passage.

The [proof search](../../casaubon/provenance.py) can use either occurrence.
Withdrawing one passage leaves the other available, while withdrawing
the document’s grant removes both direct routes.

Consider one of the [256 selections](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds)
of passages from Gregory of Nazianzus and the council. We have Gregory’s
use of the title and Anathemas 2–3, but lack Anathema 6. Only by counting
the earlier use can we cite both witnesses directly for the title.
With both documents complete, either reading gives the same answers.

### Look up a draft case

This draft reuses `07` for a different question. From the repository
root, look it up by all four selectors in a temporary collection.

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

The output is `07-x 07-wills`. The keyword-only argument `cases` limits
lookup to the supplied mapping, even an empty one. Several spellings
can identify one case, but a missing selector or one with two owners
in a combined mapping raises `ValueError`.

By default, `get_case` and the CLI use the collection loaded at import.
Draft lookup neither installs documents for replay nor validates their
vocabulary. See the [source workflow](../../sources/README.md#add-a-case)
to include a draft in the collection.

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
