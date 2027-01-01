# Compare two source fragments offline

Cyril of Alexandria’s twelfth anathema asks for a confession that the
Word of God suffered in the flesh and was crucified in the flesh.
In the opening paragraph of section V of Leo’s Letter 28 to Flavian,
the Son of God *is said* to have been crucified and buried. Can we
cite both passages for suffering on the same grounds?

Use the **two-document comparison** (`atlas.html`, generated below)
to follow the proof for Leo back to the Latin. Does the phrase
*in the flesh* come from the quoted words or from the editor’s
reading of their context?

To see what we lose by omitting Cyril’s first clause, open
**Passage** in the larger **interactive atlas** (`docs/atlas.html`,
guided by `docs/visualize.md`). We can still infer suffering from
crucifixion, but we lose the ground Cyril shares with Gregory of
Nazianzus. On the editor’s reading, Gregory’s letter affirms that
Christ suffered in the flesh, while the selected passage says
nothing about crucifixion.

Choose `Cyril12` and `Leo28` in the two-document comparison.
Asked separately about “God suffered · flesh”, both passages yield
**SUPPORTED**.
In `suffered(word,human)`, `word` names the Son of God and `human`
says he suffered in his humanity. Each proof leads back to a *grant*,
a premise the editor takes directly from the passage.

| Document | Grant in the displayed proof | How it establishes suffering | Transcription |
| --- | --- | --- | --- |
| `Cyril12` | `suffered(word,human)` | Direct grant | [cyril-cross](../../sources/catalog.json#L125-L140) |
| `Leo28` | `crucified(word,human)` | Derived by `cross` | [leo-cross](../../sources/catalog.json#L141-L155) |

Only Leo’s proof mentions crucifixion, yet Cyril’s second clause
supplies the very premise Leo needs. Cyril’s Greek repeats σαρκὶ
after each event. Reading both occurrences as references to Christ’s
humanity gives us **two** grants. The comparison records grants before
applying rules and keeps the first proof of each affirmation or denial,
so Cyril’s proof ends at his first clause. Ask about crucifixion
instead. Both passages grant it directly, and both can use the
[same rule](../../casaubon/corpus.py#L72-L73) to infer suffering.

That shared proof depends on how we read Leo’s *dicitur*. The catalog
transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” from
[Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take *is said* to license the attribution of crucifixion to the Son
and identify the Son with the Word. The editor draws the human
qualification from the contrast that follows, since the quoted words
alone leave it unspecified.

If Leo merely reports what others say, his sole grant falls away.
Suffering then stays **OPEN** because this fragment establishes
neither the claim nor its denial. Counting Leo’s subsequent language
of suffering as a separate assertion would give him a direct proof
as well and leave the answer **SUPPORTED**.

## What counts as evidence

Replace the anathema with Cyril’s second letter (`431`). Both letters
still yield **SUPPORTED**, but now they share no premise for suffering.
The [case mapping](../../sources/04-ephesus/case.json) takes §2 to say
that Mary’s child suffered in the flesh. The passage on union and
birth identifies that child with the Word, so the [rule `passion`](../../casaubon/corpus.py#L70-L71)
lets us change the name of the sufferer while keeping the human
qualification. Leo supplies neither premise, and Cyril’s letter as
mapped supplies no crucifixion.

The comparison opens with
[the two letters at Ephesus](https://www.papalencyclicals.net/councils/ecum03.htm).
Here Cyril’s letter and the reply attributed to Nestorius (`Nestorius`)
both deny that the Word suffered in his divine nature. As Cyril’s
argument shows, that leaves room to affirm that he suffered in his
humanity. The reply as mapped lacks both premises of `passion`
and the crucifixion needed for `cross`. Its **OPEN** answer about
suffering in the flesh gives us no grounds for saying that Nestorius
took the child and the Word to be two persons.

The [Ephesus study](../studies/04-ephesus.md) asks how identifying
Mary’s child with the Word also helps Cyril defend her title, Mother
of God. To see why the choice of Cyril’s text matters when we cite
him alongside Leo, turn to the [study of common ground](../research/common-ground.md#can-the-last-step-predict-survival).
The displayed proofs differ in both comparisons, yet only the anathema
gives Cyril a way to repeat Leo’s argument.

## Using the atlas offline

From the repository root with Python 3.10 or newer, the first command
writes the comparison to `atlas.html`, **replacing any existing file**
at that path. The second runs the checks.

```sh
python3 -B -m casaubon.atlas --output atlas.html
python3 -B -m unittest tests.test_atlas tests.test_atlas_passages tests.test_reader_alignment tests.test_atlas_local
```

Open the HTML file directly with JavaScript enabled. It includes all
data, styles and code. Edition addresses appear as plain text. Regenerate
after changing a transcription, mapping or rule. The external editions
linked in this guide were not consulted.

<details>
<summary>How the command replaces a file and handles errors</summary>

The destination directory must exist and allow file creation and
replacement. The command follows a directory link before resolving
a subsequent `..`. It validates the catalog and renders the whole page
before creating a temporary file beside the destination, so an invalid
entry takes precedence over a missing directory.

Atomic replacement requires a full write and successful close.
A short write reports actual and expected character counts. On
publication failure the command names the destination on standard
error and exits with status 1, leaving the previous file intact or
the destination absent on a first attempt. Correct the problem and
retry. Cleanup covers even a failure to open the newly created file
as a text stream and spares another writer’s file on a name collision.

The new page keeps the temporary file’s permissions (normally owner-only).
Replacing a symbolic link leaves its target untouched. These guarantees
require a filesystem with atomic replacement. Concurrent writers can
overwrite each other’s pages, and success does not guarantee durability
after power loss.

</details>

### Follow a grant to the catalog

How much of Leo’s proof can you find in the Latin? Keep
**Reading or formula** on “God suffered · flesh” and choose `Cyril12`
and `Leo28` as **First document** and **Second document**. In Leo’s
**Affirmation**, follow `cross` to `crucified(word,human)`. This
direct grant ends the branch, hence the name *leaf*.

Open **Transcriptions (1)** at that leaf. In Latin · leo-cross, V,
opening paragraph, the local English gloss renders *dicitur* as
“is said”. The separate local reading explains why the editor supplied
`human`. To find the inference to suffering you have to go back up
to `cross`.

Cyril’s **Affirmation** ends immediately at suffering. Tab past
**Show uncovered leaves only** to **Transcriptions (1)** and press
Enter or Space. Look for the second σαρκὶ in Greek · cyril-cross,
Anathema 12, object of the required confession. Compare the locators
in **Passages and direct grants** with the catalog citations on
both sides. Ask about `crucified(word,human)` and reopen both
affirmations. The same two excerpts now illustrate the same grant.

Each transcription identifies the language, catalog ID, work, locator,
text and edition. The [catalog](../../sources/catalog.json) matches
the document key and the exact grant, including its sign (affirmation
or denial). Similar wording or a shared locator cannot establish a
link. Catalog-only entries stay out of the comparison. A missing link
leaves the grant in force and adds no denial.

### From “not made” to a question about creation

A proof can also begin with a denial. At
[Nicaea, Profession §1](../../sources/01-nicaea/case.json), the
[catalog](../../sources/catalog.json#L33-L62) reads οὐ ποιηθέντα as
denying creation of the Son. The Latin rendering *non factum* illustrates
the same choice. Without the identification of making with creation,
the remaining grants would settle neither sign of `created(word)`.
The comparison shows the registered reading and cannot withdraw it.

With `325` as **First document** and `Nestorius` as **Second document**,
open **Passages and direct grants** under Nicaea. The `!` in
`!created(word)` marks the denial. Press Space on **Transcriptions (2)**
to see Greek · nicaea-son and Latin · nicaea-latin together.

Tab to **Ask created(word)** and press Enter. Both panels now ask
whether the Son was created. Focus moves to the open **Denial** under
Nicaea, where the published answer is **OPPOSED**. Why **1/1** linked
leaves? Both texts illustrate one premise. The reply stays **OPEN**.

**Ask** selects the unsigned formula on both sides and opens the
grant’s sign only where you asked. Like any question change it resets
disclosures and filters but preserves both trials. Even an unlinked
grant has a button. In `451` the final confession’s `union` shares a
locator with `!fusion`, yet **Ask union** opens an affirmation with
**0/1** linked leaves.

### Short manual check

1. Disconnect from the network and open the file without a URL fragment.
   On a wide screen expect 431 and Nestorius side by side. For
   “God suffered · flesh” expect Person and Nature, SUPPORTED on the left
   and OPEN on the right. Tab to Affirmation on each side and expand
   it with Enter or Space.
   Follow `passion` to Cyril’s two locators. On the right inspect the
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

Could the reply accept Leo’s premise and still deny suffering in
the divine nature? The [mapping](../../sources/04-ephesus/case.json#L25-L36)
gives `Nestorius` no crucifixion grant at “Reply on impassibility and
the Marian title”. A trial lets us supply one without attributing it
to the reply or importing Leo’s excerpt.

Start with “God suffered · flesh” and `Nestorius` on the right.
Under **What if?** in that panel, select `crucified(word,human)` and
press **Add grant**. Where typeahead works, try Tab to the selector,
`cru`, then Tab and Enter. **Changed answers** shows two moves from
OPEN to SUPPORTED. Expand the hypothetical Affirmation to see how
`cross` takes you from the crucifixion you supplied to suffering
in the flesh.

The reply’s denial concerns divinity, so the two claims can stand
together. To deny suffering in the flesh as well, use Shift+Tab from
**Add grant** to return to the selector.
In browsers with typeahead, type `!suffered(word,h` to select
`!suffered(word,human)`. Press Tab and Enter. The answer becomes BOTH
because the denial leaves the argument from crucifixion intact.

With focus on **Add grant**, try one line below. Reset and rebuild
the pair in the same order before trying the other.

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
(`python3 -B dialogue.py`), the additions between `push` and `pop`
take OPEN through SUPPORTED to BOTH. Restoring the reply alone
returns OPEN.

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

Trials are independent even when both panels show the same document.
Changing the question keeps your choices. Switching documents clears
that panel’s trial. Reloading clears both trials but can restore the
question and documents from the URL.

The menu offers both signs of each distinct valid formula. Ambiguous
and ill-typed prompts have no verdict and cannot be added. You cannot
enter free text, withdraw published premises or pool the panels.

The browser starts from direct grants and assumptions and applies the
finite rules in interpreter order until no new sign follows. It keeps one proof per
sign. Repeated selections count once, and removing a duplicate leaves
the document’s own grant and locator intact.

An assumption can replace a derived step without changing the answer.
**Changed answers** counts only verdict changes, once per typed formula
across all readings. Hypothetical leaves have no catalog links. Coverage
fractions and filters apply only to published proofs. Trials stay in
memory and produce no transcript or Agda certificates.

### Isolate uncovered leaves

At Nicaea two texts illustrated one premise. At Chalcedon one excerpt
illustrates two. Choose `united` and set **First document** to `451`. Tab to
Affirmation and press Enter. The proof requires union without fusion
or division. Which of the three grants lacks a transcription?

Tab past **Show uncovered leaves only** and expand each
**Transcriptions (1)** with Space. Both `!fusion` and `!divided`
lead to `chalcedon-natures` in the [catalog](../../sources/catalog.json),
Final confession, four adverbs
([edition address](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).
The [local mapping](../../sources/05-chalcedon/case.json) grants the
exclusions independently. A count of two natures alone would give
the rule neither exclusion.

Shift+Tab back to the checkbox and press Space. Only the path from
`united` to `union` remains. Although `union` shares the same locator,
it has no excerpt link. The answer stays SUPPORTED because filtering
hides branches without withdrawing premises. Press Space again to
restore both disclosures. Control names include the side, document
and signed target. Each transcription control also identifies its
place in the argument.

Coverage counts occurrences of direct grants in the displayed proof
for one sign. Filtering the fully linked denial of `created(word)`
in `325` shows “No uncovered leaves”. With zero links, as in the opening
`431` affirmation, expansion already shows every leaf and there is no
checkbox. A sign without a proof has no fraction, even if some premises
of a blocked rule are available. A missing or invalid catalog stops
generation.

The filter affects only the current sign and panel. Changing the
document resets that panel and changing the question resets both.
Coverage measures editorial links in this snapshot. It says nothing
about completeness of the historical record or alternative derivations.

## Scope and verification

The [generator](../../casaubon/atlas.py) finds documents in the registry.
The [interpreter](../../casaubon/dialogue.py) translates readings into
formulas and computes each document’s closure (its grants and their
consequences) without pooling documents or adding personal commitments.
The shared question can be any unsigned claim in the grants or rules,
any person and nature combination for suffering or one of the selected
case 08 probes.

For each valid question the page checks affirmation and denial separately.
It shows one proof for each sign it finds. For a missing sign it follows
all matching rules back to missing grants. The ground rules contain no
cycles, so this search terminates. OPEN is relative to those inputs.
A signed denial differs from a constructive proof that a derivation
is impossible.

The [Agda backend](../../agda/README.md) searches backwards over the
same inputs. Agda checks only the emitted contexts. This comparison
emits no certificates, and the original
[case 04 dialogue](../../sources/04-ephesus/dialogue.txt) selects neither
`Cyril12` nor `Leo28`. The [graph explorer](../patterns/README.md)
asks whether two structures exhibit the same pattern even when
different witnesses fill its places.

The [tests](../../tests/test_atlas.py) exercise file generation, compare
the embedded results and proof edges with Python, and test a new document
with markup in its title and locator. The [passage tests](../../tests/test_atlas_passages.py)
compare the embedded index with catalog filters and check hostile text.
These tests do not run a browser.
