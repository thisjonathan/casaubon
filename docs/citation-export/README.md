# What does “not made” deny?

The [Nicene profession](../../sources/01-nicaea/README.md) contrasts
begetting with making. A reader looking for the predicate `created(word)`
in the Greek encounters a choice. The [catalog](../../sources/catalog.json)
gives “not made” for *οὐ ποιηθέντα* in `nicaea-son`. To answer the question
about creation, the editor takes making here to mean creating and identifies
the Son with the Word. That decision supplies the signed denial
`!created(word)` at [Profession §1, document 325](../../sources/01-nicaea/case.json).
Hence the answer to the affirmative question is **OPPOSED**.

The [Greek text](https://www.fourthcentury.com/urkunde-24/) and the
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
have separate citation cards. Both point back to Step 1 because *non factum*
in `nicaea-latin` renders the same clause. If an editor left the relation
between making and creating undecided, retaining every other Nicene grant
but withholding this denial, neither sign would follow. That hypothetical
reading would leave the question **OPEN** even with both transcriptions
in view. Only the local catalog, glosses and mappings were consulted here.
The external addresses identify sources for further review.

## Export one question

From the repository root, these commands write UTF-8 to standard output.
Shell redirection creates or replaces the named files.

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon.citation_export 325 'created(word)' --html > nicaea.html
python3.12 -B -m casaubon.citation_export Leo28 'suffered(word,human)' > leo.txt
python3.12 -B -m casaubon.citation_export 431 'theotokos(mary)'
python3.12 -B -m casaubon.citation_export Nestorius 'theotokos(mary)'
```

In Leo’s [letter to Flavian](../../sources/04-ephesus/README.md#god-suffered),
V, opening paragraph, the catalog links `leo-cross` to crucifixion.
The editorial reading supplies the human respect. Step 2 invokes the rule
`cross` to infer suffering from Step 1. Citing the Latin alone for Step 2
would obscure the inference.

The last two commands distinguish a gap in transcription from a gap in
the argument. In `431`, three direct grants support the title through
`birth` and `title`, although each grant is **UNCOVERED**. No catalog entry
links that document and signed premise. In `Nestorius`, **OPEN** means
neither sign follows in this fragment under the registered rules. There
is no proof leaf to annotate. A missing proof says nothing about what
the author maintained elsewhere.

## Read the proof

The exporter accepts one exact document key and one [typed formula](../terms/README.md),
including a leading `!` for denial. It uses the same forward closure as
`python3.12 -B -m casaubon source`, with no speaker commitments or pooled
documents. It visits the question and its opposite in order, keeping one
proof per available sign. Premises precede their inference and a repeated
signed claim keeps its number. Every linked passage appears in catalog
order within its step. The finite proof and its excerpts are printed in
full. The [argument map](../argument-map/README.md) also shows alternatives
and blocked rules.

The Python interface returns the same content without the final newline.

```python
from casaubon.citation_export import render

text = render("325", "!created(word)")
page = render("Leo28", "suffered(word,human)", html=True)
```

Step numbers belong to this export. A signed denial differs from a
constructive proof that no derivation exists. Backward certificate search
and forward closure share grants and rules. [Agda](../../agda/README.md)
checks emitted contexts. The exporter issues no certificate. For the
[Defender’s original question](../../sources/01-nicaea/dialogue.txt#L10),
the [crosswalk](../crosswalk/README.md) locates the bundled answer.

## Reproduce the print specimen

```sh
python3.12 -B -m casaubon.citation_export 325 'created(word)' --html > nicaea.html
python3.12 -B -c 'import hashlib, pathlib; print(hashlib.sha256(pathlib.Path("nicaea.html").read_bytes()).hexdigest())'
```

The recorded operator review of the original candidate used the exact
CLI bytes including the final newline. Their SHA-256 was
`268400e82b60e2c9afdf3e27858bd33c368c8a515117ea0b6f77df61a3011eee`.
The operator printed offline through Chrome 159.0.8154.108 with JavaScript
off, headers and footers disabled and zero network requests. A4 and Letter
each produced three pages. The operator inspected all six pages and found
the proof, Greek and Latin separate, unclipped and legible, with complete
URLs and signed step references.

To compare, open the matching file offline, disable headers and footers
and preview each paper size. Check the opposite on page one against
`Step 1 · !created(word)` on both excerpt pages, then compare the edition
addresses and locators with the catalog. Each excerpt starts a new print
page. Longer proofs, fonts and printer settings can change pagination.

The current screen check used the same digest at 780 × 1000 and 320 × 800
in the offline browser. Page Down and End exposed the two transcriptions
and their wrapping URLs without horizontal overflow or blocked requests.
This check did not independently repeat the operator’s print review.
