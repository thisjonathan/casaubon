<a id="read-the-historical-catalog-offline"></a>

# Who says οὐκ ἦν?

**Arius affirms what Nicaea quotes to condemn.** The words οὐκ ἦν,
“he was not” in the catalog’s English gloss, end both Greek excerpts.
In his letter to Eusebius of Nicomedia, Arius speaks for himself.
In the creed’s closing anathemas the voice belongs to someone whose
teaching the council rejects.

The [Nicaea study](../studies/01-nicaea.md) puts the two passages side by
side. Did the Son lack existence before he was begotten? In the typed
question `priorabsence(word)`, `word` names the Son and the predicate
already includes the absence. The positive sign records Arius’s assent.

| Passage and catalog locator | Direct grant | Answer to `priorabsence(word)` |
| --- | --- | --- |
| [arius-before](../../sources/catalog.json#L18) · §4, opening clause | `priorabsence(word)` | `SUPPORTED` |
| [nicaea-before](../../sources/catalog.json#L65) · Closing anathemas, second reported proposition | `!priorabsence(word)` | `OPPOSED` |

One offline check from the repository root finds both occurrences and
asks the same question of each excerpt and its document.

```sh
python3.12 -B -m casaubon catalog --case 01 --phrase 'οὐκ ἦν' --with-mapping --question 'priorabsence(word)'
```

The two adjacent words yield two hits within the default limit of 100.
Each document gives the same answer as its excerpt even after the
rules have been applied. The [reading desk](#the-offline-desk) shows the signed grants
side by side at `desk.html#arius-before,nicaea-before`.

<a id="read-the-links-critically"></a>

## Where does the denial come from?

In [Arius’s letter](../studies/01-nicaea.md#read-the-letter-in-two-steps)
(Urkunde 1, Theodoret column), “begotten” is the first of several
alternatives. The editorial reading selects that one. The
[case mapping](../../sources/01-nicaea/case.json#L19-L28) locates the
grant under `Arius`, Church History I.4, close of letter. Arius also places the Son
before the ages. That grant alone leaves the question of prior absence
open in this fragment.

The [Nicene quotation](../studies/01-nicaea.md#read-the-quoted-proposition-in-its-frame)
(Urkunde 24) reads πρὶν γεννηθῆναι οὐκ ἦν. Taken as the council’s own
assertion, it would agree with Arius. A mere report would leave the
question `OPEN` on this excerpt alone. The [source notes](../../sources/01-nicaea/README.md)
supply the missing frame. The council excludes the claim, so
[`325`, Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
supplies the denial directly. The shared ending cannot establish a
verbatim quotation of the letter.

In the [dialogue](../../sources/01-nicaea/dialogue.txt), Reader accepts
`Arius` and Defender accepts `325`. Pooling their premises yields `BOTH`.
Comparing cards keeps the premises separate. The [atlas](../atlas/README.md)
traces deductions. The [Agda guide](../../agda/README.md#what-the-check-establishes)
explains why a signed denial and a constructive proof that the affirmation
cannot be derived in an emitted context are separate claims.

## The offline desk

The generated file opens offline in a browser with JavaScript enabled. These commands use
Python 3.10 or later from the repository root.

```sh
python3 -B -m casaubon.reader --output desk.html
python3 -B -m unittest tests.test_reader tests.test_reader_notes tests.test_reader_compare
```

Each new HTML file carries a snapshot of the [catalog](../../sources/catalog.json)
and grant locators from the [registry](../../casaubon/registry.py).
Edition addresses are copyable text. No external editions were consulted.

The generator writes a temporary copy in the output directory. It creates
`desk.html` with a hard link only after the stream reports writing every
character and closes successfully. A `short write` diagnostic gives the
number of characters written and the number expected, even if closing
subsequently fails. On a write or close error, the command names the
requested path, exits with status 2 and removes its temporary copy
without publishing a partial desk.
After fixing the cause, run the same command again with the same name.
For example, if the disk filled up, free some space first.

If another writer has taken the name, the generator leaves that file
untouched. Choose a new name for a revised catalog and a filesystem that
supports hard links.

The opening cards show the Greek profession in Urkunde 24 and the Latin
rendering in Early Church Texts. Both point to `325`, Profession §1.
Reading making as creation gives `!created(word)`. The substance clause
gives `sameessence(word,father)`. Counting the two languages as independent
witnesses would count one mapping twice.

### Choose two passages

Both `ομοουσιον` and `ὁμοούσιον` find `nicaea-son`. Lookup ignores case,
accents and final sigma while the cards retain the transcription.
Search covers IDs, works, editions, passage locators, transcriptions,
glosses and readings. With the search empty, **Latin** and **Unlinked**
isolate `john-word-la` (John 1:1, final clause) and
`john-flesh-la` (John 1:14, opening clause). The document keys for
Tertullian and Vincent are **Tert25** and **Vincent14**.

Tab to the result list. The preview gives the selected work and locator.
**Open A** or **Open B** replaces that card and moves focus to it. On
small screens B follows A. Further searches keep both cards in place.
With no matches both buttons are disabled. **Reset desk** restores all results
and the opening pair.

A bookmark preserves the exact catalog IDs in order. Each card’s ID link
opens that passage alone in A, as in `desk.html#vincent-union`. An unknown
ID clears the panels and shows a warning. Filters stay local to the page.

### Find a direct signed grant

From a fresh desk, Tab past the Greek examples to **Direct signed grant**.
Type `pri` to select `priorabsence(word)`. The only result is `arius-before`.
Tab twice and press Enter to open A. Shift+Tab four times back to the grant
and type `!p` to select `!priorabsence(word)`. Only `nicaea-before` remains.
Tab three times and press Enter to open B. Compare the two signs below B.

Use **Back to search** and choose `suffered(word,human)` in the grant list.
The results are `cyril-cross` and `gregory-passion`. The open pair stays put.
Leo's `leo-cross` links crucifixion directly and needs a rule for suffering.
Gregory's [catalog note](../../sources/catalog.json) distinguishes the
excerpt's capacity to suffer from the event attributed in the local mapping.

Each linked formula appears once in the list. The filter matches one
exact sign and formula, excluding inferences and unlinked passages.
All active filters apply together. With the suffering grant selected,
**Greek**, **Gregory101** and `passion` isolate `gregory-passion`.
Changing the language to **Latin** leaves no matches. **All** under
**Direct signed grant** clears just that filter. **Reset desk** clears
all filters and restores the opening pair.

### Compare direct grants

With both cards open, **Compare direct grants** appears below B. Each
address selects a different pair in the same file.

| Address | Expected comparison |
| --- | --- |
| `desk.html#nicaea-son,nicaea-latin` | Two shared grants, including the denial `!created(word)`. Both sides cite [325] Profession §1. |
| `desk.html#arius-before,nicaea-before` | Opposite signs for `priorabsence(word)`. The letter affirms the claim condemned in the anathemas. |
| `desk.html#cyril-cross,leo-cross` | Both link `crucified(word,human)`. Only A links `suffered(word,human)` directly, even though Leo's document can derive it. |
| `desk.html#nicaea-son,john-flesh-la` | B has no linked grants. The two grants on A appear under **A only**. |

**Shared grants** requires the same formula including its sign. **Opposite
signs** pairs the exact same predicate and arguments with and without a
leading `!`. Each side cites its document key and grant locator. **A only**
and **B only** list grants for which the other excerpt links neither sign.
An omission says nothing about the author's position. A single open card
clears the comparison.

Python compares every ordered pair in catalog order without truncation.
The page stores one layout number per pair and reuses lists of grant
positions. The table grows quadratically with the number of passages.
It excludes other grants of the same document and all inferred consequences.
See [the dialogue guide](../dialogues/README.md) for comparison after closure.
The display supplies no judgment or Agda certificate.

### Keep a personal reading list

1. From the opening pair, Tab past **Back to search** to **Add or edit A**
   for `nicaea-son`. Press Enter, type `Compare ὁμοούσιον with the Latin.`,
   then Tab to **Save to list** and press Enter. Add B with a blank note
   to bookmark `nicaea-latin`. These IDs keep separate notes even though
   they share document 325.
2. Use **Open in A** to revisit a saved passage while keeping B. **Edit**
   updates the entry in place. Clear the text and save to keep just the
   bookmark. **Cancel** discards the draft. **Delete** immediately removes
   the entry and note. Changing cards leaves an open editor bound to its
   original ID. Finish or cancel the edit to use other list controls.
3. **Export JSON** downloads `casaubon-reading-list.json`. Export before
   closing or reloading the tab. **Reset desk** keeps the list in the open
   page. There is no automatic storage, sync or encryption. Personal text
   never changes the catalog, search, grants or judgments.
4. On another desk, choose the file and activate **Import and replace list**.
   Export a backup first. A valid file replaces all entries in file order.
   An error leaves the list intact.

Save this example as UTF-8 `example.json` and import it against the current
[catalog](../../sources/catalog.json).

```json
["casaubon-reading-list",1,[
  ["nicaea-son","0421763756b9a18d952b11548be5f81dd991afae61b380d3faab0738af73ef3b","Compare ὁμοούσιον with the Latin."]
]]
```

The outer array contains the format name, version and records. The version
must be the JSON integer token `1`. Whitespace around it is allowed. Decimal,
exponent and quoted forms are rejected, even if a browser would round the
number to 1. For example, importing `["casaubon-reading-list",1.0000000000000001,[]]`
keeps the existing list. Importing `["casaubon-reading-list",1,[]]` clears it.

Each record holds the exact passage ID, a SHA-256 fingerprint and a plain text
note. The fingerprint covers the embedded passage and its mapping, encoded as
UTF-8 JSON with sorted keys, compact separators and unescaped Unicode.
It detects changes such as a revised gloss or grant locator. It cannot
authenticate files. Review changed passages before manually transferring
notes to a newer desk.

Files are limited to 1 MiB. Notes allow 4000 UTF-16 code units each (some
characters take two), LF line breaks and no unpaired surrogates. The page
displays markup literally. Try duplicating the record inside the list or
changing the ID to `missing`. Both imports should fail without replacing
your notes. Invalid UTF-8, malformed records and changed fingerprints also
fail. The browser must permit local downloads and file selection.

## Reproduce the keyboard checks

Start each JSON plan with a fresh copy of the generated page, no fragment,
and focus on the page body. Each step continues from the last. Use the
letters as native select type-ahead keys. The **Expand
Greek iota subscripts** checkbox comes just after **Reset desk**.
Leave it unchecked for both plans. The two Greek example buttons supply
the literal queries with an ASCII keyboard. Check for visible focus,
zero horizontal overflow, no script errors and no network requests.
The [unit tests](../../tests/test_reader.py) compare the embedded records
against `catalog.load()` and the registry independently of these browser checks.
The [comparison test](../../tests/test_reader_compare.py) expands the embedded
layouts for every ordered pair and checks signs, order and both citations.
It does not run JavaScript. To check rendering, run the plans below in a
browser and compare each selector's visible texts in order, including repeats.
As a negative control, insert `return;` immediately after the opening brace
of `function compare(left, right)` in a disposable HTML copy. The first
320-pixel step must fail on `#shared code` and `#comparison small` even
though both article links still match. Discard the copy.

For a short check of the note editor at 320 × 800 CSS pixels, start with
a fresh desk and focus on the page body. Press Tab 15 times for **Add or
edit A**, then Enter. Repeat from a fresh desk with 16 Tabs for **Add or
edit B**. On each run, check the text area as soon as it receives focus,
then press Tab once for **Save to list** and once more for **Cancel**.
At all three stops the focus outline should be visible and the entire
editor, including the label, text area and both buttons, should fit in
the viewport without horizontal scrolling.

At 320 CSS pixels, Greek and 325 leave two passages. Each spelling narrows
them to `nicaea-son`. Inspect the stacked cards, wrapping edition URL and
grants, single-passage link, return to search and reset. Then type ahead
in the results for Arius and Nicaea. From A, Shift+Tab three times returns
to the results. Scroll below B to inspect the two signs and their locators.
Return through **Back to search** and swap the passages. The denial and
its citation now come first.

```json
{"width":320,"height":850,"steps":[
  {"keys":[],"expect":{"#count":["24 passages"],"article a":["#nicaea-son","#nicaea-latin"],"#shared code":["!created(word)","sameessence(word,father)"],"#opposite code":[],"#onlyA code":[],"#onlyB code":[],"#comparison small":["A [325] · Profession §1","B [325] · Profession §1","A [325] · Profession §1","B [325] · Profession §1"]},"screenshot":true},
  {"keys":["Tab","Tab","g","Tab","3"],"focus":"document","contains":["2 passages"],"screenshot":true},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"plain","contains":["1 passage"]},
  {"keys":["Tab","Enter"],"focus":"accented","contains":["1 passage"],"screenshot":true},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"A","expect":{"#A a":["#nicaea-son"],"#A code":["!created(word)","sameessence(word,father)"]},"screenshot":true},
  {"keys":["Tab","Enter"],"focus":"A","contains":["No passage selected"],"expect":{"#pair":["Open both A and B to compare their linked grants."],"#comparison code":[]}},
  {"keys":["Tab","Tab"],"focus":"back","screenshot":true},
  {"keys":["Enter"],"focus":"query"},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"query","expect":{"#count":["24 passages"]},"screenshot":true},
  {"keys":["Tab","Tab","Tab","Tab","Tab","Tab","Tab","Tab","a","r","i","u","s","-","b","Tab","Enter"],"focus":"A"},
  {"keys":["Shift+Tab","Shift+Tab","Shift+Tab","n","i","c","a","e","a","-","b","Tab","Tab","Enter"],"focus":"B","expect":{"article a":["#arius-before","#nicaea-before"],"#shared code":[],"#opposite code":["priorabsence(word)","!priorabsence(word)"],"#onlyA code":[],"#onlyB code":[],"#comparison small":["A [Arius] · Church History I.4, close of letter","B [325] · Closing anathemas §2"]}},
  {"keys":["Tab","Tab"],"focus":"back","screenshot":true},
  {"keys":["Enter","Tab","Tab","Tab","Tab","Tab","Tab","Tab","Tab","Tab","Enter"],"focus":"A","expect":{"#A a":["#nicaea-before"]}},
  {"keys":["Shift+Tab","Shift+Tab","Shift+Tab","a","r","i","u","s","-","b","Tab","Tab","Enter"],"focus":"B","expect":{"article a":["#nicaea-before","#arius-before"],"#shared code":[],"#opposite code":["!priorabsence(word)","priorabsence(word)"],"#onlyA code":[],"#onlyB code":[],"#comparison small":["A [325] · Closing anathemas §2","B [Arius] · Church History I.4, close of letter"]}}
]}
```

At 1280 CSS pixels, Tab eight times to **Direct signed grant**. Type
`pri` for `priorabsence(word)`, `!p` for `!priorabsence(word)` and `suf` for
`suffered(word,human)`. Between selections, Tab to the results and Shift+Tab
back to start a fresh type-ahead sequence. Check each preview while the grant
still has focus. Expect `arius-before`, then `nicaea-before`, then `cyril-cross`.
Tab and type `g` to preview the second suffering result, `gregory-passion`.
The opening cards and their two shared grants should stay in place throughout.
In a disposable copy, removing `grant` from the search listener list should
leave the count at 24 and fail the first preview check.

Shift+Tab eight times to search for `zzz` and reset. From the search box,
Tab to **Language** and type `l`, then Tab to **Document** and type `u`.
Check the John 1:1 preview. Tab six times to the results and type `john-f`
without pausing for John 1:14. Tab twice and press Enter to open it in B. Check the locator
and **Catalog only** message, then Tab and press Enter to follow its link
into A alone. Tab three times to **Add or edit A**, press Enter and save
the blank note with Tab and Enter.

```json
{"width":1280,"height":1000,"steps":[
  {"keys":[],"expect":{"#count":["24 passages"],"article a":["#nicaea-son","#nicaea-latin"]},"screenshot":true},
  {"keys":["Tab","Tab","Tab","Tab","Tab","Tab","Tab","Tab","p","r","i"],"focus":"grant","expect":{"#count":["1 passage"],"article a":["#nicaea-son","#nicaea-latin"],"#comparison code":["!created(word)","sameessence(word,father)"],"#preview":["Greek · Arius, Letter to Eusebius of Nicomedia · §4, opening clause"]},"screenshot":true},
  {"keys":["Tab","Shift+Tab","!","p"],"focus":"grant","expect":{"#count":["1 passage"],"article a":["#nicaea-son","#nicaea-latin"],"#comparison code":["!created(word)","sameessence(word,father)"],"#preview":["Greek · Nicaea I, Creed (325) · Closing anathemas, second reported proposition"]},"screenshot":true},
  {"keys":["Tab","Shift+Tab","s","u","f"],"focus":"grant","expect":{"#count":["2 passages"],"article a":["#nicaea-son","#nicaea-latin"],"#comparison code":["!created(word)","sameessence(word,father)"],"#preview":["Greek · Cyril of Alexandria, Twelve Anathemas · Anathema 12, object of the required confession"]},"screenshot":true},
  {"keys":["Tab","g"],"focus":"matches","expect":{"#count":["2 passages"],"article a":["#nicaea-son","#nicaea-latin"],"#comparison code":["!created(word)","sameessence(word,father)"],"#preview":["Greek · Gregory of Nazianzus, Letter 101 to Cledonius · Contrast of flesh and divinity"]},"screenshot":true},
  {"keys":["Shift+Tab","Shift+Tab","Shift+Tab","Shift+Tab","Shift+Tab","Shift+Tab","Shift+Tab","Shift+Tab","z","z","z"],"focus":"query","contains":["No matches"],"screenshot":true},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"query","expect":{"#count":["24 passages"]}},
  {"keys":["Tab","l","Tab","u"],"focus":"document","expect":{"#count":["2 passages"],"#preview":["Latin · Gospel according to John · John 1:1, final clause"]}},
  {"keys":["Tab","Tab","Tab","Tab","Tab","Tab","j","o","h","n","-","f"],"focus":"matches","expect":{"#preview":["Latin · Gospel according to John · John 1:14, opening clause"]},"screenshot":true},
  {"keys":["Tab","Tab","Enter"],"focus":"B","expect":{"#A a":["#nicaea-son"],"#B a":["#john-flesh-la"],"#B aside div:nth-of-type(2)":["John 1:14, opening clause"],"#B aside div:last-child":["Catalog only · no document or direct grants"]},"screenshot":true},
  {"keys":[],"expect":{"article a":["#nicaea-son","#john-flesh-la"],"#shared code":[],"#opposite code":[],"#onlyA code":["!created(word)","sameessence(word,father)"],"#onlyB code":[],"#comparison small":["A [325] · Profession §1","A [325] · Profession §1"]}},
  {"keys":["Tab","Enter"],"focus":"A","expect":{"article a":["#john-flesh-la"],"#B h2":["B · No passage selected"]},"screenshot":true},
  {"keys":["Tab","Tab","Tab","Enter"],"focus":"note","contains":["Personal note for john-flesh-la"]},
  {"keys":["Tab","Enter"],"focus":"listStatus","expect":{"#entries b":["john-flesh-la"],"#listStatus":["Saved john-flesh-la. Saved passages: 1"]},"screenshot":true}
]}
```

To check portability, Tab five times from the saved status to **Export JSON** and
press Enter. Open a fresh desk, choose the downloaded file and activate
**Import and replace list**. Expect one entry, `john-flesh-la`. Use
**Open in A** to confirm John 1:14, opening clause, with no direct grants.
