# Compare two source fragments offline

From the repository root with Python 3.10 or newer, choose an output path.
The generator replaces that file.

```sh
python3 -B -m casaubon.atlas --output atlas.html
python3 -B -m unittest tests.test_atlas tests.test_atlas_passages
```

Open the HTML file directly with JavaScript enabled. All data, styles and
code travel with it. Edition addresses are plain text. Regenerate after
changing a transcription, mapping or rule. The [graph explorer](../patterns/README.md)
and [dialogue commands](../dialogues/README.md) remain separate.

## Short manual check

1. Disconnect from the network and reload. Expect 431 and Nestorius side
   by side on a wide screen. Tab to the disclosures and press Enter or
   Space. For “God suffered · flesh” expect Person and Nature, SUPPORTED
   on the left and OPEN on the right. Expand Affirmation on both sides.
   Follow `passion` to Cyril's two locators. On the right inspect the
   missing premises for both `passion` and `cross`.
2. Use the reading selector's arrow keys. Choose divinity and expand
   Denial on each side. Both should be OPPOSED by a direct grant.
   Select no reading for AMBIGUOUS. Try `suffered(child,human)` for a
   direct grant on the left, then `suffered(father,human)` for OPEN.
3. Change either document to 787. Select `suffered(icon,human)` for
   ILL-TYPED on both sides. The first argument requires Person and the
   icon has sort Image. Compare `honourreaches(icon,father)` (OPEN in
   787) with `honourreaches(icon,word)` (SUPPORTED by `honour`).
4. Narrow the window to 320 CSS pixels. Check that the panels stack,
   long locators wrap and focus stays visible as you tab through controls.

## Follow a grant to the catalog

Expand Affirmation or Denial. At a direct grant, Tab to **Transcriptions**
and press Enter or Space. The number counts linked excerpts. Each shows
the language, catalog ID, work, locator, transcription and edition, with
the local English gloss and reading labeled separately.

* Select `created(word)` and document `325`. Open Denial and then
  Transcriptions. The Greek `nicaea-son` and Latin `nicaea-latin` illustrate
  the same `!created(word)` grant at Profession §1. The Latin rendering
  contributes no additional premise. Both also illustrate
  `sameessence(word,father)`. Switch that question from `325` to `362`
  to see a direct grant with no linked transcription.
* On “God suffered · flesh”, compare `Leo28` and `Cyril12`. Open both
  affirmations. Follow Leo’s `cross` step to `crucified(word,human)`
  and expand `leo-cross` (Letter 28, V, opening paragraph). Cyril’s
  `cyril-cross` (Anathema 12) illustrates the direct suffering grant.
  The [case guide](../../sources/04-ephesus/README.md#god-suffered)
  explains why treating Leo’s words as a report alone would leave
  suffering open in that fragment.

The [catalog](../../sources/catalog.json) connects a transcription to a
document key and an exact signed grant. Similar wording, a shared locator
or another document’s grant cannot establish a link. Catalog-only entries
stay out of the atlas. A missing link leaves the grant in force and adds
no denial. The opening `431` proof has two such leaves, so Tab goes
straight from its expanded Affirmation to Denial.

## What counts as evidence

The [case 04 mapping](../../sources/04-ephesus/case.json) interprets
[the two letters](https://www.papalencyclicals.net/councils/ecum03.htm).
The local [reading guide](../../sources/04-ephesus/README.md) points to
Cyril II on union and birth and §2 on suffering, and the reply on
impassibility and the Marian title. The grant locator comes from the case
mapping. A linked transcription has its own edition and locator.
Cyril's child and Word are identified
by a grant. The [passion rule](../../casaubon/corpus.py) preserves the
human respect when changing the subject name. Taking the same English
sentence to predicate suffering in the divine nature changes the question.
Neither letter's mapped denial on that reading settles the human reading
by itself. The reply's missing identification leaves the human question
open here. It supplies no two-person thesis.

In [case 08](../../sources/08-images/README.md), the Definition on honour
is instantiated with one icon of Christ. That choice permits an inference
about honour reaching the prototype. It does not license substituting the
image for a person. The online editions were not consulted for this page.

## Scope and verification

The [generator](../../casaubon/atlas.py) discovers documents through the
registry. It uses the [interpreter](../../casaubon/dialogue.py) to elaborate
readings and compute each document's closure separately, without personal
commitments or pooling. The shared selector keeps the question fixed
across documents. It includes the unsigned atoms of grants and rules,
all person and nature combinations for suffering and selected case 08
probes. Both signs are inspected for each valid atom.

Each available sign retains one proof. For an absent sign the page walks
all matching rules back to missing grants using the acyclic ground rules.
OPEN is relative to these inputs. A signed denial is distinct from a
constructive proof of impossibility. The [Agda backend](../../agda/README.md)
uses separate backward search over the same inputs. Agda checks emitted
contexts only. This page emits no certificates.

The [tests](../../tests/test_atlas.py) exercise file generation, compare
the embedded results and proof edges with Python, and test a new document
with markup in its title and locator. The [passage tests](../../tests/test_atlas_passages.py)
compare the embedded index with catalog filters and check hostile text.
These tests do not run a browser.
