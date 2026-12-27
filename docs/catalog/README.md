# Phrase windows in the historical catalog

Run these commands offline from the repository root. Compare the readings
beside the two Greek hits, then ask each document the same typed question.

```sh
python3.12 -B -m casaubon catalog --phrase 'ουκ ην' --with-mapping
python3.12 -B -m casaubon catalog --phrase 'Deus erat' --with-mapping --json
python3.12 -B -m casaubon source Arius 'priorabsence(word)'
python3.12 -B -m casaubon source 325 'priorabsence(word)'
```

Both [local transcriptions](../../sources/catalog.json) contain **οὐκ ἦν**.
The phrase occupies `arius-before[51:57]` in [Arius, Letter to Eusebius
§4](https://www.fourthcentury.com/urkunde-1/) and `nicaea-before[16:22]`
in [Nicaea I, closing anathemas, second reported
proposition](https://www.fourthcentury.com/urkunde-24/). The links identify
the catalog editions. Search reads only the checked-in excerpts.

The match and context show the transcription. The optional **excerpt mapping**
applies to the whole excerpt, even with `--context 0`. Its direct grants
can concern words outside the match. To read the full excerpt and its
separate English gloss, run `python3.12 -B -m casaubon catalog nicaea-before`.

Taking both Greek occurrences as assent would give the same sign twice.
The [case mapping](../../sources/01-nicaea/case.json)
isolates the first alternative in Arius and takes the second passage as
a quotation under condemnation. The short quotation omits that framing.
The typed question returns `SUPPORTED` for `Arius` and `OPPOSED` for `325`.
Each answer uses a direct grant. The second grant is a signed denial,
`!priorabsence(word)`. Displaying the mapping alone draws no inferences.

Use `--with-mapping` only with `--phrase`. In JSON it adds a `mapping` object
to each hit. The passage `locator` and edition `url` identify the excerpt.
The local `reading` explains the interpretation. For the given `document`,
`grants` maps each linked signed formula to its registry locator. The Latin
example finds `john-word-la` (John 1:1, final clause), with `"document": null`
and `"grants": {}`. The Python equivalent is
`catalog.phrase_windows(catalog.load(), "Deus erat", with_mapping=True)`.

## Ask a signed question about each hit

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

Use `--question` only with `--phrase`. Supply a canonical signed formula as
for `--grant`. The question annotates hits without filtering them. Direct
checks both signs against the **entire excerpt’s grants** without applying
rules, even at zero context. Document checks the full forward closure of
that key alone, including registry grants outside the search results.
Documents are never pooled. OPEN is relative to the selected fragment.
It means neither sign was found in that scope. A signed denial supplies
evidence for the negative literal. These computations produce no certificates.

```python
from casaubon import catalog

result = catalog.phrase_windows(catalog.load(), "ουκ ην", question="created(word)")
for hit in result["hits"]:
    q = hit["question"]
    print(hit["id"], q["direct"], q["key"], q["document"])
```

Python and JSON add the same `question` object per hit. It echoes `claim`
and reports `direct` and `document` as SUPPORTED, OPPOSED, BOTH or OPEN.
For unlinked excerpts `key` and `document` are null in JSON (`None` in Python).
For each available document sign, `grounds` gives one `origin` and its
immediate `premises` (empty for a document grant). Use `--with-mapping`
to see the editorial reading and excerpt grants alongside the answers.
Omit the option for the original windows alone.

## Check edition URLs offline

Run `python3.12 -B -m casaubon check` to validate every passage.
`catalog.load()` checks each edition URL against the
[registry’s HTTPS authority rules](../registry/README.md#check-a-source-link).
Use an ASCII hostname with nonempty labels, canonical dotted decimal IPv4
or bracketed IPv6. Omit credentials. An explicit port must have one to
five ASCII digits and a value of 1–65535. Whitespace and backslashes
are forbidden anywhere in the URL. Errors identify the file and one-based
entry number.

The loader keeps the exact spelling, including host case, explicit ports
and Unicode path text. It never fetches the edition, checks DNS or verifies
that a path, query or fragment identifies the quoted passage.

## Find a Greek iota subscript written out

The loader checks that each excerpt is already in NFC. It keeps the
transcription as supplied. For comparison only, `catalog.fold` (also
available as `casaubon.matching.fold`) decomposes to NFD, drops characters
with nonzero combining class, then casefolds. This groups final and medial
sigma and ignores Latin accents. The concordance uses that key for
`word`. Occurrence forms, phrase tokens and context come from the original
excerpt. Use their offsets on that excerpt, since folding can change length.

```python
from casaubon.matching import fold

assert fold("φύσις") == fold("ΦΥΣΙΣ")
assert fold("DÉUS") == "deus"
assert fold("τῷ") == "τω" != fold("τωι")
```

Uppercasing `τῷ` can turn its subscript into a separate iota in `ΤΩ͂Ι`.
Default lookup ignores the subscript but keeps a written iota. Use
`--expand-iota` to match either spelling.

```sh
python3.12 -B -m casaubon catalog --expand-iota --phrase 'ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ' --with-mapping --json
python3.12 -B -m casaubon catalog --expand-iota --word 'ΤΩ͂Ι' --document 325
python3.12 -B -m casaubon catalog --expand-iota 'γεννηθη ἤτοι ΚΤΙΣΘΗΙ'
```

The phrase returns only `nicaea-son[25:43]`, **ὁμοούσιον τῷ πατρὶ**.
The two grants belong to the whole profession excerpt. The reading of
“made” as creation links `!created(word)` to words before the match.
The word search keeps `τῷ` at `[35:37]` under the usual key `τω`.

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

The first command leaves just `nicaea-before[16:22]`. The passage locator
is “Closing anathemas, second reported proposition”. The grant locator
“Closing anathemas §2” belongs to the registry. Only the former is searched
by `--locator`. The last command finds `john-word-la`. The comma keeps
“John 1:1,” distinct from “John 1:14,” in a substring search.

All filters must hold on the same passage. They apply before substring,
word, frequency or phrase results are produced, including before the phrase
limit. Omit a filter to leave that field unrestricted.

* `--edition` searches the edition label only, excluding the URL. It and
  `--locator` trim surrounding spaces and ignore case and accents like the
  positional query. Punctuation and interior spacing matter. Neither parses
  references or follows links. Every occurrence, including `--e` and `--lo`,
  must contain at least one character after folding that is neither whitespace
  nor a Unicode format control (category `Cf`). A pasted zero width space
  (U+200B), zero width joiner (U+200D) or byte order mark (U+FEFF) alone
  therefore gives a blank selector error. Format controls still match
  literally alongside text, and punctuation alone is a valid search.
  If all occurrences are valid, the last value for each field wins. For example,
  `python3.12 -B -m casaubon catalog --edition zzz --e 'Urkunde 24' --lo anathemas`
  finds `nicaea-before`. Replacing `--edition zzz` with `--edition=` gives
  an error even though the later edition matches.
* Choose at most one of `--linked` and `--unlinked`. A linked passage has
  a document key, even if its list of direct grants is empty.
* `--id` requires a complete, case-sensitive passage ID. For example,
  `--id john-spirit --unlinked --json` succeeds with `[]` because
  `john-spirit` has key `John1526`. An unknown ID such as `--id john`,
  a blank field selector or conflicting link flags give an error on stderr
  and a nonzero exit. A nonblank substring absent from the field simply
  gives the usual empty result for that mode.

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

* Supply 1–8 whole words in order within one excerpt. The default requires
  adjacent tokens. `--gap` permits 0–8 skipped words **in total**. In
  `arius-ages` (Arius §3), `πρὸ χρόνων καὶ πρὸ` needs two. With `--gap 1`
  there is no hit. Repeated terms require distinct positions.
* The [word index](../concordance/README.md) explains accent and case
  folding, including final sigma. In both query and excerpt a letter starts
  a token and letters or marks continue it. Punctuation and digits separate
  words. Phrase mode also treats the modifier letter apostrophe `ʼ` as a
  separator. Elision stays as written. There is no stemming or
  sentence boundary check. The comma in `nicaea-latin[10:23]` (`factum, unius`)
  consumes no gap. This [Latin profession, clause on the Son](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
  shares key `325` with the Greek profession and adds no independent grant.
* `--context` takes 0–50 words on each side (default 3), clipped at the
  first and last available tokens. Match and context keep all intervening
  characters and omit punctuation outside their outer tokens.
* Language, document, defining case and exact direct grant filters apply
  together before matching. Only `excerpt` is searched. Use one search
  mode per command. The existing spellings `--l`, `--c` and `--g` still mean
  `--language`, `--case` and `--grant` in every mode. The last example gives
  the same frequency listing as `--frequencies --language la`.
* Results follow catalog order, then lexicographic order of matched token
  positions. Overlaps and distinct interior choices with the same endpoints
  count separately. Use JSON to distinguish them. `--limit` accepts 1–1000
  hits (default 100) across all passages. A further hit triggers
  `Results truncated.` or JSON `"truncated": true`. No hits gives
  `No matching phrases.` or `{"hits": [], "truncated": false}`.

## Recover exact strings

The Python API returns the same object as `--json`. Pass finite passages,
optionally filtered with `catalog.search`. Offsets count Unicode code points
from zero in the original excerpt and exclude the end. Editing a transcription
can move these positions.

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

Here the match spans `[7:25]`, the two requested tokens span `[7:10]`
and `[22:25]`, and the context spans `[0:32]`. Only the two requested
words appear in `tokens`.
