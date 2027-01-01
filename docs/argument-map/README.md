# Trace a signed question offline

In his twelfth anathema Cyril of Alexandria asks readers to confess
that the Word of God suffered in the flesh and was crucified in the
flesh. Which words would you underline to show that Cyril attributes
suffering to the Word? The first clause says it outright. The second
will serve too if we accept that crucifixion entails suffering.

The map lets us trace each argument back to its clause. By setting
aside the first clause we can see how much depends on the inference
from crucifixion. The cost of doing so comes into view when we look
for a second witness to suffering in a letter by Gregory of Nazianzus.

Both arguments lead to `suffered(word,human)`. Here `word` names the
person, God’s Son, and `human` says in what respect he suffered.
A *signed* question asks about an affirmation or a denial (marked
with `!`). For this question **Query** traces the affirmation and
**Opposite** traces `!suffered(word,human)`, the denial that the Word
suffered in his humanity. Asking about the denial reverses the panels.
Both panels pool the selected documents, so a rule can draw its
premises from different passages.

To follow Cyril’s two clauses on screen, run the `Cyril12` command
with `--limit 5` from the repository root and open `cyril.html`
directly in a browser. The first command below finds `crucifixus`
in the catalog. The rest write the maps used in this guide.
No server, scripts, or network are needed. Edition addresses are plain text.

```sh
python3.12 -B -m casaubon catalog crucifixus
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --output passion.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --limit 5 --output cyril.html
python3.12 -B -m casaubon.argument_map Nestorius 'theotokos(mary)' --output title.html
python3.12 -B -m casaubon.argument_map Quicumque 'proceeds(spirit,word)' --limit 4 --output spirit.html
python3.12 -B -m casaubon.argument_map 325 Arius '!priorabsence(word)' --output conflict.html
python3.12 -B -m casaubon.argument_map none '!fusion' --local fusion --limit 1 --output trial.html
```

The command line checks document keys before formulas. Given `Leo29`
and `suffered(divine,human)`, it reports the unknown key first.
Correcting it to `Leo28` (listed under `04-ephesus`) reveals that
`divine` names a nature where the formula requires a person.

```sh
python3.12 -B -m casaubon list
python3.12 -B -m casaubon.argument_map Leo28 'suffered(word,human)' --output leo.html
```

Tab and Shift+Tab move between controls. Press Enter on Query or Opposite
to jump to that panel. The query appears on the left on wide screens
and first in a single column at 320 pixels. Rules start open. Enter or
Space toggles a rule or source.

## Why does Cyril appear twice?

In `cyril.html` the **Query** panel gives two grounds for saying
that the Word suffered in the flesh. Either one suffices. The
**Opposite** panel marks the denial **Missing**. Since only the
affirmation follows, the map labels it **SUPPORTED** and the denial
**OPPOSED**. Both labels describe the same evidence.

Both grounds lead back to **Cyril12 · Twelve Anathemas, 12**.
The [case reading](../../sources/04-ephesus/README.md#god-suffered)
takes the content of the required confession as given. In both
clauses the editor takes σαρκὶ (in the flesh) to refer to Christ’s
humanity. Each clause thus supplies a premise, or *grant*.

Under **Ground 1 of 2**, the **Direct grant** ends in the very
formula we asked about, `suffered(word,human)`. We can underline
παθόντα, the word for suffering. **Ground 2 of 2** begins with
**Rule · cross**. A rule needs **all** the premises beneath it.
Here it needs just one, `crucified(word,human)`. The direct grant
under that premise takes us to ἐσταυρωμένον, the word for crucifixion.
The inference from this verb to suffering is ours.

With `cyril.html` freshly opened, use this sequence and leave `cross` open.

```text
Tab Tab Tab Enter Space Tab Tab Enter Space
```

Enter opens each source and Space closes it. The two Tabs between
sources pass through `cross`. Both sources show the same `cyril-cross`
transcription. **Current ground** tells us which grant the argument
uses at this point. When crucifixion is the current ground, suffering
appears under **Other editorial mappings** because it comes from the
same excerpt. Only crucifixion serves as a premise for `cross`.

Why does **Query** say **TRUNCATED** when we can see both grounds?
The claim, its direct grant, `cross`, the crucifixion claim, and that
claim’s grant fill all five places, or *nodes*. At the default limit
we also see a dashed branch for `passion`. This rule would let us
attribute the suffering of Mary’s child to the Word if we could
establish both that the child suffered in the flesh and that he was
the Word. The anathema as mapped supplies neither premise, so the
branch shows a **Blocked rule** and adds no third ground.

At `--limit 4` even the source under `cross` drops out of view.
The first source still lists crucifixion because the excerpt costs
no extra nodes. Both grants remain in force. To find out whether
we need both, we have to change what we accept from the passage.

## What survives if we withhold the event?

In `shorter.html` we withhold the direct grant of suffering but
keep the grant of crucifixion. The remaining source still shows the
full [`cyril-cross` transcription](../../sources/catalog.json#L126-L139).
The header names the omitted grant, and **Withheld** marks it in
the list of other mappings. Suffering remains SUPPORTED because
`cross` lets us infer what we no longer grant directly.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --output shorter.html
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --omit Cyril12 'crucified(word,human)' --output neither.html
```

Withholding both grants in `neither.html` leaves `cross` without
its premise. Suffering is OPEN because neither sign follows in this
fragment under these rules. Adding `--local 'suffered(word,human)'`
to the second command restores SUPPORTED on the reader’s authority
alone, even at `--limit 1` where the branch is hidden.

Cyril’s second clause gives us a reason to infer the event even
when we set aside his first. Can we do the same with Gregory of
Nazianzus’s Letter 101? The
[catalog’s contrast of flesh and divinity](../../sources/catalog.json#L176-L189)
describes Christ as *capable* of suffering in the flesh. The
[registered reading](../../sources/12-gregory/case.json) takes the
letter to say he *did* suffer. In `gregory.html` we suspend just
that attribution.

```sh
python3.12 -B -m casaubon.argument_map Gregory101 'suffered(word,human)' --omit Gregory101 'suffered(word,human)' --output gregory.html
```

Gregory’s fragment supplies no crucifixion grant, so human suffering
is now OPEN. Yet `suffered(word,divine)` is still OPPOSED and
`theotokos(mary)`, Mary’s title Mother of God, remains SUPPORTED.
Removing the whole passage at “Ep. CI, attribution of the passion and
the Marian title” would cost us both the denial of divine suffering
and the title.

With `cross` available, the shorter and fuller records of Cyril yield
the same conclusions. The [pooling theorem](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
says that with the rules fixed this remains true whatever grants we
add. Pooling Cyril and Gregory can therefore hide what the editor lost.
Only the fuller Cyril shares a direct grant of suffering with the
registered reading of Gregory.

## Does the shorter confession still suffice without `cross`?

Keep Cyril’s crucifixion clause but decline the inference to
suffering. The first map tests the conclusion and the second its premise.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output restricted.html
python3.12 -B -m casaubon.argument_map Cyril12 'crucified(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output premise.html
```

Both `neither.html` and `restricted.html` leave suffering OPEN.
In `neither.html` the **dashed branch** for `cross` marks a blocked rule.
We may use `cross` but lack evidence for crucifixion. In
`restricted.html` the header lists `cross` as withheld and its branch
disappears, although crucifixion remains SUPPORTED in `premise.html`.
This [trial of rule permissions](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
leaves Cyril’s wording fixed. Remove `--omit` and its two arguments
from the first command and Cyril’s first clause restores SUPPORTED.

The restriction also affects Leo. Neither witness can now establish
suffering from crucifixion. Yet in `letter.html` Cyril’s second letter
(`431`) says that Mary’s child suffered and identifies him with the
Word. The rule `passion` lets us name the Word as the sufferer.
Withhold that inference too and the edited pool leaves suffering OPEN.

```sh
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --output letter.html
python3.12 -B -m casaubon.argument_map Cyril12 Leo28 431 'suffered(word,human)' --omit Cyril12 'suffered(word,human)' --without-rule cross --without-rule passion --output both-withheld.html
```

## Inspect one passage with several grants

Does “a Patre et Filio” say that the Spirit proceeds from the Son?
The [catalog](../../sources/catalog.json) reads “from Father and Son”
distributively, taking “from” with each name separately. So
`proceeds(spirit,word)` is itself the **Current ground** for SUPPORTED.

In `spirit.html`, press Tab three times, then Enter. Scroll to
`quicumque-spirit`. **Other editorial mappings** lists
`proceeds(spirit,father)` and `!created(spirit)` in catalog order.
Neither is a premise for the Son’s part in procession. The list
adds no branches or nodes and disappears for single-grant excerpts.
The query uses four nodes and its opposite three. Press Space to
close the source.

Why is `jointson` blocked even though the answer is SUPPORTED?
That rule requires Father and Son to be named together as a joint
origin. A [collective reading](../../sources/13-procession/README.md)
could supply `jointorigin(spirit,father,word)` instead and enable
the inference. Neither reading alone settles the number of principles.

## Jump from Nestorius to Opposite

The reply attributed to Nestorius calls Mary Mother of Christ.
Does it rule out Mother of God? To look for a denial, open a fresh
`title.html` with focus at the top. Leave both rules open and avoid Home.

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

In **title.html** the Opposite panel offers no denial of Mary’s
title. The dashed branches under Query explain why the question
remains **OPEN**. At “Reply on impassibility and the Marian title”
Nestorius grants `god(word)`, but `title` also requires the Word’s
human birth from Mary. To infer it by `birth` we would need evidence
both that Mary bore the child in the flesh and that the child was the
Word. The selected reply supplies neither premise.

In **passion.html** the [mapping](../../sources/04-ephesus/case.json)
gives `passion` both premises from `431`. “Cyril II, union and birth”
supplies identity and “Cyril II, suffering” the child’s human suffering.
[Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm),
Twelve Anathemas, 12, grants suffering directly. Under `cross`,
either Cyril12 or [Leo28](https://www.newadvent.org/fathers/3604028.htm),
Letter 28 to Flavian, V, opening paragraph, supplies
`crucified(word,human)`. That choice explains why three final steps
give four complete paths to the affirmation in this SUPPORTED map.
The [provenance guide](../provenance/README.md) compares the proofs.

Was there ever a time when the Son did not exist? In **conflict.html**
the query takes the negative side. The [Nicene mapping](../../sources/01-nicaea/case.json)
assigns `!priorabsence(word)` to
[325](https://www.papalencyclicals.net/councils/ecum01.htm), Closing
anathemas §2, and the affirmation to [Arius](https://www.newadvent.org/fathers/27021.htm),
Church History I.4, close of letter. **BOTH** records their disagreement
in the pool.

Each label evaluates its own signed formula. In **trial.html** the
reader alone grants `fusion`, so the query `!fusion` is **OPPOSED**.
The opposite panel says TRUNCATED because the claim itself uses the
only node. **Missing** means that particular sign lacks support, even
when its opposite follows.

A signed denial is a claim we can argue for. Constructively ruling out
every derivation of a claim takes a separate proof. Forward closure
and backward certificate search use the same grants and rules.
[Agda](../../agda/README.md) checks the emitted contexts. The map
emits no certificates.

## Check where the reading matters

The [catalog](../../sources/catalog.json) entry
[leo-cross](https://la.wikisource.org/wiki/Epistola_ad_Flavianum) transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus”. Its local gloss reads
“And again the Son of God is said to have been crucified and buried.”
Does “is said” commit Leo to the attribution? The
[editorial reading](../../sources/04-ephesus/README.md#god-suffered)
takes it to do so, identifies the Son with the Word and uses Leo’s
following contrast with divinity to locate the crucifixion in his
humanity. Only crucifixion is granted, leaving `cross` to infer
suffering. Reading “is said” as mere report would leave Leo alone
OPEN. Taking the following words about suffering as a direct
assertion too would add a route. The larger pool stays SUPPORTED
either way.

Transcriptions and glosses add no grants. Only local files were
consulted. The edition links are for reference.

To isolate Leo’s contribution, begin with the pool in a fresh
[dialogue](../dialogues/README.md) with no grants or readings.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

“God suffered” is AMBIGUOUS until we specify in what respect.
Choosing flesh gives SUPPORTED directly from Cyril12. Now try Leo
alone in another fresh session.

```text
use Leo28
A read suffering flesh
A ? God suffered
```

Here SUPPORTED depends on `cross`. Omit the first line and the
same question is OPEN.

## API and bounds

```python
from pathlib import Path
from casaubon.argument_map import render

page = render("theotokos(mary)", ["431", "1994"], {"god(word)": "trial"}, limit=32)
Path("map.html").write_text(page, encoding="utf-8")
event = "suffered(word,human)"
shorter = render(event, ["Cyril12"], omissions=[("Cyril12", event)])
```

`render` returns a string. The caller’s direct `write_text` can
truncate an existing file on failure. For safe replacement, use
the command line (`CLI`) with an ordinary file for `--output`.

The CLI validates inputs before writing and needs write access to
the output directory. It writes the complete UTF-8 page to a temporary
file there and closes it before replacing the destination. If validation,
writing, closing or replacement fails, the CLI reports the error on
stderr, exits with status 2 and removes failed temporary output.
A saved map stays intact and a new destination stays absent.

The CLI follows directory links even before `..`. A symbolic link at
the final filename is itself replaced, leaving its target untouched.
The map inherits the temporary file’s permissions. This safeguard
covers ordinary file errors. Recovery after power loss or forced
termination cannot be guaranteed.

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
leaving the full provenance graph, catalog validation and verdict unchanged.
Alternatives share a claim without multiplying out proof combinations.
Regenerate after changing inputs.

```sh
python3.12 -B -m unittest tests.test_argument_map
```
