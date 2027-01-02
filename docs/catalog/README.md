# Phrase windows in the historical catalog

Arius and the bishops at Nicaea both end a clause about the Son
with **οὐκ ἦν**, “he was not”. How much of each passage
do we need to read to tell whether they agree?

A **phrase window** shows a match in its immediate surroundings.
In the [local transcriptions](../../sources/catalog.json),
the default window for [Arius, Letter to Eusebius §4](https://www.fourthcentury.com/urkunde-1/)
shows only the end of a list, “appointed or established”.
Widening it reveals two more alternatives before “he was not”.
The editor’s gloss reads
“And before he was begotten or created or appointed or established, he was not.”

For [Nicaea I, closing anathemas, second reported proposition](https://www.fourthcentury.com/urkunde-24/),
the default window already shows the whole excerpt, glossed
“Before he was begotten he was not.” Only the first of Arius’s
alternatives appears here. But even the whole excerpt leaves out
what the bishops say about the proposition they quote. The
catalog’s **locator** places it among the closing anathemas,
the creed’s formal condemnations. As the editor’s note explains,
the bishops quote the claim to reject it.

Arius too reports an opponent’s teaching earlier in his letter.
The editor takes that report to have ended by §4 and reads
“he was not” as Arius’s own view. To compare it with the claim
the bishops condemn, the editor singles out “begotten” from the list.

The [case mapping for Arius and Nicaea](../../sources/01-nicaea/case.json)
records the editor’s starting premises, or **direct grants**.
On this reading Arius **affirms** `priorabsence(word)`, the claim
that the Word, or Son, did **not** exist before he was begotten.
The `!` in `!priorabsence(word)` marks the bishops’ denial of that
whole claim. If Arius were still reporting an opponent’s view,
we could no longer cite these words as evidence that he disagreed
with the bishops.

The passage links identify the editions. To compare the Greek
matches and their grants offline, run the first command from the
repository root. The second shows how JSON records a Latin entry
from John’s Gospel with no grants. The last two ask separately
about the Son’s prior absence in the letter (`Arius`) and the
creed (`325`). Each key stands for the passages the editor selected
from that work.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --with-mapping
python3.12 -B -m casaubon catalog --phrase 'Deus erat' --with-mapping --json
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

The first search returns `arius-before[51:57]` and
`nicaea-before[16:22]`. The brackets give the positions of the
match within each excerpt. Use `--with-mapping` only with `--phrase`.
It shows the editor’s reading and grants for the whole excerpt
without drawing inferences. Even with `--context 0`, the same two
Greek words appear beside opposite grants. These grants alone
account for the `source` answers,
`SUPPORTED` for `Arius` and `OPPOSED` for `325`.

To read both entries in full, run
`python3.12 -B -m casaubon catalog nicaea-before`. This substring
search finds Arius too because the editor’s note mentions
`nicaea-before`. Use `--id nicaea-before` for the Nicene entry alone.

The Latin search finds `john-word-la` (John 1:1, final clause).
In the JSON `mapping` for each hit, `locator` and `url` identify the
passage and edition, and `reading` gives the editor’s interpretation.
For a linked entry, `document` gives the key and `grants` pairs each
signed formula with its registry locator. The unlinked entry for
John still has a reading but shows `"document": null` and `"grants": {}`.
The Python equivalent of the Latin search is
`catalog.phrase_windows(catalog.load(), "Deus erat", with_mapping=True)`.

## Ask a signed question about each hit

Arius’s list also includes “created”, yet the grants beside both
Greek matches concern the Son’s existence before he was begotten.
If we keep the same matches but ask whether the Son was created,
what can we cite?

Add `--question` to a `--phrase` search to ask about every match
without filtering any out. As with `--grant`, use a canonical signed
formula such as `created(word)` or `!created(word)`.

The **Direct excerpt grants** line tells us whether the
editor assigned the claim, its denial, both, or neither to the
whole excerpt. No rules apply here. The **Document** answer uses
the **document closure**. It starts with all the grants under the
linked document’s key, including those from passages the search missed, and adds
everything the rules yield. The search never pools documents.

In either answer, SUPPORTED means the evidence supplies only the
sign we asked for, OPPOSED only its opposite, BOTH the two together,
and OPEN neither. A denial can coexist with evidence for the claim.

The first search compares the two answers for creation. The second
asks whether we can infer suffering in the flesh from Leo’s account
of the crucifixion. The third asks about the denial of creation
at the unlinked passage from John.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --question 'created(word)'
python3.12 -B -m casaubon catalog --phrase crucifixus --with-mapping --question 'suffered(word,human)'
python3.12 -B -m casaubon catalog --phrase 'Deus erat' --question '!created(word)' --json
```

| Hit | Direct excerpt grants | Linked document closure | Why the answers differ |
| --- | --- | --- | --- |
| `arius-before` | OPEN | Arius OPEN | Neither scope supplies either sign of creation. |
| `nicaea-before` | OPEN | 325 OPPOSED | [Profession §1](../../sources/01-nicaea/case.json) grants `!created(word)` elsewhere in the same document. |
| `leo-cross` | OPEN | Leo28 SUPPORTED | [Letter 28, V](../../sources/04-ephesus/case.json) grants `crucified(word,human)`. The [cross rule](../../casaubon/corpus.py) infers suffering from it. |
| `john-word-la` | OPEN | Unavailable | The excerpt has no grants and no document key. |

For Arius, OPEN tells us the limits of a particular reading.
With “begotten” as the editor’s choice, neither sign of creation
follows even from the wider selection of Arius’s letter under these
rules. For John, Unavailable means there is no linked document to ask.

For Nicaea and Leo, the document answers a question the direct
grants leave open. Do we need to cite another passage? To find
out, add `--excerpt-closure` to the first two commands.
**Excerpt closure** applies the same rules to the matching
excerpt’s grants alone.

At `nicaea-before` **Excerpt closure** still gives OPEN. The line **Document [325]**
gives OPPOSED, and **Document grant** points to Profession §1.
That is where we find “not made”, which the editor reads as a denial
of creation. To cite the council on creation we need the profession,
even though our search led us to the anathemas.

At `leo-cross`, **Excerpt closure** already gives SUPPORTED. Leo’s excerpt
speaks of the crucifixion of the Son of God. The editor identifies
the Son with the Word and draws on the contrast that follows the
excerpt to specify the human nature in which he was crucified.
The **Inference** and **Premise** lines under the document answer
show how the cross rule takes us from that grant to suffering in
the flesh.

To compare the two Greek matches in Python, we can print the direct
answer about creation, the document key, and the document answer
side by side.

```python
from casaubon import catalog

result = catalog.phrase_windows(catalog.load(), "ουκ ην", question="created(word)")
for hit in result["hits"]:
    q = hit["question"]
    print(hit["id"], q["direct"], q["key"], q["document"])
```

In Python and JSON, each hit’s `question` echoes the `claim`.
The `direct` verdict uses only the excerpt’s grants, and `document`
gives the verdict after applying the rules to the linked document.
Unlinked entries have null `key` and `document`
in JSON (`None` in Python).

To trace a document answer, look in `grounds` for one `origin` and
its immediate `premises` for each sign the document supplies.
Nicaea’s empty list of premises marks a grant. Leo’s list names the
premise the cross rule used. These searches issue no proof
certificates. Add `--with-mapping` to see the reading and excerpt grants
alongside the answers.

## Check edition URLs offline

Even the unlinked entry for John has an edition URL. We can check
its form offline. Since the check neither consults DNS nor fetches
the edition, it cannot verify that a path, query, or fragment leads
to the quoted words.

To validate the stored entries, run `python3.12 -B -m casaubon check`.
`catalog.load()` applies the [registry’s HTTPS authority rules](../registry/README.md#check-a-source-link)
to every passage and reports the file and one-based entry number for
an invalid link. The reference gives the host and port restrictions,
including the range 1–65535 for ports of one to five ASCII digits.
Accepted links retain their spelling, including host case, explicit
ports, and Unicode paths.

## Find a Greek iota subscript written out

A search for the Nicene profession can miss a word when the Greek is
in capitals. Uppercasing `τῷ` can turn the small iota beneath the omega
into a separate letter in `ΤΩ͂Ι`. The default comparison function,
`fold`, ignores accents and treats final and medial sigma alike.
It drops the subscript but keeps a written iota.

```python
from casaubon.matching import fold

assert fold("φύσις") == fold("ΦΥΣΙΣ")
assert fold("DÉUS") == "deus"
assert fold("τῷ") == "τω" != fold("τωι")
```

Use `--expand-iota` to match either spelling in a phrase or a single
word. The first two searches locate `τῷ` in the creed. The last
looks for the first two alternatives in Arius’s list, writing out
the iota only in the second.

```sh
python3.12 -B -m casaubon catalog --expand-iota --phrase 'ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ' --with-mapping --json
python3.12 -B -m casaubon catalog --expand-iota --word 'ΤΩ͂Ι' --document 325
python3.12 -B -m casaubon catalog --expand-iota 'γεννηθη ἤτοι ΚΤΙΣΘΗΙ'
```

The phrase search finds only **ὁμοούσιον τῷ πατρὶ**, “of the same substance
as the Father”, at `nicaea-son[25:43]`. Why does the result also show
`!created(word)`? Both grants belong to the profession excerpt. The
words translated “not made” come just before the match.

The word search still lists `τῷ` at `[35:37]` under the usual
concordance key `τω` in the `word` field. Expanding the search leaves
frequency groups and original offsets unchanged. Even when one
expanded query matches several distinct default keys, each keeps
its own row.

The loader checks that the transcription is in Unicode NFC and
preserves it. To produce the comparison key, `catalog.fold` (also
`casaubon.matching.fold`) decomposes the text to NFD, drops characters
with nonzero combining class, and then casefolds. Since folding can
change the length of a word, use the offsets on the original excerpt.
It supplies the occurrence forms, phrase tokens, and context.

The last example finds **γεννηθῇ ἤτοι κτισθῇ** in `arius-before` by
expanding only the second subscript. In a positional substring
search like this one, or with `--edition` and `--locator`, each
subscript in the query or the text can independently match a written
iota or be omitted. Interior spaces and punctuation still matter.
For whole words and phrase tokens, the search tries the default
and fully expanded spellings of each token. A plain `τω` has no
subscript to expand, so it does not match the whole word `τωι`.
The Python equivalent of `--expand-iota` is `caseless=True` on
`search`, `concordance`, or `phrase_windows`.

## Narrow the passages

To find just the bishops’ quotation of “he was not”, use the
edition and passage locator together as in the first search.
The next two commands retrieve the full entry by its exact ID and
ask the creed about prior absence. The last search uses a verse
reference to pick out an unlinked passage from John.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --edition 'Urkunde 24' --locator 'anathemas' --linked --with-mapping
python3.12 -B -m casaubon catalog --id nicaea-before
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon catalog --unlinked --edition 'Nova Vulgata' --locator 'John 1:1,'
```

The first command finds only `nicaea-before[16:22]`. The entry
gives two addresses. “Closing anathemas, second reported proposition”
locates the quotation in the catalog and works with `--locator`.
“Closing anathemas §2” locates the grant in the registry. Searching
the catalog locator for that shorter address misses the quotation.

The last command finds only `john-word-la` because the comma
distinguishes “John 1:1,” from “John 1:14,” in a substring search.

The catalog applies all filters to the same passage before it lists
substring, word, frequency, or phrase results or applies the phrase
limit. Omitted filters leave their fields unrestricted.

* `--edition` searches the edition label only, excluding the URL.
  Both `--edition` and `--locator` work like the positional query.
  They trim surrounding spaces and ignore case and accents.
  Interior spacing and punctuation matter.
  Neither filter parses references or follows links.
* Choose at most one of `--linked` and `--unlinked`. A linked passage has
  a document key even if it lists no direct grants.
* `--id` requires a complete, case-sensitive passage ID. For example,
  `--id john-spirit --unlinked --json` succeeds with `[]` because
  `john-spirit` has key `John1526`. A nonblank substring absent from
  a field likewise gives an empty result. The command reports
  an error on stderr and exits with a nonzero status for an unknown ID
  such as `--id john`, a blank field selector, or conflicting link flags.

If you repeat a field selector, the last value for each field wins,
provided every occurrence is valid. For example,
`python3.12 -B -m casaubon catalog --edition zzz --e 'Urkunde 24' --lo anathemas`
finds `nicaea-before`. Replacing `--edition zzz` with `--edition=` gives
an error even though the later edition matches.

What counts as a blank selector? After folding, each edition or locator
value, including those supplied with `--e` and `--lo`, must contain
at least one character other than whitespace or a Unicode format
control (category `Cf`). A pasted zero width space (U+200B), zero
width joiner (U+200D), or byte order mark (U+FEFF) alone counts as blank.
Format controls alongside text match literally. Punctuation alone is valid.

In Python, `catalog.search` narrows the passages before we look for
the Greek phrase. The last line omits the edition filter for John,
so it lists both the Greek and the Latin entries for the verse.

```python
from casaubon import catalog

passages = catalog.load()
selected = catalog.search(passages, edition="Urkunde 24", locator="anathemas",
                          linked=True, passage_id="nicaea-before")
print(catalog.phrase_windows(selected, "ουκ ην", with_mapping=True))
print([p.id for p in catalog.search(passages, linked=False, locator="John 1:1,")])
```

Set `linked` to `True` for linked passages, `False` for unlinked ones,
or `None` for either status. Invalid selectors raise `ValueError`
during iteration. The search checks IDs against the supplied finite
iterable before other filters exclude passages. If you pass a subset,
an ID outside it is unknown. Exhaust the iterator to detect an absent ID.

## Search in order

In §3 of Arius’s letter, the editor’s gloss reads “He came to be
before times and before ages.” Does the Greek repeat the word for
“before”? The first command looks for two occurrences of `πρὸ`
with up to two words between them. The second uses the Latin
profession at Nicaea to show whether a comma counts as a gap.
The last lists word frequencies across the Latin excerpts.

```sh
python3.12 -B -m casaubon catalog --phrase 'προ προ' --gap 2 --context 1 --limit 10 --json
python3.12 -B -m casaubon catalog --phrase 'factum unius' --language la --case 01 --document 325 --grant '!created(word)' --context 1
python3.12 -B -m casaubon catalog --frequencies --l la
```

The first search finds `πρὸ χρόνων καὶ πρὸ` in `arius-ages`
(Arius §3). The two intervening words, `χρόνων καὶ`, use the entire
allowance. With `--gap 1` there is no hit. A phrase requires 1–8
whole words in order within one excerpt. Repeated terms need
distinct positions. The default requires adjacent words, and
`--gap` allows 0–8 skipped words **in total**.

The second search finds `factum, unius` at `nicaea-latin[10:23]`
with no gap. Punctuation uses none of the allowance. This [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
shares key `325` with the Greek profession and adds no independent grant.

The [word index](../concordance/README.md) explains accent and case
folding, including final sigma. A phrase search also depends on
where each word begins and ends.

* In both query and excerpt, a letter starts a token and letters or marks
  continue it. Punctuation and digits separate words, as does the modifier
  letter apostrophe `ʼ` in phrase mode. Elision stays as written. There
  is no stemming or sentence boundary check.
* `--context` shows 0–50 words on each side (default 3), stopping at the
  first and last available tokens. Match and context keep intervening
  characters and omit punctuation outside their outer tokens.
* Language, document, defining case, and exact direct grant filters apply
  together before phrase matching searches `excerpt` alone. Choose one
  search mode per command. In every mode `--l`, `--c`, and `--g` mean
  `--language`, `--case`, and `--grant`. The last command therefore gives
  the same listing as `--frequencies --language la`.
* Results follow catalog order, then lexicographic order of matched token
  positions. Overlaps and distinct interior choices with the same endpoints
  count separately. Use JSON to distinguish them. `--limit` accepts 1–1000
  hits (default 100) across all passages. A further hit triggers
  `Results truncated.` or JSON `"truncated": true`. No hits gives
  `No matching phrases.` or `{"hits": [], "truncated": false}`.

## Recover exact strings

The match for `προ προ` in Arius includes words we skipped.
How can we recover just the two occurrences of `πρὸ`?

Pass `phrase_windows` a finite collection of passages, optionally
filtered with `catalog.search`. It returns the same object as
`--json`. The example uses the offsets to recover the context,
match, and tokens from the original excerpt. Each offset counts
Unicode code points from zero, and each range excludes its end.
Editing a transcription can move these positions.

```python
from casaubon import catalog

passages = catalog.load()
result = catalog.phrase_windows(passages, "προ προ", gap=2, context=1, limit=10)
excerpts = {p.id: p.excerpt for p in passages}
for hit in result["hits"]:
    text = excerpts[hit["id"]]
    assert text[hit["context_start"]:hit["context_end"]] == hit["context"]
    for span in [hit, *hit["tokens"]]:
        assert text[span["start"]:span["end"]] == span["form"]
```

The match `[7:25]` includes the two intervening words in `πρὸ χρόνων καὶ πρὸ`.
Only the two occurrences of `πρὸ` appear in `tokens`, at `[7:10]` and
`[22:25]`. With one word on either side the context spans `[0:32]`.

Even when the query spells a word differently, the offsets recover
the transcription. In the Greek profession at Nicaea (`nicaea-son`),
a search for `τωι` finds `τῷ` at `[35:37]` only when `caseless=True`
allows the written iota to match the subscript.

The switches `caseless`, `with_mapping`, and `excerpt_closure`
default to `False` and accept only Python booleans.
Passing the string `"false"` raises `ValueError` naming the switch.

If several arguments are invalid, which error appears first?
`phrase_windows` checks the integer bounds for `gap`, `context`, and
`limit` in that order. It then requires a `str` for `phrase` and checks
the switches before tokenizing or reading any passages. Even with an
empty iterable, `phrase=None` and `gap=9` together raise `ValueError`
for `gap`. Correcting the gap to zero exposes the `phrase` error.
