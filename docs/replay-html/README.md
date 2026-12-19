# Replay a dialogue offline

From the repository root, choose a case number or slug and a fresh output path.

```sh
python3 -m casaubon.replay_html 07 --output wills.html
python3 -m casaubon.replay_html procession --output procession.html
```

Open the UTF-8 HTML file directly in a browser. All data, styles and controls
are in the file. The command refuses to overwrite an existing file. It
finishes replay before opening the destination.

Tab to **Previous** or **Next** and press Space or Enter. At the ends these
buttons keep focus and do nothing. Tab to **Line** to choose any physical
line, including comments and blank lines. Use Up and Down to step, or Home
and End for the first and last lines. Tab to a document and press Enter to
inspect its direct signed grants and passage labels. With scripts disabled,
scroll through the complete annotated transcript. Disclosures still work.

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
