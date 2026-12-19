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
`!priorabsence(word)`. Search adds no grants, draws no inferences and
creates no Agda certificate.

Use `--with-mapping` only with `--phrase`. In JSON it adds a `mapping` object
to each hit. The passage `locator` and edition `url` identify the excerpt.
The local `reading` explains the interpretation. For the given `document`,
`grants` maps each linked signed formula to its registry locator. The Latin
example finds `john-word-la` (John 1:1, final clause), with `"document": null`
and `"grants": {}`. The Python equivalent is
`catalog.phrase_windows(catalog.load(), "Deus erat", with_mapping=True)`.
Omit the option for the original windows alone.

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
  separator. Elision stays as written. There is no expansion, stemming or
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
