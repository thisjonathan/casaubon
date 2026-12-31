# Phrase windows in the historical catalog

Arius ends a clause about the Son with **οὐκ ἦν**, “he was not”.
The bishops at Nicaea give the same words a place in their creed.
Whose claim would we be citing if we quoted the creed here?

A **phrase window** shows the words you searched for in their immediate
surroundings. Compare the two [local transcriptions](../../sources/catalog.json).
The brackets give the positions of the match within each excerpt.
Look for `arius-before[51:57]` in [Arius, Letter to Eusebius
§4](https://www.fourthcentury.com/urkunde-1/) and `nicaea-before[16:22]`
in [Nicaea I, closing anathemas, second reported
proposition](https://www.fourthcentury.com/urkunde-24/). The links identify
the editions. Run these commands offline from the repository root to
search the checked-in excerpts and ask each document about the Son.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --with-mapping
python3.12 -B -m casaubon catalog --phrase 'Deus erat' --with-mapping --json
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

Read the full Nicene entry with `python3.12 -B -m casaubon catalog nicaea-before`.
Its English gloss reads “Before he was begotten he was not.” Even the
whole Greek excerpt leaves out what the bishops do with that proposition.
They quote it in the closing anathemas, the creed’s formal condemnations.
Taking the quotation as assent would make the bishops agree with Arius.

The [case mapping](../../sources/01-nicaea/case.json) singles out the first
of Arius’s alternatives, “begotten”, for comparison. In Casaubon,
`priorabsence(word)` means that the Son, also called the Word, did not
exist before he was begotten. Arius affirms this claim. The council
denies it, hence the leading `!` in `!priorabsence(word)`. These are
**direct grants**, claims the editor assigns as starting points.
They explain why the two `source` commands return `SUPPORTED` for
`Arius` and `OPPOSED` for `325`.

Use `--with-mapping` only with `--phrase`. It displays the editor’s
reading without drawing inferences. The grants belong to the whole
excerpt, even when `--context 0` hides the words that justify them.

In the JSON `mapping` for each hit, `locator` and `url` identify the
passage and edition. Alongside the `reading` and `document` key,
`grants` pairs each signed formula with its registry locator.
The Latin search finds the unlinked entry `john-word-la` (John 1:1,
final clause) with `"document": null` and
`"grants": {}`. The Python equivalent is
`catalog.phrase_windows(catalog.load(), "Deus erat", with_mapping=True)`.

## Ask a signed question about each hit

Arius lists “created” among the alternatives. Does either entry settle
whether the Son was created? Add `--question` to a `--phrase` search
to ask about every match without filtering any out. Use a canonical
signed formula as for `--grant`. The first search asks about creation,
the second about suffering in the flesh and the third about the denial
of creation.

**Direct** checks both signs against the whole excerpt’s grants
without applying rules. **Document closure**
starts with all the grants recorded under that document key, even those
outside the search results, and adds everything the rules yield. Each
key represents a selected fragment of a work. The search never pools
documents.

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

The four OPEN answers tell us only that the excerpt grants supply
neither sign. For Arius, the editor’s choice of “begotten” leaves creation
undecided even in the wider selection. John’s blank document answer
has a different explanation. There is no linked document to ask.

To settle the question at Nicaea we need another clause,
the profession’s “not made”, read as a denial of creation. With Leo
we can stay with the same excerpt. The missing step is the inference
from crucifixion to suffering.

```python
from casaubon import catalog

result = catalog.phrase_windows(catalog.load(), "ουκ ην", question="created(word)")
for hit in result["hits"]:
    q = hit["question"]
    print(hit["id"], q["direct"], q["key"], q["document"])
```

In Python and JSON each hit’s `question` echoes the `claim`. The
`direct` and `document` answers report which signs the selected evidence
and rules supply. SUPPORTED means the requested sign alone, OPPOSED
its opposite alone, BOTH the two together and OPEN neither. A denial
can therefore coexist with evidence for the claim. Unlinked entries
have null `key` and `document` in JSON (`None` in Python).

For each document sign, `grounds` gives one `origin` and its immediate
`premises`. The empty premises for Nicaea mark a grant, while Leo’s
premise identifies what the rule used. These searches issue no proof
certificates. Add `--with-mapping` to see the reading and excerpt grants
alongside the answers.

## Check edition URLs offline

Run `python3.12 -B -m casaubon check` to validate every passage.
`catalog.load()` applies the [registry’s HTTPS authority rules](../registry/README.md#check-a-source-link)
and reports the file and one-based entry number for an invalid link.
The registry reference covers host and port restrictions, including
the range 1–65535 for ports of one to five ASCII digits. Accepted links
retain their spelling, including host case, explicit ports and Unicode paths. The check neither consults DNS nor fetches the edition,
so it cannot verify that a path, query or fragment leads to the quoted words.

## Find a Greek iota subscript written out

A search for the Nicene profession can miss a word when the Greek is
in capitals. Uppercasing `τῷ` can turn the small iota beneath the omega
into a separate letter in `ΤΩ͂Ι`. Default lookup ignores the subscript
but keeps a written iota.

```python
from casaubon.matching import fold

assert fold("φύσις") == fold("ΦΥΣΙΣ")
assert fold("DÉUS") == "deus"
assert fold("τῷ") == "τω" != fold("τωι")
```

Use `--expand-iota` to match either spelling.

```sh
python3.12 -B -m casaubon catalog --expand-iota --phrase 'ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ' --with-mapping --json
python3.12 -B -m casaubon catalog --expand-iota --word 'ΤΩ͂Ι' --document 325
python3.12 -B -m casaubon catalog --expand-iota 'γεννηθη ἤτοι ΚΤΙΣΘΗΙ'
```

The phrase finds only **ὁμοούσιον τῷ πατρὶ**, “of the same substance
as the Father”, at `nicaea-son[25:43]`. Why does the result also show
`!created(word)`? Both grants belong to the profession excerpt. The
words translated “not made” come just before the match.

The word search keeps `τῷ` at `[35:37]` under the usual concordance
key `τω` in the `word` field. The loader checks that the transcription is in Unicode NFC and
preserves it. To produce the comparison key, `catalog.fold` (also
`casaubon.matching.fold`) decomposes to NFD, drops characters with
nonzero combining class and then casefolds. This groups final and medial
sigma and ignores Latin accents. Since folding can change length, use
offsets on the original excerpt, which supplies the occurrence forms,
phrase tokens and context.

For positional substrings, `--edition` and `--locator`, each subscript
on either side can independently match a written iota or be omitted.
The last example finds **γεννηθῇ ἤτοι κτισθῇ** in `arius-before` by
expanding only the second subscript. Interior spaces and punctuation
still matter. Whole words and phrase tokens instead try the default
and fully expanded spellings per token. A plain `τω` does not match
the whole word `τωι`. Distinct default word keys keep separate rows,
even for one expanded query. Frequency grouping and original offsets
stay unchanged. The Python equivalent is `caseless=True` on `search`,
`concordance` or `phrase_windows`.

## Narrow the passages

Use the edition and passage locator to isolate the quotation under
condemnation, then inspect its full catalog record by exact ID.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --edition 'Urkunde 24' --locator 'anathemas' --linked --with-mapping
python3.12 -B -m casaubon catalog --id nicaea-before
python3.12 -B -m casaubon source 325 'priorabsence(word)'
python3.12 -B -m casaubon catalog --unlinked --edition 'Nova Vulgata' --locator 'John 1:1,'
```

The first command finds only `nicaea-before[16:22]`. To find the
quotation again, use “Closing anathemas, second reported proposition”
with `--locator`. The shorter “Closing anathemas §2” locates the grant
in the registry and is outside this search. The last command finds
`john-word-la` because the comma distinguishes “John 1:1,” from
“John 1:14,” in a substring search.

All filters must hold on the same passage before any substring, word,
frequency or phrase results are produced or the phrase limit applies.
Omitted filters leave their fields unrestricted.

* `--edition` searches the edition label only, excluding the URL. Like
  the positional query, it and `--locator` trim surrounding spaces and
  ignore case and accents. Interior spacing and punctuation matter.
  Neither filter parses references or follows links.
* Choose at most one of `--linked` and `--unlinked`. A linked passage has
  a document key even if it lists no direct grants.
* `--id` requires a complete, case-sensitive passage ID. For example,
  `--id john-spirit --unlinked --json` succeeds with `[]` because
  `john-spirit` has key `John1526`. A nonblank substring absent from
  a field likewise gives an empty result. The command reports
  an error on stderr and exits with a nonzero status for an unknown ID
  such as `--id john`, a blank field selector or conflicting link flags.

If you repeat a field selector, the last value for each field wins,
provided every occurrence is valid. For example,
`python3.12 -B -m casaubon catalog --edition zzz --e 'Urkunde 24' --lo anathemas`
finds `nicaea-before`. Replacing `--edition zzz` with `--edition=` gives
an error even though the later edition matches.

Each value, including those supplied with `--e` and `--lo`, must retain
at least one character after folding other than whitespace or a Unicode
format control (category `Cf`). A pasted zero width space (U+200B), zero
width joiner (U+200D) or byte order mark (U+FEFF) alone counts as blank.
Format controls alongside text match literally. Punctuation alone is valid.

```python
from casaubon import catalog

passages = catalog.load()
selected = catalog.search(passages, edition="Urkunde 24", locator="anathemas",
                          linked=True, passage_id="nicaea-before")
print(catalog.phrase_windows(selected, "ουκ ην", with_mapping=True))
print([p.id for p in catalog.search(passages, linked=False, locator="John 1:1,")])
```

Use `True`, `False` or `None` (either status) for `linked`. Invalid selectors
raise `ValueError` during iteration. IDs are checked against the supplied
finite iterable before other filters exclude passages. If you pass a subset,
an ID outside it is unknown. Exhaust the iterator to detect an absent ID.

## Search in order

```sh
python3.12 -B -m casaubon catalog --phrase 'προ προ' --gap 2 --context 1 --limit 10 --json
python3.12 -B -m casaubon catalog --phrase 'factum unius' --language la --case 01 --document 325 --grant '!created(word)' --context 1
python3.12 -B -m casaubon catalog --frequencies --l la
```

In `arius-ages` (Arius §3), the two occurrences of `πρὸ` in
`πρὸ χρόνων καὶ πρὸ` have two words between them. The first command
allows exactly two skips. With `--gap 1` there is no hit. A phrase
requires 1–8 whole words in order within one excerpt. Repeated terms
need distinct positions. The default requires adjacent words and
`--gap` allows 0–8 skipped words **in total**.

The [word index](../concordance/README.md) explains accent and case
folding, including final sigma. Punctuation uses none of the gap
allowance. The second search finds `factum, unius` at
`nicaea-latin[10:23]` with no gap. This [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
shares key `325` with the Greek profession and adds no independent grant.

* In both query and excerpt a letter starts a token and letters or marks
  continue it. Punctuation and digits separate words, as does the modifier
  letter apostrophe `ʼ` in phrase mode. Elision stays as written. There
  is no stemming or sentence boundary check.
* `--context` shows 0–50 words on each side (default 3), stopping at the
  first and last available tokens. Match and context keep intervening
  characters and omit punctuation outside their outer tokens.
* Language, document, defining case and exact direct grant filters apply
  together before phrase matching searches `excerpt` alone. Choose one
  search mode per command. In every mode `--l`, `--c` and `--g` mean
  `--language`, `--case` and `--grant`. The last command therefore gives
  the same listing as `--frequencies --language la`.
* Results follow catalog order, then lexicographic order of matched token
  positions. Overlaps and distinct interior choices with the same endpoints
  count separately. Use JSON to distinguish them. `--limit` accepts 1–1000
  hits (default 100) across all passages. A further hit triggers
  `Results truncated.` or JSON `"truncated": true`. No hits gives
  `No matching phrases.` or `{"hits": [], "truncated": false}`.

## Recover exact strings

Pass `phrase_windows` a finite collection of passages, optionally filtered
with `catalog.search`. It returns the same object as `--json`. Offsets
count Unicode code points from zero in the original excerpt and exclude
the end. Editing a transcription can move these positions.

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

In the Greek profession at Nicaea (`nicaea-son`), a search for `τωι` finds
`τῷ` at `[35:37]` only when `caseless=True` allows the written iota to
match the subscript. The switches `caseless`, `with_mapping` and
`excerpt_closure` default to `False` and accept only Python booleans.
Passing the string `"false"` raises `ValueError` naming the switch.

`phrase_windows` checks the integer bounds for `gap`, `context` and `limit`
in that order, then requires a `str` for `phrase` and checks the switches
before tokenizing or reading any passages. Even with an empty iterable,
`phrase=None` and `gap=9` together raise `ValueError` for `gap`. Correcting
the gap to zero exposes the `phrase` error.
