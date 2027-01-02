# Compare two source fragments offline

Cyril of Alexandria’s twelfth anathema asks for a confession that the
Word of God suffered in the flesh and was crucified in the flesh.
In the opening paragraph of section V of Leo’s Letter 28 to Flavian,
the Son of God *is said* to have been crucified and buried. Can we
cite both passages for the claim that the Son suffered in his
humanity? If so, can we give the same reason in each case?

In the **two-document comparison** (`atlas.html`, generated below),
we ask “God suffered · flesh” of each fragment separately. In
`suffered(word,human)`, `word` names the Son of God and `human`
says he suffered in his humanity.

Both `Cyril12` and `Leo28` yield **SUPPORTED**. The table traces each
proof back to a *grant*, a premise the editor takes directly from
the passage. Why does crucifixion appear only in Leo’s proof when
both writers mention it?

| Document | Grant in the displayed proof | How it establishes suffering | Transcription |
| --- | --- | --- | --- |
| `Cyril12` | `suffered(word,human)` | Direct grant | [cyril-cross](../../sources/catalog.json#L125-L140) |
| `Leo28` | `crucified(word,human)` | Derived by `cross` | [leo-cross](../../sources/catalog.json#L141-L155) |

Cyril’s Greek repeats σαρκὶ after each event. Reading both occurrences
as references to Christ’s humanity gives us **two** grants. The
comparison records grants before applying rules and keeps the first
proof of each affirmation or denial. Since Cyril’s first clause
already gives us suffering, the proof stops there. When we ask
about crucifixion instead, we find a direct grant in both records.
Both can therefore support the same
[inference from crucifixion to suffering](../../casaubon/corpus.py#L72-L73).

Where does *in the flesh* enter Leo’s proof? The catalog’s excerpt from
[Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
reads “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
The [case notes](../../sources/04-ephesus/README.md#god-suffered)
identify the Son with the Word and take *dicitur* (*is said*)
to license the attribution of crucifixion to him. The editor draws
the human qualification from Leo’s subsequent contrast between
humanity and divinity.

If Leo merely reports what others say, his sole grant falls away.
Suffering then stays **OPEN** because this fragment establishes
neither the claim nor its denial. Counting Leo’s subsequent language
of suffering as a separate assertion would give him a direct proof
as well and leave the answer **SUPPORTED**.

On the editor’s reading, Cyril’s second clause alone supplies the
premise we used in Leo’s proof. What would we lose by omitting the
first? The larger **interactive atlas** (`docs/atlas.html`, guided by
`docs/visualize.md`) lets us vary what we record and see which
arguments the witnesses can still make from shared premises.

In **Passage** we compare Cyril with Gregory of Nazianzus. Gregory’s
excerpt speaks of the capacity to suffer. The editor reads the wider
letter as affirming actual suffering in the flesh. Since the excerpt
says nothing about crucifixion, only Cyril’s first clause gives the
two writers a common premise for suffering. Without it, Cyril can
still infer suffering, but he and Gregory lose their shared proof.

## What counts as evidence

How much does it matter which of Cyril’s writings we cite alongside
Leo? If we replace the anathema with Cyril’s second letter (`431`),
both letters still yield **SUPPORTED** for suffering in the flesh.
This time the two writers share no premise for that conclusion.

The [case mapping](../../sources/04-ephesus/case.json) takes §2 of
Cyril’s letter to say that Mary’s child suffered in the flesh. In
the passage on union and birth, Cyril identifies that child with the
Word. The [rule `passion`](../../casaubon/corpus.py#L70-L71) then lets
us change the name of the sufferer while keeping the human
qualification. Leo supplies neither premise, and Cyril’s letter as
mapped supplies no crucifixion.

Does a writer who denies that the Word suffered in his divine nature
disagree with Cyril? The two-document comparison opens with
[the two letters at Ephesus](https://www.papalencyclicals.net/councils/ecum03.htm).
Cyril himself makes that denial, as does the reply attributed to
Nestorius (`Nestorius`). Cyril’s argument about Mary’s child shows
how he can also affirm that the Word suffered in his humanity.

For suffering in the flesh the reply stays **OPEN**. As mapped, it
lacks both premises of `passion` and the crucifixion needed for
`cross`. In particular, the absence of a premise identifying Mary’s
child with the Word gives us no grounds for saying that Nestorius
took them to be two persons.

The [Ephesus study](../studies/04-ephesus.md) asks how identifying
Mary’s child with the Word also helps Cyril defend her title, Mother
of God. The [study of common ground](../research/common-ground.md#can-the-last-step-predict-survival)
asks why the displayed proofs alone cannot tell us which of Cyril’s
two texts lets him make the same argument as Leo.

## Using the atlas offline

To follow Leo’s proof back to the Latin offline, use the first
command to build the two-document comparison. It writes the page to
`atlas.html`, **replacing any existing file** at that path. The second
command checks the generated page, its links to transcriptions, and
the handling of file errors. Run both from the repository root with
Python 3.10 or newer.

```sh
python3 -B -m casaubon.atlas --output atlas.html
python3 -B -m unittest tests.test_atlas tests.test_atlas_passages tests.test_reader_alignment tests.test_atlas_local
```

Open the HTML file directly with JavaScript enabled. It includes all
data, styles, and code. Edition addresses appear as plain text. Regenerate
after changing a transcription, mapping, or rule. The external editions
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

How much of Leo’s proof can we find in the Latin sentence itself?
Keep **Reading or formula** on “God suffered · flesh” and choose
`Cyril12` and `Leo28` as **First document** and **Second document**.
In Leo’s **Affirmation**, follow `cross` to `crucified(word,human)`.
The proof stops at this direct grant. We call the end of a branch
a *leaf*.

Open **Transcriptions (1)** at that leaf. In Latin · leo-cross, V,
opening paragraph, the local English gloss renders *dicitur* as
“is said”. The separate local reading explains why the editor supplied
`human`. One step back up the proof, the rule `cross` takes us from
crucifixion to suffering.

Cyril’s **Affirmation** ends immediately at suffering. To see whether
his text also warrants Leo’s premise, tab past
**Show uncovered leaves only** to **Transcriptions (1)** and press
Enter or Space. Look for the second σαρκὶ in Greek · cyril-cross,
Anathema 12, object of the required confession. It qualifies the
crucifixion.

Compare the locators in **Passages and direct grants** with the
catalog citations on both sides. Then ask about
`crucified(word,human)` and reopen both affirmations. The same two
excerpts now illustrate the same grant.

Each transcription identifies the language, catalog ID, work, locator,
text, and edition. The [catalog](../../sources/catalog.json) matches
the document key and the exact grant, including its sign (affirmation
or denial). Similar wording or a shared locator cannot establish a
link. Catalog-only entries stay out of the comparison. A missing link
leaves the grant in force and adds no denial.

### From “not made” to a question about creation

Can a proof begin with a denial? At
[Nicaea, Profession §1](../../sources/01-nicaea/case.json), the
[catalog](../../sources/catalog.json#L33-L62) reads οὐ ποιηθέντα as
denying creation of the Son. The Latin rendering *non factum* illustrates
the same choice. Without the identification of making with creation,
the remaining grants would settle neither sign of `created(word)`.
The comparison shows the registered reading and cannot withdraw it.

Here we can start with the words of the creed and follow the denial
to the question it settles. With `325` as **First document** and
`Nestorius` as **Second document**, open **Passages and direct grants**
under Nicaea. The `!` in `!created(word)` marks the denial. Press Space
on **Transcriptions (2)** to see Greek · nicaea-son and Latin ·
nicaea-latin together.

Tab to **Ask created(word)** and press Enter. Both panels now ask
whether the Son was created. Focus moves to the open **Denial** under
Nicaea, where the published answer is **OPPOSED**. The reply stays
**OPEN**. Why does Nicaea show **1/1** linked leaves when we saw two
texts? Both texts illustrate the same premise, so the proof has
only one leaf.

**Ask** selects the unsigned formula on both sides and opens the
grant’s sign only where you asked. Like any question change, it resets
disclosures and filters but preserves both trials. Even an unlinked
grant has a button. For example, in the final confession at Chalcedon
(`451`), `union` shares a locator with `!fusion`. The catalog links
the excerpt to the denial of fusion but omits the affirmation of
union. So **Ask union** opens an affirmation with **0/1** linked leaves.

### Short manual check

An OPEN answer presupposes a question we can put to the text.
The first two steps distinguish an unanswered question from one
whose meaning we have yet to specify. The third checks what happens
when we ask whether an image can suffer.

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
   `god(word)`, and flesh again. Native selector behavior can vary.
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
   long locators wrap, and focus stays visible as you tab through controls.

### Try hypothetical grants

Can we add Leo’s premise to the reply attributed to Nestorius
without contradicting its denial of suffering in the divine nature?
The [mapping](../../sources/04-ephesus/case.json#L25-L36)
gives `Nestorius` no crucifixion grant at “Reply on impassibility and
the Marian title”. A trial lets us supply one without attributing it
to the reply or importing Leo’s excerpt.

Start with “God suffered · flesh” and `Nestorius` on the right.
Under **What if?** in that panel, select `crucified(word,human)` and
press **Add grant**. Where typeahead works, try Tab to the selector,
`cru`, then Tab and Enter. **Changed answers** shows two moves from
OPEN to SUPPORTED. One concerns the crucifixion we supplied. Expand
the hypothetical Affirmation to see how `cross` establishes the
other claim, suffering in the flesh.

The reply’s denial concerns divinity, so the two claims about
suffering can stand together. To see a conflict, we need a denial of
suffering in the flesh as well. Use Shift+Tab from
**Add grant** to return to the selector. In browsers with typeahead,
type `!suffered(word,h` to select `!suffered(word,human)`. Press Tab
and Enter. The answer becomes BOTH because the new denial leaves
the argument from crucifixion intact.

Removing one assumption at a time shows which side of the conflict
depends on it. With focus on **Add grant**, try one line below.
Reset and rebuild the pair in the same order before trying the other.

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
(`python3 -B dialogue.py`), `push` saves the initial reading and
grants. The additions take OPEN through SUPPORTED to BOTH.
Restoring the reply alone with `pop` returns OPEN.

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

In the browser, trials are independent even when both panels show
the same document. Changing the question keeps your choices.
Switching documents clears that panel’s trial. Reloading clears
both trials but can restore the question and documents from the URL.

The menu offers both signs of each distinct valid formula. Ambiguous
and ill-typed prompts have no verdict and cannot be added. You cannot
enter free text, withdraw published premises, or pool the panels.

How does the browser decide which answers have changed? It starts
from direct grants and assumptions and applies the finite rules in
interpreter order until no new sign follows. It keeps one proof per
sign. Repeated selections count once, and removing a duplicate leaves
the document’s own grant and locator intact.

An assumption can replace a derived step without changing the answer.
**Changed answers** counts only verdict changes, once per typed formula
across all readings. Hypothetical leaves have no catalog links. Coverage
fractions and filters apply only to published proofs. Trials stay in
memory and produce no transcript or Agda certificates.

### Isolate uncovered leaves

At Nicaea two texts illustrated one premise. At Chalcedon one excerpt
illustrates two of the three premises we need to establish union
without fusion or division. Which grant lacks a transcription?
Choose `united` and set **First document** to `451`. Tab to
Affirmation and press Enter.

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
restore both disclosures. Control names include the side, document,
and signed target. Each transcription control also identifies its
place in the argument.

Coverage counts occurrences of direct grants in the displayed proof
for one sign. Filtering the fully linked denial of
`created(word)` in `325` shows “No uncovered leaves”. With zero links,
as in the opening `431` affirmation, expansion already shows every
leaf and there is no checkbox. A sign without a proof has no fraction,
even if some premises of a blocked rule are available. A missing or
invalid catalog stops generation.

The filter affects only the current sign and panel. Changing the
document resets that panel, and changing the question resets both.
Coverage measures editorial links in this snapshot. It says nothing
about completeness of the historical record or alternative derivations.

## Scope and verification

Why does OPEN tell us so little about what Nestorius believed?
Each answer concerns only the selected fragment and the rules
applied to it. The [generator](../../casaubon/atlas.py) finds documents in the registry.
The [interpreter](../../casaubon/dialogue.py) translates readings into
formulas and computes each document’s closure (its grants and their
consequences) without pooling documents or adding personal commitments.

The shared question can concern any unsigned claim in the grants or
rules, any combination of person and nature for suffering, or one of
the selected case 08 probes. For each valid question the page checks
affirmation and denial separately. It shows one proof for each sign
it finds. For a missing sign it follows all matching rules back to
missing grants. The ground rules contain no cycles, so this search
terminates.

For suffering in the flesh, neither sign follows from the reply.
A constructive proof that we cannot derive the affirmation from
these premises would still differ from a signed denial that the
Word suffered in the flesh.

The [Agda backend](../../agda/README.md) searches backwards over the
same inputs. Agda checks only the emitted contexts. This comparison
emits no certificates, and the original
[case 04 dialogue](../../sources/04-ephesus/dialogue.txt) selects neither
`Cyril12` nor `Leo28`.

The question about suffering names the same person in both panels.
The [graph explorer](../patterns/README.md) asks whether two structures
exhibit the same pattern even when different witnesses fill its places.

The [tests](../../tests/test_atlas.py) exercise file generation, compare
the embedded results and proof edges with Python, and test a new document
with markup in its title and locator. The [passage tests](../../tests/test_atlas_passages.py)
compare the embedded index with catalog filters and check hostile text.
These tests do not run a browser.
