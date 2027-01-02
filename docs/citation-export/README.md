# What does “not made” deny?

The [Nicene profession](../../sources/01-nicaea/README.md) contrasts
begetting with making. Can an editor cite “not made” as evidence that
the Word was never created?

On the citation card for [`nicaea-son`](../../sources/catalog.json),
the **Transcription** gives *οὐ ποιηθέντα* and the English **Gloss**
gives “not made”. The word *creation* first appears in the
**Editorial reading**. We can quote the gloss as it stands. If we
write that the council denied the creation of the Word, we owe the
reader an account of how we got from “made” to “created”.

Two choices connect the gloss to the claim. The editor identifies the Son with
the Word and understands making here as creation. That is why [Profession §1,
document 325](../../sources/01-nicaea/case.json) records `!created(word)`,
where `!` marks a denial.

The export calls this a **Direct grant** because the proof starts from it. A
reader can therefore question the editor’s interpretation even when the proof
is straightforward. Since the fragment supplies only the denial, the answer to
`created(word)` is **OPPOSED**.

The cards for the
[Greek text](https://www.fourthcentury.com/urkunde-24/) and the
[Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm)
both point to Step 1. The Latin *non factum* in `nicaea-latin` renders
the same clause, so the two excerpts document a single step in this
proof. We consulted only the local catalog, glosses, and mappings.
The edition links are for further review.

We can accept both transcriptions yet hesitate to equate making with
creating. Dropping the Latin citation would leave the premise in place.
If instead we withhold the denial itself, the remaining Nicene premises
yield neither an affirmation nor a denial of creation. The question
would then be **OPEN** in this fragment.

## Export one question

The first command finds the Greek phrase in the catalog. The second
uses the document key `325` from that result and asks whether the Word
was created, `created(word)`. Run the commands from the repository root
with Python 3.10 or newer (the examples use `python3.12`). They write
UTF-8 to standard output. Shell redirection creates or replaces the
named files.

```sh
python3.12 -B -m casaubon catalog 'οὐ ποιηθέντα'
python3.12 -B -m casaubon.citation_export 325 'created(word)' --html > nicaea.html
python3.12 -B -m casaubon.citation_export Leo28 'suffered(word,human)' > leo.txt
python3.12 -B -m casaubon.citation_export 431 'theotokos(mary)'
python3.12 -B -m casaubon.citation_export Nestorius 'theotokos(mary)'
```

The search finds only the Greek, yet `nicaea.html` includes the Latin
too. The first card explains the verdict. **Question** marks
`created(word)` as absent in this fragment, while **Opposite** points
to Step 1, `!created(word)`. The exporter looks up that denial in
document `325`, so it finds both excerpts even though only one contains
the Greek search phrase.

The last two commands ask whether Mary may be called Mother of God.
In `431`, three direct grants support the title through `birth` and
`title`. Each grant is **UNCOVERED** because no catalog excerpt links
that document to that signed premise. In `Nestorius`, **OPEN** means
neither sign follows under the rules for this fragment. There is no
proof to annotate and no verdict on what the author held elsewhere.

## What can a reader cite for suffering?

The third command writes the argument from Leo’s letter to `leo.txt`.
On the `Leo28`
excerpt card, **Question** names suffering while
**Direct grant** names crucifixion. In
[Leo’s letter to Flavian](../../sources/04-ephesus/README.md#god-suffered),
V, opening paragraph, *crucifixus dicitur* says the Son “is said to
have been crucified”. In [`leo-cross`](../../sources/catalog.json)
the editor identifies the Son with the Word and draws the qualification
“in His weak human nature” from the following contrast. This gives Step 1,
`crucified(word,human)`. Step 2 infers suffering by the rule `cross`.
The burial mentioned in the gloss plays no part in that inference.

In [Cyril’s Anathema 12](../../sources/04-ephesus/case.json), the editor
reads *παθόντα σαρκὶ* as a direct confession of suffering in the flesh.
Recording only crucifixion would preserve the conclusion but hide
Cyril’s explicit words. The export therefore cites his direct grant.

[Constantinople II, Anathema 10](../../sources/06-one-nature/case.json)
shares Leo’s premise and inference under the registered reading.
Its premise remains **UNCOVERED**. Copying Leo’s Latin into that gap
would give the council another witness’s words.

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

The exporter takes one exact document key and one [typed formula](../terms/README.md),
with a leading `!` for denial. Like `python3.12 -B -m casaubon source`,
it starts from that document’s grants, without speaker commitments or
pooling. It applies the rules in registry order until nothing new
follows. This *forward closure* keeps the first proof of each sign,
which is why Cyril’s direct grant takes precedence over `cross`.

The exporter visits the question before its opposite and numbers
premises before inferences. A repeated signed claim keeps its number
within the export. Each direct grant lists its excerpts in catalog
order. The [argument map](../argument-map/README.md) shows alternatives
and blocked rules. Neither export format fetches an edition or supplies
text for a missing link.

The Python interface omits the final newline. Each call reads the local
catalog afresh. For two copies, `render_pair` selects the proof and
excerpts once and returns two Unicode strings in the order
`(plain text, standalone HTML)`. Both include the full selection.
This example writes both as UTF-8 in the current directory, replacing
files of the same names.

```python
from pathlib import Path
from casaubon.citation_export import render, render_pair

text, page = render_pair("Leo28", "suffered(word,human)")
Path("leo.txt").write_bytes(text.encode("utf-8"))
Path("leo.html").write_bytes(page.encode("utf-8"))

denial = render("325", "!created(word)")
direct = render("Leo28", "crucified(word,human)", html=True)
```

The call that assigns `denial` asks about `!created(word)` itself.
Step 1 now answers **Question**, so the verdict changes from **OPPOSED**
to **SUPPORTED** with exactly the same evidence.

Step 1 establishes the denial. A constructive proof that no affirmation
follows requires a separate argument. The exporter
issues no certificate. Backward certificate search uses the same grants
and rules as forward closure, and [Agda](../../agda/README.md) checks
the proofs in the emitted contexts. For the
[Defender’s original question](../../sources/01-nicaea/dialogue.txt#L10),
the [crosswalk](../crosswalk/README.md) locates both proofs in the
bundled certificate.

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
