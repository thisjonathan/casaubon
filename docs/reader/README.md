<a id="read-the-historical-catalog-offline"></a>

# Who says οὐκ ἦν?

Arius writes οὐκ ἦν, “he was not”, in his letter to Eusebius of
Nicomedia. The same words end a clause in the creed of Nicaea. Did
the bishops agree with Arius that the Son did not exist before he
was begotten?

To compare the wording, open `desk.html#arius-before,nicaea-before`
on the [reading desk](#the-offline-desk). On the Nicene card the Greek
**transcription** ends with οὐκ ἦν. The **Editorial gloss** renders
the whole excerpt in English as “Before he was begotten he was not.”
The condemnation itself falls outside the excerpt. The editor explains
under **Local reading** that the bishops reject what they quote.

Arius too reports an opponent’s teaching earlier in his letter.
The [Nicaea study](../studies/01-nicaea.md) examines the grounds for
reading “he was not” in §4 as Arius’s own view.

**Linked direct grants** shows which claims the editor takes as
starting points. In `priorabsence(word)`, `word` names the Son.
Since the claim already includes his absence before he was begotten,
Arius **affirms** it by saying “he was not”. The `!` on the council’s
card records the bishops’ rejection of the whole claim.

| Passage and catalog locator | Direct grant | Answer to `priorabsence(word)` |
| --- | --- | --- |
| [arius-before](../../sources/catalog.json#L18) · §4, opening clause | `priorabsence(word)` | `SUPPORTED` |
| [nicaea-before](../../sources/catalog.json#L65) · Closing anathemas, second reported proposition | `!priorabsence(word)` | `OPPOSED` |

The table gives each answer on the strength of one grant. To see
whether either answer changes when we apply the rules to the wider
selection from each document, run this search offline from the
repository root.

```sh
python3.12 -B -m casaubon catalog --case 01 --phrase 'οὐκ ἦν' --with-mapping --question 'priorabsence(word)'
```

The two adjacent words yield two hits within the default limit of 100.
For each hit, **Direct excerpt grants** and **Document** give the
same answer. No rule infers either sign of `priorabsence(word)`,
so the disagreement turns on how we read the two passages.

<a id="read-the-links-critically"></a>

## Where does the denial come from?

In [Arius’s letter](../studies/01-nicaea.md#read-the-letter-in-two-steps)
(Urkunde 1, Theodoret column), “begotten” comes first in a list of
alternatives. The editor singles it out for comparison because the
[Nicene quotation](../studies/01-nicaea.md#read-the-quoted-proposition-in-its-frame)
(Urkunde 24) goes straight from begetting to absence, πρὶν γεννηθῆναι
οὐκ ἦν. The shared ending cannot establish that the bishops quoted
the letter verbatim.

The [case mapping](../../sources/01-nicaea/case.json#L19-L28) places the
affirmation under `Arius`, Church History I.4, close of letter. Arius also
places the Son before the ages. Since his beginning could itself precede
the ages, that grant alone leaves prior absence open under these rules.

If the bishops were speaking for themselves in the quoted clause, they
would agree with Arius. If they merely reported the claim, their answer
would be `OPEN` on this excerpt alone. The [source notes](../../sources/01-nicaea/README.md)
supply what the transcription omits. The clause belongs to the closing
anathemas, the creed’s formal condemnations. On this reading
[`325`, Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
supplies the denial directly.

The cards keep the two voices separate. In the [dialogue](../../sources/01-nicaea/dialogue.txt),
Reader accepts `Arius` and Defender accepts `325`. Pooling their premises
gives `BOTH` because each supplies one sign. Even an explicit denial can
therefore coexist with a proof of the affirmation.

To rule out a derivation of the affirmation from `325` alone takes
a separate constructive proof. The [Agda guide](../../agda/README.md#what-the-check-establishes)
explains how the proof checker verifies each verdict in the particular
context supplied to it.

## The offline desk

From the repository root, use Python 3.10 or later to build the desk
and run its tests. Open `desk.html` offline in a browser with JavaScript enabled.

```sh
python3 -B -m casaubon.reader --output desk.html
python3 -B -m unittest tests.test_reader tests.test_reader_notes tests.test_reader_compare
```

The opening cards pair the Greek profession in Urkunde 24 with the
Latin rendering in Early Church Texts. Both cite `325`, Profession §1.
Reading “not made” as a denial of creation gives `!created(word)`,
while the substance clause gives `sameessence(word,father)`. Counting
the two languages as independent witnesses would count one mapping twice.

Each file captures the [catalog](../../sources/catalog.json) and grant
locators from the [registry](../../casaubon/registry.py) at build time.
Edition addresses are copyable text. No external editions were consulted.

Choose a new name for each revision on a filesystem that supports hard
links. The generator writes a temporary copy in the output directory.
Only after a complete write and successful close does it create the
hard link. If another writer takes the name first, their file stays intact.

On a write or close error the generator names the requested path,
removes its temporary copy and exits with status 2. A `short write`
reports the actual and expected character counts even if closing also
fails. Fix the cause (for instance, free space on a full disk) and retry
with the same name if still available.

### Choose two passages

To find a word in the profession, try `ομοουσιον` or `ὁμοούσιον`. Both
find `nicaea-son` because lookup ignores accents, case and the difference
between final and medial sigma. Check the transcription for the spelling
itself. A match can also come from a gloss, reading, ID, work, edition
or passage locator.

With the search empty, **Latin** and **Unlinked** isolate
`john-word-la` (John 1:1, final clause) and
`john-flesh-la` (John 1:14, opening clause).
For Tertullian and Vincent the document keys are **Tert25** and **Vincent14**.

Tab to the results and check the work and locator in the preview.
**Open A** or **Open B** replaces that card and moves focus to it.
On small screens B follows A. Filtering leaves both cards in place
and disables both buttons if nothing matches. **Reset desk** clears all
filters and restores the opening pair.

Bookmarks keep the exact catalog IDs in order. Filters stay local to the
page. Each card’s ID link opens just that passage in A, as in
`desk.html#vincent-union`. An unknown ID clears the panels and shows a warning.

### Find a direct signed grant

If you know the claim, **Direct signed grant** lists each linked formula
once. It matches the exact sign and formula, excluding unlinked passages
and claims reached only by inference.

To reconstruct the opening dispute from a fresh desk, Tab past the Greek
examples to this list. Type `pri` for `priorabsence(word)`. Only
`arius-before` matches. Tab twice and press Enter to open A. Shift+Tab
four times returns to the list. Type `!p` for `!priorabsence(word)` to find
`nicaea-before` alone, then Tab three times and press Enter to open B.

Use **Back to search** and select `suffered(word,human)`, the claim that
the Word suffered in the flesh. Why do we find `cyril-cross` and
`gregory-passion` but miss Leo’s `leo-cross`? Cyril names both suffering
and crucifixion. Leo’s card links only crucifixion, from which a rule
**infers** suffering. The [atlas](../atlas/README.md) shows how the same
conclusion follows from different premises in Cyril and Leo.

Gregory’s [catalog note](../../sources/catalog.json) shows how much
interpretation a direct grant can involve. His adjective describes a
capacity to suffer. Only the editor’s reading of the wider letter
supplies the stronger claim that Christ actually suffered.

To isolate `gregory-passion`, keep the suffering grant and add **Greek**,
**Gregory101** and `passion`. All filters must match, so switching to
**Latin** leaves no results. **All** under **Direct signed grant** clears
just that filter.

### Compare direct grants

Each address selects a pair in the same file. **Compare direct grants**
appears below B and clears when only one card is open.

| Address | Expected comparison |
| --- | --- |
| `desk.html#nicaea-son,nicaea-latin` | Two shared grants, including the denial `!created(word)`. Both sides cite [325] Profession §1. |
| `desk.html#arius-before,nicaea-before` | Opposite signs for `priorabsence(word)`. The letter affirms the claim condemned in the anathemas. |
| `desk.html#cyril-cross,leo-cross` | Both link `crucified(word,human)`. Only A links `suffered(word,human)` directly, even though Leo's document can derive it. |
| `desk.html#nicaea-son,john-flesh-la` | B has no linked grants. The two grants on A appear under **A only**. |

Compare **A only** in the last two rows. A rule supplies the missing
claim for Leo, whereas John’s passage has no linked grants at all.
**A only** and **B only** mean the other excerpt links neither sign.
An omission tells us nothing about the author’s position.

For **Shared grants** the entire formula must match, sign included.
**Opposite signs** pairs the same predicate and arguments with and
without a leading `!`. Each side cites its document key and grant locator.

Python compares every ordered pair in catalog order without truncation.
The page reuses lists of grant positions and stores one layout number
per pair, so the table grows quadratically with the number of passages.
It omits other grants of the same document and all inferred consequences.
For comparison after applying the rules, see [the dialogue guide](../dialogues/README.md).
The desk issues no judgment or Agda certificate.

### Keep a personal reading list

1. From the opening pair, Tab past **Back to search** to **Add or edit A**
   and press Enter. Type `Compare ὁμοούσιον with the Latin.`, Tab to
   **Save to list** and press Enter. Add B with a blank note to bookmark
   it. Although both cite document 325, `nicaea-son` and `nicaea-latin`
   keep separate notes.
2. **Open in A** keeps B in view. **Edit** updates an entry in place,
   even if you change cards while writing. Save empty text to keep just
   the bookmark or **Cancel** to discard the draft. Finish or cancel
   before using other list controls. **Delete** removes the entry and
   note immediately.
3. **Reset desk** keeps the list, but reloading or closing the tab loses
   it. First use **Export JSON** to download `casaubon-reading-list.json`.
   There is no automatic storage, sync or encryption. Personal text never
   changes the catalog, search, grants or judgments.
4. On another desk, back up any existing list, choose the file and select
   **Import and replace list**. A valid file replaces all entries in file
   order. An error leaves the list intact.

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

The [unit tests](../../tests/test_reader.py) check the embedded records
against `catalog.load()` and the registry. The [comparison test](../../tests/test_reader_compare.py)
expands the layouts for every ordered pair and checks signs, order and
both citations. It does not run JavaScript. To check what readers see,
compare each selector’s visible texts in order, including repeats.

Start each JSON plan in a browser on a fresh desk with no address
fragment and focus on the page body. Follow the steps in sequence,
typing letters to select options. Leave **Expand Greek iota subscripts**
(just after **Reset desk**) unchecked. The Greek example buttons supply
both queries on an ASCII keyboard. Check for visible focus, no horizontal
overflow, no script errors and no network requests.

As a negative control, insert `return;` just inside the opening brace
of `function compare(left, right)` in a disposable HTML copy. The first
320-pixel step must fail on `#shared code` and `#comparison small` even
though both article links still match. Discard the copy.

Check the note editor at 320 × 800 CSS pixels from a fresh desk with
focus on the page body. Press Tab 15 times for **Add or edit A**, then
Enter. Repeat from a fresh desk with 16 Tabs for **Add or edit B**.
Inspect the text area on focus, then Tab to **Save to list** and again
to **Cancel**. At each stop the focus outline and entire editor (label,
text area and both buttons) should fit without horizontal scrolling.

At 320 CSS pixels, Greek and 325 leave two passages. Either spelling
narrows them to `nicaea-son`. Inspect the stacked cards, wrapping edition
URL and grants, single-passage link, return to search and reset. When
selecting Arius and Nicaea, Shift+Tab three times from A returns to the
results. Scroll below B to check that swapping the cards moves the
denial and its citation together into first place.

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

At 1280 CSS pixels, the first three selections in **Direct signed grant**
should change the preview while focus stays on the filter. Tab to the
results and type `g` to preview the second suffering result. Throughout,
the opening cards and their two shared grants should stay in place.
In a disposable copy, removing `grant` from the search listener list
should leave the count at 24 and fail the first preview check.

After the unsuccessful search for `zzz` and reset, **Latin** and
**Unlinked** should preview John 1:1. Type `john-f` without pausing in
the results to reach John 1:14. Check the locator and **Catalog only**
message in B before following its link into A alone and saving a blank
note.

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
