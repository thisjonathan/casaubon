# Replay a dialogue offline

Constantinople III counts two natural wills in Christ, one human and
one divine. The editors read §8 of the 2014 Anglican–Oriental
Orthodox agreement at Cairo as affirming both natural wills and
one personal will. Does the council’s own account of a single
acting subject already give us grounds to count one personal will?

In case 07, two readers share the council’s *Exposition* (`681`).
For A, “one will” means that Christ has just one natural faculty
of willing. The council’s count of two rules that out.
B asks about the will of the person who acts. By following B’s
question before and after B accepts the Cairo agreement, we can see
which count Cairo adds and which the two documents share.

The first command exports this exchange. From the repository root,
give a case number or slug and a fresh output path.

```sh
python3 -m casaubon.replay_html 07 --output wills.html
python3 -m casaubon.replay_html procession --output procession.html
```

Open `wills.html` in a browser and append `#line-11` to its address.
The **Line** menu gets focus. B chose the personal reading at line 10,
so we know what B means by “one will” at 11. Why is the answer
**OPEN**? Tab to **681** and press Enter to see the premises the
editors assign to each passage. One of these premises gives us a
single acting subject, but no rule here takes us from one subject
to one personal will. Neither the personal count nor its denial
follows from these premises and rules.

B asks “one will” again at line 14. To see what changes the answer,
stop one line earlier. Return to **Line**, tab to **Speaker**,
and choose B. Press Shift+Tab and step down twice, past the comment
at 12 to `B uses 2014` at 13. Tab to **Evidence changed** and press
Enter. Under **After only**, the proof of `count(personalwills,one)`
cites §8 of the Cairo agreement (`2014`) directly. B keeps the same
reading and gains a premise that answers the question.

If Cairo also affirms two natural wills, why is that count missing
from **Evidence changed**? Compare the replies to B at lines 14 and 15.
Both say **SUPPORTED**. The proof for one personal will cites Cairo,
while the proof for two natural wills still cites `681`. The viewer
compares the first proof it finds for each claim. Since the proof
from the council stays the same, the list of changes gives no hint
that Cairo agrees on this point. Expand **2014** under B’s
**Supplementary documents** to see both counts together under §8.

The UTF-8 file works offline with all data, styles, and controls included.
Without scripts you can still scroll through the complete annotated
transcript and expand disclosures.

## Retrying an export

The viewer and print sheet require a filesystem that supports hard
links. Each export writes a temporary file beside the destination.
Only after a successful close does it link the page to the requested
name, preserving any file already there.

A write or close failure leaves the name free for retry. The command
exits with status 2 and reports the path and cause, including further
close or cleanup errors. Cleanup touches only the temporary file.
Interruption or failed cleanup can leave it behind, even alongside
a complete published page.

## Print a range of turns

To print B’s choice of reading and both questions about one will,
start at line 10. `--print-range` includes both endpoints and counts
physical lines from 1, including comments and blank lines. Open the
file offline and choose Print or Save as PDF. Page breaks depend on
the browser and paper size.

```sh
python3.12 -B -m casaubon.replay_html 07 --print-range 10 14 --output wills-excerpt.html
python3.12 -B -m casaubon.replay_html 05 --print-range 20 20 --output restoration.html
python3.12 -B -m casaubon.replay_html 11 --print-range 40 40 --output objection.html
```

In [07 · Wills](../../sources/07-wills/dialogue.txt), the initial context already
includes shared `681` and A’s natural reading. Tab to **Jump to evidence
key** and press Enter to check both readings and the grant under 2014 §8.
The return link goes back to the initial context. Both links disappear
in print.

In [05 · Chalcedon](../../sources/05-chalcedon/dialogue.txt), the single printed
`pop` removes B’s hypothetical `fusion` from turn 16. The signed denial
`!fusion` from 451 remains. The sheet shows the active context at both
boundaries and changes in between. It omits the saved supposition stack.

In [11 · Counterpositions](../../sources/11-counterpositions/README.md), depth zero means
no supposition is open. Trial claims remain hypothetical. Monothelite
names a constructed objection, without historical attribution.
To reproduce line 40 from empty grants and readings, keep
[lines 9, 38, and 40](../../sources/11-counterpositions/dialogue.txt).

```text
Third uses 681
Monothelite + count(naturalwills,one)
Third&Monothelite ? count(naturalwills,two)
```

Under **BOTH**, the printed reply cites the [681 Exposition](../../sources/07-wills/case.json)
for two natural wills and Monothelite’s trial count of one to rule
out two.

The exporter replays the whole case from empty, rejecting invalid
transcripts and reversed or out-of-bounds ranges before opening the
destination. Omit `--print-range` for the interactive viewer.

The sheet expands all speakers’ judgment proofs and requested rules,
omitting per-line comparisons of proof origins. Earlier turns can
appear as origins. The key lists each document once, even initial and
withdrawn ones. Check the final context for active grants. Locators
identify editorial mappings. The sheet supplies no transcriptions,
replay input, or Agda certificate.

### Why does the same phrase appear on opposite sides?

At [line 11 of case 01](../../sources/01-nicaea/dialogue.txt#L11), the
two readers pool their documents and get **BOTH**. The words *οὐκ ἦν*
occur in both Greek transcriptions. Reading the council’s quotation as
its own assertion would put both witnesses on the same side.

```sh
python3.12 -B -m casaubon.replay_html 01 --print-range 11 11 --excerpts --output nicaea.html
```

Open `nicaea.html` offline and follow **Jump to evidence key**. Under
`Arius`, `priorabsence(word)` points to [arius-before](../../sources/catalog.json#L18),
the opening clause of §4 of the letter. Under `325`, `!priorabsence(word)`
points to [nicaea-before](../../sources/catalog.json#L65), the second
proposition reported in the closing anathemas. The short transcription
omits the condemnation. The [editorial mapping](../../sources/01-nicaea/case.json)
takes that framing into account when assigning the denial.

`--excerpts` adds catalog IDs, language codes, and edition locators beside
the original passage labels only for the same document and signed grant.
The Greek and Latin references under `!created(word)` describe one grant.
Grants without matches remain visible. Neither document in case 07
has a matching excerpt, so lines 10–14 look identical either way.

## Inspect one speaker

At `wills.html#line-11`, select A under **Speaker**. A’s natural
reading appears alongside B’s **OPEN**. The filter leaves shared
documents and the original reply visible. Every snapshot remains
in the file, so filtering offers no confidentiality.

Up and Down step through either menu. Home and End reach the first
and last options. **Previous** and **Next** step by physical line with
Space or Enter, retaining focus and doing nothing at the limits.
**Speaker** lists only voices in scope after that line. When a selected
voice leaves, **All speakers** returns and shows who left.

**Link to line** and the address save only the physical line.
`wills.html#line-3` recalls A’s ambiguous question before A chose a
reading. Unknown fragments start at the first line. Each move replaces
the address, so step back with **Previous**.

At [line 40 of case 11](../../sources/11-counterpositions/dialogue.txt#L40),
does the clash over natural wills belong to Third alone? Open the
following export at `objections.html#line-40` and select Third.

```sh
python3.12 -B -m casaubon.replay_html 11 --output objections.html
```

Expand **681**. The [council’s Exposition](../../sources/07-wills/case.json)
counts two natural wills and two operations. Under **Opposite**,
the objection to two wills cites Monothelite’s trial claim at
turn 38. Selecting Third hides Monothelite’s records but leaves
the pooled reply intact.

At [line 41](../../sources/11-counterpositions/dialogue.txt#L41-L43)
the pair asks about operations. Monothelite’s objection concerns
only wills, so the reply is **SUPPORTED** and the note about
hypothetical premises disappears.

At lines 42 and 43, Third keeps `681` and repeats the questions in
the same order with Monoenergist in place of Monothelite. The
council’s count of two natural wills stands **SUPPORTED**. At 43
Monoenergist’s trial claim of one operation at turn 39 brings back
**BOTH** and the note.

Any proof in the reply can trigger the note. A successful `by`
may use a trial premise even when the first proof cites a document
directly. New commitments carry their own hypothetical label
whatever the prior verdict.

Even after a jump, **Changes on this line** compares adjacent physical
lines. Arrows track readings, ordered document lists, and origins of
signed commitments. Repeating a commitment can change its turn number.
A new reading affects future utterances and leaves earlier commitments
intact.

**Evidence changed** compares first proofs for each speaker and
each sign. **Before only** marks a loss, **After only** a gain.
Paired proofs can differ even deep in their premises. The timeline
tracks grounds for one claim across turns. Dialogue diff compares
questions across two transcripts.

At entry or departure the viewer compares the speaker’s evidence
with the shared documents alone, using the list in force while the
speaker was present. An ambiguous question can introduce a speaker
without adding evidence. To see a departure, reduce
[case 05](../../sources/05-chalcedon/dialogue.txt#L15-L20) to lines
15, 16, and 20 so B first appears inside the supposition.

```text
push
B + fusion
pop
```

From an empty start, no speakers remain after `pop`. Under
**Speaker B left scope**, **Evidence changed** marks the hypothetical `fusion` from turn 2
**Before only**. In the full exchange B spoke before `push`, so B
remains in scope with 451’s denial intact.

## What changes on a line?

[Session.turn](../../casaubon/dialogue.py) runs once per line, starting
without documents, speakers, readings, local claims, or suppositions.
The browser displays saved results. Jumping back never repeats a
commitment, and comparing snapshots adds no judgments or Agda
certificates.

* **After this line** shows the state restored by `pop`. Depth counts
  open suppositions. All speakers share the common documents but keep
  their own supplements and local claims. Names preserve case. After
  `A uses 681` and `a uses 2014`, look under `A` for 681 and `a` for 2014.
* **Before commitment** judges the claim on earlier grants. Each new
  clash gets a separate judgment on the extended grants. The viewer
  uses the interpreter’s first proof for each sign. A successful `by`
  also shows the requested rule, which can give a different proof.
* **REPORTED** mentions a claim without adding it. **AMBIGUOUS** shows
  rival readings without choosing one. Neither yields a judgment.
* **As asked** follows the signed question. If it begins with `!`,
  the opposite is an affirmation. **OPEN** means neither sign follows
  from these grants and rules.

Compare the two judgments on line 16 of case 05. Both show
Chalcedon’s signed denial of fusion (`!fusion`) under **Opposite**.
Before B commits, a separate constructive proof rules out any
derivation of `fusion` from B’s grants. Afterward B’s own commitment
supplies a derivation. [Agda checks the emitted judgment contexts](../../agda/README.md).
The page and the historical readings lie outside that check.

## Try these lines

These reductions start empty. The linked transcripts give the original
line numbers. We used local mappings and catalog entries throughout,
without consulting the external editions.

[07 · Wills](../../sources/07-wills/dialogue.txt), lines 3, 5, 11, and 14,
should give AMBIGUOUS, OPPOSED, OPEN, and SUPPORTED in order.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

Choosing the natural reading before A asks would erase the ambiguity.
Giving `681` the personal count that the [editors assign to Cairo §8](../../sources/07-wills/case.json)
would erase B’s OPEN.

[05 · Chalcedon](../../sources/05-chalcedon/dialogue.txt), lines 13–21,
lets us compare a report with a commitment. The [mapping of the 451
Definition, final confession](../../sources/05-chalcedon/case.json)
gives B the denial `!fusion` before the trial begins.

```text
use 451
B ~ fusion
push
B + fusion
pop
B ? fusion
```

Why does B get OPPOSED again after the clash? Open the full replay
at `chalcedon.html#line-21` and select B.

```sh
python3.12 -B -m casaubon.replay_html 05 --output chalcedon.html
```

Step back to line 20. Under **Evidence changed**, **Before only**
traces the lost proof of `fusion` to B’s commitment at turn 16,
when OPPOSED became BOTH. Once `pop` removes that claim,
**Local claims** is empty again. B’s report at 13 added no premise, so
the same denial settles B’s questions at 14 and 21.

[10 · Premises](../../sources/10-premises/dialogue.txt), lines 9–11,
gives two individual OPEN answers. Pooling premises lets B’s
identification of the child with the Word connect A’s account of
the birth to B’s claim of divinity. The pool gets SUPPORTED for
Mary’s title, Mother of God. Intersecting the separate conclusions
would miss this proof. Neither speaker uses a document.

```text
A + born(child,mary,human)
B + god(word)
push
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
pop
A&B ? theotokos(mary)
```

[13 · Procession](../../sources/13-procession/dialogue.txt), lines 19–23,
shows Q’s local count alongside the opposing deduction from Augustine5.

```text
Q uses Quicumque
A uses Augustine5
push
Q + count(principles,two)
Q&A ? count(principles,two)
pop
Q&A ? count(principles,two)
```

Expect BOTH and then OPPOSED. The [local reading](../../sources/13-procession/README.md)
of the Quicumque grants two relations without a count. A collective reading
alone would still leave the count unspecified. Augustine5, V.14.15, supplies
one principle directly. Its separate joint-origin grant enables `jointson`.
