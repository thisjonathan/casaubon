# Compare two source fragments offline

How can two proofs that the Word suffered in the flesh differ in their
grounds? Cyril’s twelfth anathema asks for a confession of both suffering
and crucifixion. In the opening paragraph of section V of Leo’s
Letter 28 to Flavian, the Son of God *is said* to have been crucified and buried.
How much of the confession can we recover from that attribution?

The atlas puts the same question to each passage separately. In
“God suffered · flesh”, the first place in `suffered(word,human)` names
the person who suffered and the second specifies in what respect.
Both documents yield **SUPPORTED**. The difference appears when we follow
each affirmation back to its *grant*, the premise the editor took from
the passage.

| Document | Grant in the displayed proof | How it establishes suffering | Transcription |
| --- | --- | --- | --- |
| `Cyril12` | `suffered(word,human)` | Direct grant | [cyril-cross](../../sources/catalog.json#L125-L140) |
| `Leo28` | `crucified(word,human)` | Derived by `cross` | [leo-cross](../../sources/catalog.json#L141-L155) |

Cyril’s Greek repeats σαρκὶ after each event. Taking both occurrences
to specify the human respect gives us **two** grants. The atlas shows
the direct proof of suffering because the interpreter keeps the first
proof it finds for each sign and records grants before applying rules.
If we ask about crucifixion instead, we find a direct grant on both
sides. The [rule that Leo needs](../../casaubon/corpus.py#L72-L73)
is thus available to Cyril too. Different displayed proofs can conceal
a common argument.

The harder choice comes with Leo’s *dicitur*. The catalog transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” from
[Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum). The words
quoted here leave the respect unspecified. The
[case notes](../../sources/04-ephesus/README.md#god-suffered) take it
from the contrast that follows, identify the Son with the Word and
read *dicitur* as licensing the attribution. If Leo merely reports
what others say, the sole grant falls away and suffering stays **OPEN**
in this fragment. Counting the subsequent language of suffering as
a separate assertion would keep the verdict but give Leo a direct
proof as well.

## What counts as evidence

Does the common argument survive if we replace the anathema with
Cyril’s second letter (`431`)? The [case mapping](../../sources/04-ephesus/case.json) grants the
suffering of Mary’s child in §2 and identifies the child with the Word
in the passage on union and birth. The [rule `passion`](../../casaubon/corpus.py#L70-L71)
changes the name of the sufferer while keeping the human respect.
Unlike the anathema, this letter as mapped supplies no crucifixion.
Although Cyril’s letter and Leo’s still yield **SUPPORTED**, Leo
supplies neither premise of `passion`. The two letters share no grant
from which to prove suffering.

The atlas opens with [the two letters at Ephesus](https://www.papalencyclicals.net/councils/ecum03.htm).
Cyril’s second letter and the reply attributed to Nestorius
(`Nestorius`) both deny suffering in the divine nature. That denial
answers a different question. For suffering in the flesh, the reply
as mapped lacks both premises of `passion` as well as the crucifixion
needed for `cross`. Neither sign follows here. This silence gives us
no two-person thesis.

The [Ephesus study](../studies/04-ephesus.md) follows the identification
of the child back to Mary’s title. The [study of common ground](../research/common-ground.md#can-the-last-step-predict-survival)
explains why comparing final steps alone can miss what two witnesses
could prove from the premises they share.

## Using the atlas offline

From the repository root with Python 3.10 or newer, the first command
writes the chart, replacing the file at the chosen path.

```sh
python3 -B -m casaubon.atlas --output atlas.html
python3 -B -m unittest tests.test_atlas tests.test_atlas_passages tests.test_reader_alignment tests.test_atlas_local
```

The command validates the catalog and renders the whole page before
opening a temporary file beside the destination. An invalid catalog
entry therefore takes precedence over a missing output directory.
The directory must already exist and allow file creation and replacement.
When a directory link precedes `..` in the path, the command follows
the link before moving up one directory.

The command replaces the destination atomically only after the stream
reports writing the full page and the temporary file closes successfully.
If the stream accepts only part of the page, the command reports a
short write with the actual and expected character counts. If publication
fails, the command names the destination on standard error and exits
with status 1. The previous atlas stays intact. On first publication,
the destination remains absent.

Cleanup covers even a failure between creating the temporary file and
opening it as a text stream. If another writer already owns the chosen
temporary name, the command leaves that file alone. After resolving
the reported problem, the same command can be run again.

The new page keeps the temporary file’s permissions (normally owner-only).
If the filename itself is a symbolic link, the page replaces the link
and leaves its target untouched. This guarantee requires a filesystem
with atomic replacement. Concurrent writers can overwrite each other’s
pages, and a successful exit does not guarantee durability after power loss.

Open the HTML file directly with JavaScript enabled. All data, styles and
code travel with it. Edition addresses are plain text. Regenerate after
changing a transcription, mapping or rule. The external editions linked
in this guide were not consulted.

### Follow a grant to the catalog

1. Keep **Reading or formula** on “God suffered · flesh”. Select
   `Cyril12` as **First document** and `Leo28` as **Second document**.
   Expand **Affirmation** in each panel.
2. Under Cyril’s direct grant of suffering, Tab past **Show uncovered
   leaves only** to **Transcriptions (1)** and press Enter or Space.
   Look for Greek · cyril-cross, Anathema 12, object of the required
   confession. On Leo’s side follow `cross` down to
   `crucified(word,human)`. Its **Transcriptions (1)** opens Latin ·
   leo-cross, V, opening paragraph.
3. Open **Passages and direct grants** on each side to compare the
   case locators with the catalog citations. Select
   `crucified(word,human)` as the shared question and reopen both
   affirmations. The same two excerpts now illustrate the same grant.

Each transcription gives the language, catalog ID, work, locator,
text and edition, with the local English gloss and reading labeled
separately. The [catalog](../../sources/catalog.json) links an excerpt
by document key and exact signed grant. Similar wording or even a
shared locator cannot establish a link. Catalog-only entries stay out
of the atlas. A missing link leaves the grant in force and adds no denial.

### From “not made” to a question about creation

Why does a question about creation lead to a clause about making?
At [Nicaea, Profession §1](../../sources/01-nicaea/case.json), the
[catalog](../../sources/catalog.json#L33-L62) reads οὐ ποιηθέντα as
denying creation of the Son. The Latin rendering *non factum* illustrates
the same editorial choice. If we withheld the identification of making
with creation, the remaining grants in this fragment would settle
neither sign of `created(word)`. The atlas displays the registered
reading and cannot withdraw a premise.

1. In a fresh atlas, choose `325` as **First document** and leave
   `Nestorius` as **Second document**. Open **Passages and direct grants**.
2. Under `!created(word)`, open **Transcriptions (2)** with Space.
   Greek · nicaea-son and Latin · nicaea-latin appear in place.
3. Tab to **Ask created(word)** and press Enter. The shared question
   becomes `created(word)`. Focus moves to the open **Denial** in
   the first panel. Its published answer is **OPPOSED**, with **1/1**
   direct grant leaves linked. Both texts illustrate one premise.
   The second fragment stays **OPEN** on this question.

The button selects the unsigned formula for both documents and opens
the grant’s sign only on the originating side. It preserves both trials
and resets disclosures and filters as a question change does. Even a
grant without a transcription has a button. For example, in `451`
the final confession’s `union` shares a locator with `!fusion`, yet
**Ask union** opens an affirmation with **0/1** linked leaves.

### Short manual check

1. Disconnect from the network and reload. Expect 431 and Nestorius side
   by side on a wide screen. Tab to the disclosures and press Enter or
   Space. For “God suffered · flesh” expect Person and Nature, SUPPORTED
   on the left and OPEN on the right. Expand Affirmation on both sides.
   Follow `passion` to Cyril's two locators. On the right inspect the
   missing premises for both `passion` and `cross`. Neither of Cyril’s
   two grants here has a transcription, so Tab goes from the expanded
   Affirmation straight to Denial.
2. Focus **Reading or formula**. If ArrowDown leaves the selection
   unchanged, try pressing `g` repeatedly. In the offline browser check,
   starting at flesh, successive presses selected divinity, no reading,
   `god(word)` and flesh again. Native selector behavior can vary.
   At divinity expand **Denial** on each side. Both should be OPPOSED
   by a direct grant. Select no reading for AMBIGUOUS.
   Try `suffered(child,human)` for a direct grant on the left, then
   `suffered(father,human)` for OPEN.
3. Change either document to 787. Select `suffered(icon,human)` for
   ILL-TYPED on both sides. The first argument requires Person and the
   icon has sort Image. Compare `honourreaches(icon,father)` (OPEN in
   787) with `honourreaches(icon,word)` (SUPPORTED by `honour`).
   The [case 08 reading](../../sources/08-images/README.md) instantiates
   the Definition on honour with one icon of Christ. Honour reaches
   its prototype, but the image cannot fill a person’s place.
4. Narrow the window to 320 CSS pixels. Check that the panels stack,
   long locators wrap and focus stays visible as you tab through controls.

### Try hypothetical grants

What would Leo’s premise change in the reply? The
[mapping](../../sources/04-ephesus/case.json#L25-L36) gives `Nestorius`
no crucifixion grant at “Reply on impassibility and the Marian title”.
The trial attributes nothing to the reply and imports no excerpt from Leo.

Reload with “God suffered · flesh” selected. Under **What if?** in the second
panel (`Nestorius`), select `crucified(word,human)` and press **Add grant**.
Where typeahead works, try Tab to the selector, `cru`, then Tab and Enter.
The published answer stays OPEN. **Changed answers** lists two changes
from OPEN to SUPPORTED, crucifixion and suffering. Expand the hypothetical
Affirmation to see the rule `cross` and its hypothetical premise.
Adding `!suffered(word,human)` gives BOTH because the denial leaves the
argument from crucifixion intact. The reply’s own denial concerns the
divine nature, so it cannot supply this hypothetical denial.

For either keyboard example, add crucifixion first and the denial
second. From **Add grant**, Shift+Tab returns to the selector, where
typing `!suffered(word,h` selects the denial in browsers with typeahead.
Press Tab and Enter to add it. With focus still on **Add grant**, try
one line below. Reset and rebuild the same pair before trying the other.

```text
Tab Tab Tab Enter    Remove !suffered(word,human)
Tab Tab Space        Remove crucified(word,human)
```

Removing the denial restores the two changes from OPEN to SUPPORTED.
Tab from the remaining button and press Enter to see how `cross` still
establishes suffering. Removing crucifixion instead leaves just one
change, from OPEN to OPPOSED for suffering. The published answer stays
OPEN in both trials.

Focus moves to the next removal button, or the preceding one if there
is no next button. Removing the last assumption returns focus to
**Hypothetical grant** and clears the trial results. **Reset trial**
clears all assumptions at once and restores the first menu option.
Neither action changes the other panel or closes published disclosures.

In a fresh [dialogue session](../dialogues/README.md)
(`python3 -B dialogue.py`), the four questions yield OPEN, SUPPORTED,
BOTH and OPEN again.

```text
N uses Nestorius
N read suffering flesh
N ? God suffered
push
N + crucified(word,human)
N ? God suffered
N - God suffered
N ? God suffered
pop
N ? God suffered
```

Each panel starts with its own document, even if both select the same key.
Changing the question retains signed choices. Switching documents clears
that panel's trial. Reloading starts fresh. Repeated selections count once.
Removing a duplicate leaves the document’s own grant and locator intact. A trial
grant can replace a derived step without changing the verdict. The list
counts changed verdicts once per typed formula, across all readings.
Ambiguous and ill-typed prompts have no verdict and cannot be added.

The menu offers both signs of each distinct valid atlas formula. There is
no free text, removal of published premises or pooling across panels.
The browser starts from the direct grants and selected assumptions, then
applies the finite rules in interpreter order until no sign is added.
It retains one proof per sign. Hypothetical leaves have no catalog links.
Coverage fractions and filters apply only to the published proofs.
Trials stay in memory and produce no transcript or Agda certificates.

### Isolate uncovered leaves

1. Choose `united` and first document `451`. Tab to Affirmation and
   press Enter. The local conclusion is derived. Two of its three direct
   grant leaves have transcriptions. Tab past **Show uncovered leaves only**
   and expand each **Transcriptions (1)** with Space.
2. Both `!fusion` and `!divided` lead to `chalcedon-natures` in the
   [catalog](../../sources/catalog.json), Final confession, four adverbs
   ([edition address](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
   The [local mapping](../../sources/05-chalcedon/case.json) grants the
   exclusions independently. Reading only the numerical count of natures
   would leave the rule without those premises. The same formal locator
   on `union` gives it no excerpt link.
3. Shift+Tab back to the checkbox and press Space. Only the path from
   `united` to `union` remains. SUPPORTED stays in force. Press Space
   again to restore both disclosures. Control names include the side,
   document and signed target. Each transcription control also identifies
   its place in the argument.

The fraction counts direct grant occurrences in this sign's selected proof.
One excerpt can cover several leaves. Conversely, the two witnesses to
`!created(word)` in `325` cover one leaf. Filtering that denial shows
“No uncovered leaves”. With zero links, as in the opening `431` affirmation,
all leaves are already visible on expansion and the checkbox is omitted.
A sign with no proof has no fraction, even if a blocked rule has some
available premises. A missing or invalid catalog stops generation.

The filter affects only the current sign and panel. Changing the document
resets that panel and changing the question resets both. Coverage measures
editorial links in this snapshot. It says nothing about completeness of
the historical record or alternative derivations.

## Scope and verification

The [generator](../../casaubon/atlas.py) discovers documents through the
registry. It uses the [interpreter](../../casaubon/dialogue.py) to elaborate
readings and compute each published closure separately, without personal
commitments or pooling. The shared selector keeps the question fixed
across documents. It includes the unsigned atoms of grants and rules,
all person and nature combinations for suffering and selected case 08
probes. Both signs are inspected for each valid atom.

Each available sign retains one proof. For an absent sign the page walks
all matching rules back to missing grants using the acyclic ground rules.
OPEN is relative to these inputs. A signed denial is distinct from a
constructive proof of impossibility. The [Agda backend](../../agda/README.md)
uses separate backward search over the same inputs. Agda checks emitted
contexts only. This page emits no certificates. The original
[case 04 dialogue](../../sources/04-ephesus/dialogue.txt) selects neither
`Cyril12` nor `Leo28`. The [graph explorer](../patterns/README.md)
asks a separate question about shared existential patterns.

The [tests](../../tests/test_atlas.py) exercise file generation, compare
the embedded results and proof edges with Python, and test a new document
with markup in its title and locator. The [passage tests](../../tests/test_atlas_passages.py)
compare the embedded index with catalog filters and check hostile text.
These tests do not run a browser.
