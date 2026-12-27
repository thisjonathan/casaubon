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

The last two commands distinguish a gap in transcription from a gap in
the argument. In `431`, three direct grants support the title through
`birth` and `title`, although each grant is **UNCOVERED**. No catalog entry
links that document and signed premise. In `Nestorius`, **OPEN** means
neither sign follows in this fragment under the registered rules. There
is no proof leaf to annotate. A missing proof says nothing about what
the author maintained elsewhere.

## What can a reader cite for suffering?

In [Leo’s letter to Flavian](../../sources/04-ephesus/README.md#god-suffered),
V, opening paragraph, *crucifixus dicitur* gives the reader a verb of
crucifixion. The local reading of [`leo-cross`](../../sources/catalog.json)
identifies the Son with the Word and draws the human respect from the
following contrast. That yields `crucified(word,human)` at Step 1.
Although the gloss also mentions burial, the inference to suffering
depends only on crucifixion. Step 2 names the rule `cross` and points
back to that premise.

Why keep the step reference when the conclusion is already on the card?
In [Cyril’s Anathema 12](../../sources/04-ephesus/case.json), the editor
reads *παθόντα σαρκὶ* as a direct confession of suffering in the flesh.
Recording only crucifixion would still yield suffering, but would hide
what those words contribute to the argument. The selected proof therefore
ends at Cyril’s direct grant. Conversely, [Constantinople II, Anathema 10](../../sources/06-one-nature/case.json)
uses the same premise as Leo under the registered reading. Its card can
share Leo’s inference while remaining **UNCOVERED**. Quoting Leo’s Latin
there would give the council another witness’s words.

## When a copied claim fails

In the first command below, the comma leaves the person who suffered
unspecified. The second restores the subject of Leo’s claim.

```sh
python3.12 -B -m casaubon.citation_export Leo28 'suffered(,human)'
python3.12 -B -m casaubon.citation_export Leo28 'suffered(word,human)'
```

The first diagnostic ends with `[empty argument: '']`. If a zero-width
space or a line feed splits `word`, the message shows `wo\u200brd` or
`wo\nrd` on one line. In both text and HTML mode the command checks the
document key first. An unknown key or an invalid claim sends the error
to standard error and exits with status 2, leaving standard output empty.
Shell redirection can still truncate an existing file before the check.
The Python functions `render` and `render_pair` raise the original
`SortError` for an invalid formula and `ValueError` for an unknown key.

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
For a reading copy and a print copy, `render_pair` selects the proof and
linked passages once. It returns two Unicode strings in the order
`(plain text, standalone HTML)`. This example writes both as UTF-8 in
the current directory, replacing files of the same names.

```python
from pathlib import Path
from casaubon.citation_export import render, render_pair

text, page = render_pair("Leo28", "suffered(word,human)")
Path("leo.txt").write_bytes(text.encode("utf-8"))
Path("leo.html").write_bytes(page.encode("utf-8"))

denial = render("325", "!created(word)")
direct = render("Leo28", "crucified(word,human)", html=True)
```

Both interfaces use the registered direct grants first. When several
rules could supply the same sign, closure keeps the first derivation
it finds in successive passes through the rules in registry order.
Each call reads the local catalog afresh. Neither format fetches an
edition or supplies text for a missing link.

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
