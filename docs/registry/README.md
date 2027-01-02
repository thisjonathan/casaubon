# Check a source collection offline

In [case 07](../studies/07-wills.md), two readers ask whether Christ
has one will. A counts two natural faculties of willing, one for
each of Christ’s natures. B asks how many wills to attribute to the
person who exercises both faculties. For **one personal will** in
Christ, B cites §8 of the Cairo agreement. Yet a search of Casaubon’s
catalog turns up no words from the agreement. What can we verify
about B’s citation without a transcription?

We can trace B’s citation to the editor’s reading of §8. To see
whether B needed Cairo, we can hold the sense of “will” fixed and
vary the evidence. Both readers begin with passages from the Third
Council of Constantinople. B asks the same question before and after
adding Cairo at [line 13](../../sources/07-wills/dialogue.txt#L13).

## What belongs to the case?

A **case** pairs a question with a trial dialogue. In case 07 the
question is whether one personal will can coexist with two natural
wills. The [registry](../../casaubon/registry.py) reads the question
and the definitions of both documents from
[case.json](../../sources/07-wills/case.json).

The **document** with the key `2014` gives the title and source
link for the Cairo agreement and records the editor’s reading of two
**passages**. Each passage has an address, or *locator*. Under
`§8, natural faculties and personal will` the editor lists four claims.
The fourth entry, `count(personalwills,one)`, records one **occurrence**
of the claim that Christ has one personal will.

A writer may quote a claim without endorsing it. Whether an
occurrence supplies a premise therefore depends on the editor’s
reading. Here the editor reads §8 as affirming the claim and records
it as a **grant**. Selecting `2014` gives B this premise along with
the other grants from both passages.

The dialogue determines who can draw on those grants. A speaker can
even select a document defined in another case. For example,
[a speaker in case 11](../../sources/11-counterpositions/dialogue.txt#L9)
selects the council document `681` defined in case 07. To find out
which documents A and B select, we need their
[dialogue moves](../../sources/07-wills/dialogue.txt). During discovery
the registry checks only that the transcript exists. It reads neither the
[historical commentary](../../sources/07-wills/README.md) nor the catalog.

The locator tells us where to look for the words of §8, but neither
document in case 07 has a local catalog transcription. When we do
have an excerpt, how can we tell which document it belongs to?

The [catalog reader](../../casaubon/catalog.py) loads transcribed excerpts
separately from [sources/catalog.json](../../sources/catalog.json).
Each **catalog passage** has its own identifier. A linked excerpt names
a document key and may cite a subset of that document’s direct grants.
An unlinked excerpt has `document: null` and no grants.

The key matters when two councils agree on a count. For example,
[chalcedon-natures](../../sources/catalog.json#L156-L174)
transcribes *ἐν δύο φύσεσιν* from Chalcedon’s Definition, “Final confession,
four adverbs” (Early Church Texts · Greek text). The local English gloss
begins “Recognized in two natures”. The editor links the numeral to
`count(natures,two)` under [`451`, Definition, final confession](../../sources/05-chalcedon/case.json#L11-L25).
The same grant occurs in [`681`, Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15).
Matching by formula alone would make the Greek of Chalcedon appear to
document the wording of Constantinople III. The key keeps the two
attributions distinct. The external editions were not consulted here.

## Example · One will

What can A and B establish about Christ’s will while they share
only the council document `681`? In the
[local account of the Exposition](../../sources/07-wills/README.md#L5-L14),
Christ’s human will follows his divine will. The
[editor’s mapping](../../sources/07-wills/case.json#L16-L21) records
two natural wills, their agreement (`concord`), and a direct denial
that they oppose each other (`!opposition`).

A’s “one will” is **AMBIGUOUS** until A specifies what to count.
Counting the faculties of Christ’s two natures, A gets **OPPOSED**
for `count(naturalwills,one)`. Unlike `!opposition`, this denial
requires an inference. The [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes one natural will given the council’s count of two.

B asks about the person who exercises both faculties. If one acting
subject whose wills agree must have one personal will, the council’s
`count(subjects,one)` together with `concord` would settle the question.
But the exact count rule excludes rival counts only of the same
thing. No rule transfers the count from subjects to wills. At line 11
B gets **OPEN** because neither `count(personalwills,one)` nor its
denial follows from this fragment of `681` under these rules.

The [local summary of Cairo §8, p. 5](../../sources/07-wills/README.md#L7)
explicitly attributes one personal will to the acting subject.
With `B uses 2014`, B alone adds Cairo to the shared council evidence.
B repeats the personal question at line 14 and gets **SUPPORTED**.
The replies differ, but A’s grounds for denying one natural will
leave room for the one personal will B finds in Cairo.

In B’s citation,
`count(personalwills,one) ← 2014 · §8, natural faculties and personal will`,
the claim stands on the left. On the right, the document key and
locator take us back to the fourth entry in the
[Cairo mapping, §8](../../sources/07-wills/case.json#L34-L39).
B can cite that grant directly. Sharing Cairo from the start would
have hidden what the council alone left open.

Why, then, does the reply at line 15 cite only the council for
two natural wills when the second entry in §8 grants that count too?
The dialogue keeps one proof of each claim or denial it establishes.
Here it finds the same grant in both documents and records the first,
from `681`.

### Reproduction

The first two commands show which words we can consult locally.
The search for Chalcedon returns the Greek passage under `451`.
The search for case 07 returns `No matching excerpts.` The third
command replays the [full dialogue](../../sources/07-wills/dialogue.txt#L2-L17)
so we can compare the citations at lines 14 and 15. Run all three
from the repository root.

```sh
python3.12 -B -m casaubon catalog chalcedon-natures
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
```

For just the four replies to `one will`, enter lines 2–5, 10–11,
and 13–14 in an empty `python3.12 -B dialogue.py` session
(no documents, commitments, or readings).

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

Which passage gives the council’s count of two natural wills?
This example looks up [case 07](../../sources/07-wills/case.json)
by number and by name, checks which documents it defines, and prints
the locator for the council’s direct grant. Run it from the repository
root with Python 3.10 or newer.

```python
from casaubon.registry import SOURCES, discover, get_case

cases, books = discover(SOURCES)
assert cases["07"].books == ("681", "2014")
assert get_case("wills") == cases["07"]
print(books["681"].claims["count(naturalwills,two)"])
```

The result, `Exposition, natural volitions and action`, locates the
editor’s grant of two natural wills. The [case notes](../../sources/07-wills/README.md)
distinguish this count from the personal count in Cairo.

Each call to `discover` returns fresh case and document dictionaries.
Before returning them, it checks the following requirements for both
the registered cases and [draft collections](#look-up-a-draft-case).

* **Folders.** Supply at least one case. Discovery visits folders in
  name order, ignoring all files and any folder starting with a dot or
  underscore. Each case needs `dialogue.txt` and a UTF-8 `case.json`.
  Name the folder with a unique two-digit number, a hyphen, and a slug
  of lowercase ASCII letters or digits, with single internal hyphens
  allowed. Each selector must identify just one case. For example,
  `07`, `7`, `07-wills`, and `wills` all select the same case. Reserve
  `all` for replaying the collection.
* **Case.** Give `case.json` exactly two fields, a nonblank string
  `question` and a `documents` object. The latter may be empty, as in
  [an exercise](../../sources/10-premises/case.json). Document keys are
  unique across cases, case-sensitive, and made of one or more ASCII
  letters or digits. The dialogue reserves `seven` and `none`.
* **Document.** Supply exactly three fields, a nonblank string
  `title`, an HTTPS `url` with a host, and a nonempty `passages` object.
  Each locator must be nonblank and name a nonempty list of
  occurrences. A signed claim written as a string (a *literal*) counts
  as a grant with its role unspecified.
  For other uses, supply an annotated entry as shown below. A claim can
  recur at different locators. An exact duplicate occurrence within a
  passage or a duplicate JSON key at any level raises `ValueError`.
  Discovery preserves input order.
* **Text.** After JSON decoding, the question, title, URL, and passage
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
or a lone `!`, it reports the case file, document, locator, and zero-based
index within that passage’s list. For example, if document `X` has
`"p": [null, null]`, the first error ends with
`X passage 'p' has invalid literal None at index 0`. Changing the list
to `["union", null]` moves the error to index 1. With `["union", "!fusion"]`,
discovery accepts both grants in order.

A well-formed literal can still give a predicate the wrong kind of
argument. For example, the hypothetical `mind(icon)` passes the spelling
check. In the loaded corpus, `dialogue.validate()` checks vocabulary,
arity, and sorts. It would reject `icon` as an argument of `mind`.

Discovery checks structure only. It does not fetch URLs, verify editions,
read dialogue moves, or decide whether a mapping is justified. From the
repository root, run the first command to replay the collection and
the second to compare both generated Agda files with what the current
inputs would produce.

```sh
python3 -m casaubon run all --quiet
python3 -m casaubon check
```

The comparison does not type-check proofs. See the
[Agda guide](../../agda/README.md#what-the-check-establishes) for that step.

### When one claim occurs twice

Where does Constantinople II call Mary Mother of God, and where
does it defend that title? In the local account of
[Constantinople II](https://www.papalencyclicals.net/councils/ecum05.htm),
the council uses the title in Anathema 2 while discussing two births.
In Anathema 6 it explains why the title applies. The
[registered reading](../../sources/06-one-nature/case.json) of `553`
grants `theotokos(mary)` only in 6, where a reader would look for a
defence of the title.

A reader collecting uses of the title could also count the earlier
passage, where the council takes it for granted. We can record both
uses and still distinguish what the council presupposes from what
it argues for. Here are the two entries inside `passages` on that
reading, omitting the other grants.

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

An annotated entry requires `literal`, `role`, and a Boolean `grant`.
Choose `asserted`, `presupposed`, `quoted`, `conceded`, or `argued` for
`role`. The only optional fields, `speaker` and `grammar`, take nonblank
strings encodable as UTF-8.

**Role and endorsement are separate decisions.** Both occurrences
above have `"grant": true` despite their different roles. A council
might also quote an opponent in order to reject a claim. With
`"role": "quoted"` and `"grant": false`, the occurrence remains visible
in `Document.occurrences` and the annotated `source --json` report.
It supplies neither the claim nor its denial. The editor must grant
the denial separately to make it a premise.

Which passage will a reader see in a citation? For a single proof
and older exports, `Document.claims` keeps the first locator at which
the editor grants the claim. In the alternative above that would be
`Anathemas 2–3`, hiding the passage that explains the title.
`grant_locations()` lists every distinct grant and locator pair,
while `passage_grants()` groups grants by passage.

The [proof search](../../casaubon/provenance.py) can use either occurrence.
Withdrawing one passage leaves the other available, while withdrawing
the document’s grant removes both direct routes.

A second passage can also change which witnesses we can cite
together. In one of the [256 selections](../research/catalog-sufficiency.md#what-can-gregory-and-the-council-prove-on-the-same-grounds)
of passages from Gregory of Nazianzus and the council, we have Gregory’s
use of the title and Anathemas 2–3, but lack Anathema 6. Gregory alone
then supplies a direct grant on the registered reading. Only by counting
the earlier use can we cite both witnesses directly for the title.
With both documents complete, Anathema 6 supplies the council’s grant
on either reading, so the answers stay the same.

### Look up a draft case

A draft can reuse `07` for a different question. How do we know
which case a lookup will return? This example tries all four selectors
in a temporary collection, then looks up `07` with and without that
collection. Run it from the repository root.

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

Does the registry preserve the spelling of a source link? This
example compares the stored link for [681](../../sources/07-wills/case.json)
with the URL decoded from the case file. Run it from the repository root.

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
raises `ValueError` with the case file, document key, and field. Discovery
keeps the spelling of accepted links, including case, explicit ports, and
Unicode path text. For example, the hypothetical
`HTTPS://ExAmPle.org:443/θέλημα` stays exactly as written. A browser may
display the host in lowercase and omit the default port.

* Use HTTPS with a host and an optional port of one to five ASCII digits
  valued 1–65535. Omit credentials and percent escapes from the authority.
  Whitespace, backslashes, and control characters (U+0000–001F and
  U+007F–009F) are forbidden throughout the URL.
* Write DNS names in ASCII, up to 253 characters. Each dot-separated label
  has 1–63 letters, digits, or internal hyphens. Omit the trailing dot.
  Raw Unicode hosts, including `xn--bß.example` and hosts containing
  U+115F, fail before case conversion. For `xn--` labels such as
  `xn--bcher-kva`, the standard library IDNA round trip must succeed.
  The decoded label may add only lowercase Latin-1 letters à–ö and ø–ÿ
  to the ASCII repertoire. This conservative subset excludes many valid
  international names and avoids relying on browser Unicode mappings.
* For an IP address, use canonical dotted decimal IPv4 or bracketed
  IPv6 without a zone. A final decimal or hexadecimal label (including
  bare `0x`) triggers the IPv4 check because browsers can interpret such
  names as addresses. For example, `127.1` and `0177.0.0.1` fail.

After JSON decoding, `discover` applies Python’s `str.isprintable()` to
the whole URL, including the path, query, and fragment. A literal zero-width
space (U+200B) fails this check even though Python does not count it as
whitespace. Its percent-encoded UTF-8 spelling `%E2%80%8B` survives in a
path because discovery leaves percent escapes intact and every character
in that spelling is printable. A Greek letter followed by a combining
acute accent (U+0301) also passes, and the two code points stay separate.

The same U+200B can appear in a title. Titles still have to be nonblank
and encodable as UTF-8, but the URL printability check does not apply to
them. In this draft we keep the title fixed and vary only the path
to see which spellings survive discovery.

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
DNS, site ownership, reachability, or the meaning of a path, query, or
fragment.

### IPv6 links in the source index

A link can look different in the [source index](../index/README.md)
even when the registry preserves its spelling. For an IPv6 address,
the index keeps the brackets around the host in both document and
catalog links. The shortest example is `[Edition](https://[::])`.
In `https://[2001:db8::1]:1/[x]` the second pair belongs to the path.
The index writes `[Edition](https://[2001:db8::1]:1/%5Bx%5D)` while
both source records keep the original spelling.

### Find where a document is selected

Who else uses the council document defined in case 07? The first
line of output identifies the case that defines `681`. Each subsequent
line records an explicit selection in the
[dialogue language](../dialogues/README.md), giving the case, line
number, speaker or shared selection, and selector. Run the example
from the repository root.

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

Each call to `document_references()` returns a read-only snapshot
with an entry for every loaded document code. A document that no one
selects, such as `Cyril12`, has an empty tuple. Each tuple lists frozen
records in case order (by default, discovery order), then by one-based
line number and token order. Blank lines and comments count toward
line numbers. A shared `use` has `speaker=None`. A personal `uses`
keeps the speaker’s spelling.

The snapshot records what the speakers selected, even if a selection
added no new grants. A hypothetical `use seven 681` adds a record with
`selector="seven"` under each of 325, 381, 431, 451, 553, 681, and 787,
then a second record under 681 with `selector="681"`. Both records
remain even though the session counts the grants only once. Earlier
records survive when a speaker clears a selection with `none`, replaces
a list, or leaves a supposition. Restoring a selection and asking a
pooled question add no selections.

To restrict the scan, pass an iterable of `Case` objects. In the
example, restricting the scan to case 11 leaves only Third’s selection
of `681`. You can also pass draft cases to try their transcripts
against the loaded `DOCS`. This does not install draft document
definitions. Reuse the snapshot for multiple keys to avoid replaying
the files.

The lookup decodes each transcript as UTF-8 before replaying it from an
empty session. Even a damaged byte in a comment stops the lookup without
returning a partial mapping. The resulting `ValueError` names the transcript
(for example, `15-second/dialogue.txt`) and includes the codec diagnostic
with its byte position. Its `__cause__` is the original `UnicodeDecodeError`.
Once decoding succeeds, a rejected command raises `ValueError` with the
transcript and line, even if only one code in a list is invalid. An unclosed
supposition also fails the lookup.
