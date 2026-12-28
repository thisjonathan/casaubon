# Trace a signed question offline

From the repository root, find a phrase and follow the mapped grant through a rule.
Open the resulting HTML file directly in a browser.
It needs no server, scripts or network. Edition addresses are plain text.

```sh
python3.12 -B -m casaubon catalog crucifixus
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --output passion.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --limit 5 --output cyril.html
python3.12 -B -m casaubon.argument_map Nestorius 'theotokos(mary)' --output title.html
python3.12 -B -m casaubon.argument_map Quicumque 'proceeds(spirit,word)' --limit 4 --output spirit.html
python3.12 -B -m casaubon.argument_map 325 Arius '!priorabsence(word)' --output conflict.html
python3.12 -B -m casaubon.argument_map none '!fusion' --local fusion --limit 1 --output trial.html
```

The CLI checks document keys before the formula. For example, with
`Leo29` and `suffered(divine,human)`, it reports the unknown key first.
The list below shows `Leo28` under `04-ephesus`. Correcting the key alone
reveals that `divine` names a nature where the formula requires a person.
With `word` as the subject, the map shows how Leo’s grant of crucifixion
supports suffering through the rule `cross`.

```sh
python3.12 -B -m casaubon list
python3.12 -B -m casaubon.argument_map Leo28 'suffered(word,human)' --output leo.html
```

The CLI validates the inputs before writing. It needs write access to the
output directory, where it writes the complete UTF-8 page to a temporary
file and closes it before replacing the named file. If validation, writing,
closing or replacement fails, the command reports the error on stderr and
exits with status 2. A saved map stays intact and a new destination stays
absent. The CLI removes failed temporary output.

Use an ordinary file for `--output`. The CLI follows symbolic links in the
directory path, including before `..`. A link at the final filename is
itself replaced, leaving its target untouched. The new map inherits the
temporary file’s permissions. This safeguard covers ordinary file errors
and cannot guarantee recovery after power loss or forced termination.

Tab to Query or Opposite and press Enter to jump to that panel. Tab and
Shift+Tab move between controls. Enter or Space toggles a rule or source.
On a wide screen the query appears on the left. At 320 pixels it comes first
in a single column. Rules start open.
Each source label gives the document key, locator and signed formula before
you open it. Expand the source to inspect its mapping and linked excerpts.

## Why does Cyril appear twice?

In `cyril.html`, both routes to suffering lead to **Cyril12 · Twelve Anathemas, 12**.
The [case reading](../../sources/04-ephesus/README.md#god-suffered) takes
both parts of the confession as direct grants. The first label ends in
`suffered(word,human)`. Under the rule `cross`, the second ends in
`crucified(word,human)`, the premise from which suffering also follows.
Recording only crucifixion would preserve the SUPPORTED verdict while
removing the direct route to suffering.

With `cyril.html` freshly opened, use this sequence and leave `cross` open.

```text
Tab Tab Tab Enter Space Tab Tab Enter Space
```

Enter opens each source and Space closes it. The two Tabs between sources
pass through `cross`. Both sources show the same `cyril-cross` transcription.
When crucifixion becomes the current ground, suffering moves to the list
of other editorial mappings. The query uses all five nodes and warns that further branches
are truncated. At `--limit 4`, only the first source control remains.
Its list still mentions crucifixion because the excerpt costs no nodes.

## What survives if we withhold the event?

Cyril’s confession names both suffering and crucifixion. If an editor records only the
crucifixion, the rule `cross` still establishes that the Word suffered
in the flesh. In this hypothetical map, the single remaining Cyril source
opens onto the same [`cyril-cross` transcription](../../sources/catalog.json#L126-L139).
The header identifies the withheld grant, and **Withheld** beside the
other mapping explains why the words about suffering supply no direct ground.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --output shorter.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --omit Cyril12 'crucified(word,human)' --output neither.html
```

Withholding both grants leaves the question OPEN because `cross` now
lacks its premise. Adding `--local 'suffered(word,human)'` to the second
command restores SUPPORTED on the reader’s authority alone. Even at
`--limit 1`, where the map cannot show the leaf, the verdict takes that
assumption into account.

Why does withholding the direct grant of suffering matter more in Gregory’s Letter 101?
The [catalog’s contrast of flesh and divinity](../../sources/catalog.json#L176-L189)
describes a capacity to suffer. The [registered reading](../../sources/12-gregory/case.json)
of the letter goes further and attributes the event. A reader who suspends
that attribution finds no crucifixion grant in this fragment to recover it.

```sh
python3.12 -B -m casaubon.argument_map Gregory101 'suffered(word,human)' --omit Gregory101 'suffered(word,human)' --output gregory.html
```

Human suffering is now OPEN. Changing only the query to
`suffered(word,divine)` gives OPPOSED, while `theotokos(mary)` remains
SUPPORTED. Removing the whole passage at “Ep. CI, attribution of the
passion and the Marian title” would also remove the signed denial and
the title. Withholding a grant changes one editorial decision and leaves
the passage available to support the others.

With the rules fixed, the [pooling theorem](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains why the shorter Cyril record preserves every conclusion even
when further grants enter the pool. What disappears is the direct ground
that the fuller record shares with the registered Gregory reading.
Pooling the two documents would obscure that loss if we looked only
at the verdict.

## Does the shorter confession still suffice without `cross`?

A reader can accept the crucifixion in Anathema 12 while declining to
infer suffering from it. In that case the words about suffering do work
that the second clause alone cannot do. The first map below keeps the
shorter record. The second asks what it still says about crucifixion.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output restricted.html
python3.12 -B -m casaubon.argument_map Cyril12 'crucified(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output premise.html
```

Both `restricted.html` and `neither.html` leave suffering OPEN, for
different reasons. In `neither.html` the dashed `cross` branch identifies
the missing premise. In `restricted.html` the header records the withheld
rule and its branch disappears. The premise remains SUPPORTED in
`premise.html`. Restoring the direct suffering grant by removing `--omit`
and its two arguments from the first command restores SUPPORTED even
without `cross`. This [trial of rule permissions](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
changes what a reader accepts, leaving Cyril’s wording fixed.

Pooling can conceal that dependence. Although Leo’s crucifixion grant
also loses its route to suffering, Cyril’s second letter (`431`) identifies
the child who suffered with the Word. Its two premises support the sole
remaining inference, `passion`. With both rules withheld the edited pool
leaves suffering OPEN.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output letter.html
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --without-rule passion --output both-withheld.html
```

## Inspect one passage with several grants

Open `spirit.html` and press Tab three times, then Enter. Scroll down to
`quicumque-spirit` and press Space to close the source when finished.
The [catalog](../../sources/catalog.json) maps “a Patre et Filio” distributively.
The **current ground** for this SUPPORTED query is `proceeds(spirit,word)`.
**Other editorial mappings** lists the remaining direct grants from this
excerpt in catalog order, here `proceeds(spirit,father)` and `!created(spirit)`.
Single-grant excerpts omit the list.

These mappings add no proof branches or nodes. The query uses four nodes
and its opposite uses three. The [collective reading](../../sources/13-procession/README.md)
could instead supply `jointorigin(spirit,father,word)`, enabling the blocked
`jointson` rule. Neither reading alone settles the number of principles.

## Jump from Nestorius to Opposite

Open a fresh `title.html` with focus at the start of the page. Leave both
rules open and use this sequence without pressing Home.

```text
Tab Tab Tab Tab Tab Enter Shift+Tab Shift+Tab Shift+Tab Enter
```

The first five Tabs visit Query, Opposite, `title`, `birth` and the Nestorius
grant. Enter expands the grant. Three presses of Shift+Tab return to the
Opposite link. Enter jumps to the panel and outlines it in blue.

At 320×800 in the tested browser, pressing Home immediately before the
reverse tabs could leave the focused panel off-screen. If you use Home,
let the page finish scrolling before you press Shift+Tab. That also worked
in this browser. The test gives no fixed delay to rely on elsewhere.

## Read the map

* **passion.html** shows SUPPORTED. Pick any numbered ground for a claim.
  A rule needs **all** its premise claims. [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm),
  Twelve Anathemas, 12, grants human suffering directly. In the same
  [mapping](../../sources/04-ephesus/case.json), 431 at Cyril II, union and
  birth, supplies personal identity and Cyril II, suffering, supplies the
  child's human suffering for `passion`. Under `cross`, the shared premise
  `crucified(word,human)` has two separate grants from Cyril12 and
  [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to
  Flavian, V, opening paragraph. Three final steps give four complete paths.
* **title.html** shows OPEN. Follow the dashed blocked rules `title` and
  `birth`. Nestorius at “Reply on impassibility and the Marian title” grants
  `god(word)` but leaves the required birth and identity premises unavailable.
  A blocked rule can coexist with another successful ground.
* **conflict.html** shows BOTH. The [Nicene mapping](../../sources/01-nicaea/case.json)
  gives the queried denial to [325](https://www.papalencyclicals.net/councils/ecum01.htm),
  Closing anathemas §2, and the affirmation to [Arius](https://www.newadvent.org/fathers/27021.htm),
  Church History I.4, close of letter. Each label evaluates its own signed formula.
* **trial.html** shows OPPOSED. Only the hypothetical opposite has a grant.
  Its panel says TRUNCATED because the root consumes the only node.

OPEN means neither sign follows within these fragments and rules. Missing
means this particular sign lacks support, including when its opposite follows.
A signed denial is separate from constructive exclusion of a derivation.
The map emits no certificates. [Agda](../../agda/README.md) checks emitted
contexts. Forward closure and backward certificates share the same inputs.

## Check where the reading matters

The [catalog](../../sources/catalog.json) entry
[leo-cross](https://la.wikisource.org/wiki/Epistola_ad_Flavianum) transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus”. Its local gloss reads
“And again the Son of God is said to have been crucified and buried.”
The [editorial reading](../../sources/04-ephesus/README.md#god-suffered)
identifies the Son with the Word and uses the contrast to select the human
respect. Only crucifixion is granted. The rule infers suffering. Reading
“is said” as mere report would remove Leo's route and leave Leo alone OPEN.
Granting suffering directly too would add a route. The larger pool stays
SUPPORTED either way. Only local files were consulted. External editions
are unconsulted references. Transcriptions and glosses add no grants.

In a fresh [dialogue](../dialogues/README.md) with no grants or readings,
try the pooled example.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

Expect AMBIGUOUS then SUPPORTED directly from Cyril12. Reduce to Leo in
another fresh session to isolate the inference.

```text
use Leo28
A read suffering flesh
A ? God suffered
```

Expect SUPPORTED by `cross`. Omit the first line for the OPEN baseline.

## API and bounds

```python
from pathlib import Path
from casaubon.argument_map import render

page = render("theotokos(mary)", ["431", "1994"], {"god(word)": "trial"}, limit=32)
Path("map.html").write_text(page, encoding="utf-8")
event = "suffered(word,human)"
shorter = render(event, ["Cyril12"], omissions=[("Cyril12", event)])
```

Here `render` returns a string. The caller’s direct `write_text` can
truncate an existing file on failure. Use the CLI for safe replacement.

Pass an explicit typed formula, ordered document keys and optionally one
hypothetical origin string per canonical signed local grant, as in
`Session.context`. The CLI also accepts `seven` or `none` and repeatable
`--local`. Repeated keys count once. Documents are pooled before inference.
For independent comparison generate one file per document.

The keyword-only `omissions` accepts an iterable of
`(document, signed_grant)` tuples. Repeat `--omit DOCUMENT SIGNED_GRANT`
for multiple withdrawals. Each pair must name a selected document and
one of its exact direct grants, including any leading `!`. Repeated pairs
count once. A withdrawal leaves other documents and local grants intact.

The keyword-only `without_rules` takes an iterable of registered names,
for example `render("suffered(word,human)", ["Leo28"], without_rules=["cross"])`.
Repeat `--without-rule NAME` for several rules. Unknown names fail validation
and repeated names count once. Both panels apply all grant and rule
withdrawals together across the pool before imposing the display limit.
Only rules still available to the reader can appear as blocked.

The default limit is 64 nodes **per sign**, adjustable from 1 to 256.
Count each occurrence of a claim, document grant, local grant or rule,
including blocked rules. Attached catalog text costs no additional nodes.
Expansion is depth first, with documents in selection order, then the local
grant, enabled rules and finally blocked rules in declaration order. Premises
follow rule order. Each panel reports TRUNCATED only when something was
omitted, possibly inside a rule. The bound applies to displayed occurrences,
leaving the full [provenance graph](../provenance/README.md), catalog validation
and verdict unchanged. Alternatives share a claim without multiplying out
proof combinations. Regenerate after changing inputs.

```sh
python3.12 -B -m unittest tests.test_argument_map
```
