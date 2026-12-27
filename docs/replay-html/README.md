# Replay a dialogue offline

From the repository root, choose a case number or slug and a fresh output path.

```sh
python3 -m casaubon.replay_html 07 --output wills.html
python3 -m casaubon.replay_html procession --output procession.html
```

Open the UTF-8 HTML file directly in a browser. All data, styles and controls
are in the file.

Tab to **Previous** or **Next** and press Space or Enter. At the ends these
buttons keep focus and do nothing. Tab to **Line** to choose any physical
line, including comments and blank lines. Use Up and Down to step, or Home
and End for the first and last lines. Tab to a document and press Enter to
inspect its direct signed grants and passage labels. With scripts disabled,
scroll through the complete annotated transcript. Disclosures still work.

## Retrying an export

Both the interactive viewer and the print sheet finish replay and rendering
before creating the file. An existing destination stays untouched. If writing
or closing the new file fails, the command reports the error, removes the
failed export and exits with status 2. If closing the stream also fails
after a write error, the diagnostic gives the write error first and the
close error second. Once the cause is resolved, the same command can use
the same path again.

Cleanup checks that the path still identifies the file the command created.
If the filesystem refuses removal, the diagnostic includes the cleanup error.
The file is visible while it is being written, so wait for a successful exit
before opening it. An abrupt stop or concurrent changes to the path can
prevent recovery.

## Print a range of turns

Choose inclusive physical line numbers starting at 1. Comments and blank
lines count. Open the file offline and choose Print or Save as PDF.

```sh
python3.12 -B -m casaubon.replay_html 07 --print-range 10 14 --output wills-excerpt.html
python3.12 -B -m casaubon.replay_html 05 --print-range 20 20 --output restoration.html
python3.12 -B -m casaubon.replay_html 11 --print-range 40 40 --output objection.html
```

In [07](../../sources/07-wills/dialogue.txt), the initial context already
contains shared 681 and A's natural reading. B picks the personal reading
at line 10. Look for OPEN at 11, the comment at 12, B's supplementary
2014 at 13 and SUPPORTED at 14. Tab to **Jump to evidence key** and press
Enter to check both readings and the grant under 2014 §8. The return link
goes to the initial context. Both links disappear in print.

In [05](../../sources/05-chalcedon/dialogue.txt), the single printed
`pop` removes B's hypothetical `fusion` from turn 16. The signed denial
`!fusion` from 451 remains. The sheet shows the active context at both
boundaries and changes in between. It omits the saved supposition stack.

In [11](../../sources/11-counterpositions/README.md), depth zero means
there is no open supposition. Trial claims are still hypothetical.
Monothelite names a constructed objection, without establishing historical
attribution. To reproduce line 40 from empty grants and readings, keep
only [lines 9, 38 and 40](../../sources/11-counterpositions/dialogue.txt).

```text
Third uses 681
Monothelite + count(naturalwills,one)
Third&Monothelite ? count(naturalwills,two)
```

Expect BOTH. The [681 Exposition](../../sources/07-wills/case.json)
grants two natural wills directly. The hypothetical one-count premise
excludes two by rule. Pooling brings both proofs into this question.

The exporter replays the whole case from empty before writing. Invalid
transcripts and reversed or out-of-bounds ranges fail before opening the
destination. Omit `--print-range` to keep the interactive viewer.
The static sheet expands requested rules and judgment proofs for all
speakers. It omits per-line comparisons of alternative proof origins.
The key lists each document encountered once, including initial and
withdrawn documents. Check the final context for active grants. Locators
refer to editorial mappings, not transcriptions. Earlier turns may appear
as origins. The sheet cannot be replayed as input and creates no Agda
certificate. Page breaks depend on the browser and paper size.

### Why does the same phrase appear on opposite sides?

At [line 11 of case 01](../../sources/01-nicaea/dialogue.txt#L11), the
two readers pool their documents and get **BOTH**. The words *οὐκ ἦν*
occur in both Greek transcriptions. Reading the council's quotation as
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

`--excerpts` adds catalog IDs, language codes and edition locators beside
the original passage labels only for the same document and signed grant.
The Greek and Latin references under `!created(word)` describe one grant.
Where the catalog has no match, the grant still appears. In case 07,
lines 10–14 look identical with either setting because neither document
has a matching excerpt. B's answer changes from OPEN to SUPPORTED when
B adds 2014, independently of catalog coverage.

## Inspect one speaker

Open `wills.html#line-11` by appending `#line-11` to the file's address.
The line menu gets focus. Tab to **Speaker** and use Up or Down to switch
between **All speakers**, A and B. Home and End select the first and last
options. A counts natural wills and B counts personal wills. The recorded
question stays B's and the answer stays OPEN whichever speaker you inspect.
Choose B, press Shift+Tab and step down twice to line 13. Open **Evidence
changed** with Enter to find the first proof of `count(personalwills,one)`
from 2014 §8. Line 14 asks the question again.

Copy **Link to line** or the address after stepping. For example,
`wills.html#line-3` returns to the ambiguous question before A chose a
reading. A link saves the physical line only. Unknown fragments start at
the first line. Each move replaces the address, so use Previous to step
back. The speaker menu lists only voices in scope after that line. If a
selection goes out of scope the menu returns to **All speakers**, where
you can also see which voices left. Filtering keeps shared documents and
the original response visible, including any pooled proof.

At [line 40 of case 11](../../sources/11-counterpositions/dialogue.txt#L40),
why does **BOTH** survive when only Third is visible? Open the following
export at `objections.html#line-40`, select Third and expand **681**.

```sh
python3.12 -B -m casaubon.replay_html 11 --output objections.html
```

The [681 Exposition](../../sources/07-wills/case.json) grants both two
natural wills and two operations. At line 40 the proof against two wills
depends on Monothelite’s claim of one natural will at turn 38. Selecting
Third hides the objector’s records but leaves the pool intact, so the
response still identifies the turn premise as hypothetical. The name
alone supplies no historical attribution.

At [line 41](../../sources/11-counterpositions/dialogue.txt#L41-L43)
the same pair asks about operations. The objection about wills plays
no part in the proof, so **SUPPORTED** appears with the direct grant
from 681 and no turn note. With Monoenergist the order reverses. The
council alone supplies the proof about wills at line 42, while the
objection about operations at turn 39 brings back **BOTH** and the
note at line 43.

The note covers every proof in the response, including the requested
rule under a successful `by`. Even when the first proof cites a document
directly, the requested rule may depend on a turn premise. A new local
commitment carries its own hypothetical label regardless of the earlier
verdict.

**Changes on this line** compares the preceding physical line with the
current one, even after a jump. The arrows show old and new readings,
ordered document lists and origins of signed commitments. Repeating a
commitment can change its turn number. A reading affects future utterances
and leaves earlier commitments intact.

**Evidence changed** compares the first proof of each sign for this speaker
alone, including changes inside premises. **Before only** marks a lost proof
and **After only** a gained one. A pair of proofs shows a changed derivation.
When a voice enters or leaves, the comparison uses shared documents alone
on the side without that voice, holding the shared list fixed at the side
where the voice exists. This isolates local contributions. An ambiguous
question can introduce a speaker without adding evidence. These comparisons
are Python calculations and create no new transcript judgments or Agda
certificates. Alternative proofs may be absent from the display. The file
contains every snapshot, so filtering provides no confidentiality.

The same qualification stays with a withdrawn commitment. This reduction
of [case 05](../../sources/05-chalcedon/dialogue.txt#L15-L20) keeps only
lines 15, 16 and 20, so B first appears inside the supposition.

```text
push
B + fusion
pop
```

Starting empty, the final line leaves no speakers in scope. Under
**Speaker B left scope**, **Evidence changed** still shows `fusion` from
turn 2 as **Before only**. The hypothetical premise explains the earlier
proof without granting anything after discharge. In the full dialogue
B already spoke before `push`, and 451’s direct denial survives `pop`.

## What changes on a line?

Each case starts empty, with no documents, speakers, readings, local claims
or suppositions. Python calls [Session.turn](../../casaubon/dialogue.py)
once per line. The browser switches between saved results. Jumping back
does not replay a commitment twice.

* **After this line** shows the restored state on a `pop`. Depth counts
  open suppositions. Shared documents apply to every voice. A speaker's
  supplementary documents and local claims stay with that speaker.
  Headings preserve the case of speaker names. For example, after
  `A uses 681` and `a uses 2014`, the viewer lists 681 under `A` and
  2014 under `a`.
* **Before commitment** uses the speaker's earlier grants. Each new clash
  gets a separate judgment using the extended grants. The viewer takes
  the first proof for each available sign from the same ordered closure as
  the interpreter. A successful `by` also has a disclosure for the requested
  rule, whose derivation can differ from the first proof.
* **REPORTED** mentions a claim without adding it. **AMBIGUOUS** shows
  rival readings without choosing one. Neither yields a judgment.
* **As asked** follows the signed question, including a leading `!`.
  The opposite of a denial is an affirmation. **OPEN** means neither sign
  follows here. A signed denial and a constructive proof that no derivation
  exists are separate. [Agda](../../agda/README.md) checks emitted judgment
  contexts. It does not check this page or the historical readings.

## Try these lines

The original transcripts are linked below. These shorter inputs use the
same empty start and retain just the moves needed for the indicated checks.
The links to editions in the case guides are references. These examples
use only the local mappings.

[07 · Wills](../../sources/07-wills/dialogue.txt), lines 3, 5, 11 and 14,
should give AMBIGUOUS, OPPOSED, OPEN and SUPPORTED in order.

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

The [681 Exposition and 2014 §8 mapping](../../sources/07-wills/case.json)
shares the natural count of two. The personal count of one comes from
B's supplement. Reading the first question as natural by default would
lose the initial ambiguity.

[05 · Chalcedon](../../sources/05-chalcedon/dialogue.txt), lines 13–21,
distinguishes reporting from committing. The [451 Definition, final
confession](../../sources/05-chalcedon/case.json) grants `!fusion`.

```text
use 451
B ~ fusion
push
B + fusion
pop
B ? fusion
```

Line 16 of the original shows OPPOSED before B commits and BOTH for
the new clash. After discharge the last answer is OPPOSED again.
Try the following export and open `chalcedon.html#line-21`.

```sh
python3.12 -B -m casaubon.replay_html 05 --output chalcedon.html
```

Select B and step backward to line 20. The change shows B's hypothetical
`fusion` removed, and Local claims is empty. At line 16 the commitment
appears again. At line 14, before the supposition, there is no such claim.

[10 · Premises](../../sources/10-premises/dialogue.txt), lines 9–11,
shows two individual OPEN answers and a pooled SUPPORTED answer.
Pooling combines premises before closure. Intersecting separate closures
would miss the proof. The documents are empty throughout this exercise.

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
shows Q's local count alongside the opposing deduction from Augustine5.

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
