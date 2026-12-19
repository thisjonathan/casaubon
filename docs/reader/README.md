# Read the historical catalog offline

From the repository root, choose a new filename. Python 3.10 or later suffices.

```sh
python3 -B -m casaubon.reader --output desk.html
python3 -B -m unittest tests.test_reader
```

Open the file with JavaScript enabled. Everything travels in the file, including
the [catalog](../../sources/catalog.json) and the linked grant locators from
the [registry](../../casaubon/registry.py). Edition URLs are copyable text.
Regenerate into a new file after changing the sources. The generator refuses
to replace an existing file.

## Choose two passages

Search for `ομοουσιον` or `ὁμοούσιον`. Both find `nicaea-son`. Lookup ignores
case, accents and final sigma. The display retains the transcription. Search
covers IDs, works, editions, passage locators, transcriptions, glosses and
readings. Language and document filters combine with the search. Choose
**Unlinked** for Tertullian and Vincent.

Tab to the result list, choose an ID and check the work and locator below it.
Activate **Open A** or **Open B** to replace that side. The page moves focus
to the passage. On small screens B follows A. Search again without losing the
pair. No matches disables both open buttons. **Reset desk** restores all
results and the opening Greek and Latin comparison.

Bookmark the address after opening a pair, for example
`desk.html#arius-before,nicaea-before`. Follow either passage's ID link to
open just that passage in A, for example `desk.html#vincent-union`.
Fragments use exact catalog IDs in order. An unknown ID clears the panels
and shows a warning. Filters stay local to the page.

## Read the links critically

The opening pair illustrates one mapping. The [catalog](../../sources/catalog.json)
identifies the Greek profession on the Son in Urkunde 24 and the Latin
rendering in Early Church Texts. Both point to key `325`, Profession §1 in
[case 01](../../sources/01-nicaea/case.json). The local reading takes making
as creation and links the clauses to `!created(word)` and
`sameessence(word,father)`. Counting the rendering as independent evidence
would double-count one mapping.

Compare `arius-before` (Arius, §4 opening clause, Theodoret column) with
`nicaea-before` (325, closing anathemas, second reported proposition).
Reading the latter excerpt alone as an assertion would give the two texts
the same sign. The [local guide](../../sources/01-nicaea/README.md) reads
it as a condemned quotation. The registry links the close of the letter in
Church History I.4 to `priorabsence(word)` and Closing anathemas §2 to
`!priorabsence(word)`. The short quotation omits that framing. The edition
addresses in the cards come from the catalog. No external editions were
consulted to build the desk.

The English gloss and reading are editorial. Only the direct signed grants
linked by that entry appear. A denial is distinct from a constructive proof
of negation. Comparing cards adds no premises and produces no judgment.
See the [atlas](../atlas/README.md) for deductions and the
[Agda guide](../../agda/README.md) for checks on emitted contexts.

## Reproduce the keyboard checks

Start each JSON plan with a fresh copy of the generated page, no fragment,
and focus on the page body. Each step continues from the last. Use the
letters as native select type-ahead keys. The two Greek example buttons
supply the literal queries with an ASCII keyboard. Check for visible focus,
zero horizontal overflow, no script errors and no network requests.
The [unit tests](../../tests/test_reader.py) compare the embedded records
against `catalog.load()` and the registry independently of these browser checks.

At 320 CSS pixels, Greek and 325 leave two passages. Each spelling narrows
them to `nicaea-son`. Inspect the stacked cards, wrapping edition URL and
grants, single-passage link, return to search and reset.

```json
{"width":320,"height":850,"steps":[
  {"keys":[],"contains":["19 passages"],"screenshot":true},
  {"keys":["Tab","Tab","g","Tab","3"],"focus":"document","contains":["2 passages"],"screenshot":true},
  {"keys":["Tab","Tab","Enter"],"focus":"plain","contains":["1 passage"]},
  {"keys":["Tab","Enter"],"focus":"accented","contains":["1 passage"],"screenshot":true},
  {"keys":["Tab","Tab","Enter"],"focus":"A","expect":{"#A a":["#nicaea-son"],"#A code":["!created(word)","sameessence(word,father)"]},"screenshot":true},
  {"keys":["Tab","Enter"],"focus":"A","contains":["No passage selected"]},
  {"keys":["End"],"wait_ms":450,"screenshot":true},
  {"keys":["Tab","Tab","Enter"],"focus":"query"},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"query","contains":["19 passages"],"screenshot":true}
]}
```

At 1280 CSS pixels, check the empty search, reset and the two unlinked
Latin results. Open Vincent alongside the Greek clause. Follow Vincent's
link and check that A now contains Vincent alone.

```json
{"width":1280,"height":1000,"steps":[
  {"keys":[],"expect":{"article a":["#nicaea-son","#nicaea-latin"]},"screenshot":true},
  {"keys":["Tab","z","z","z"],"focus":"query","contains":["No matches"],"screenshot":true},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"query","contains":["19 passages"]},
  {"keys":["Tab","l","Tab","u"],"focus":"document","contains":["2 passages"]},
  {"keys":["Tab","Tab","Tab","Tab","v"],"focus":"matches","contains":["Vincent of Lérins"],"screenshot":true},
  {"keys":["Tab","Tab","Enter"],"focus":"B","expect":{"article a":["#nicaea-son","#vincent-union"]},"contains":["Catalog only"],"screenshot":true},
  {"keys":["Tab","Enter"],"focus":"A","expect":{"article a":["#vincent-union"]},"contains":["No passage selected"],"screenshot":true}
]}
```
