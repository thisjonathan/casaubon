# Can a change of wording leave all answers unchanged?

In the [dialogue on Constantinople II](../../sources/06-one-nature/dialogue.txt#L2-L9),
A and B ask about “one incarnate nature.” C asks about “one nature.”
B and C both meet an objection. If we shortened B’s question to
match C’s, would the same argument answer both?

**The two objections would still differ.** As long as each speaker
keeps the same reading, all three can exchange the long and short
forms without changing a single answer or its grounds. We can see
what makes the difference by shortening B’s question first and then
letting B adopt C’s reading. Only the second edit changes the argument
against B’s claim.

## What does the objection rule out?

The [local account of anathemas 7 and 8](../../sources/06-one-nature/README.md)
describes two uses of the word *nature*. In 7 a speaker distinguishes
two natures and goes on to divide Christ into two individuals. In 8
a speaker appeals to “one incarnate nature” to argue that Christ’s
humanity and divinity blend into a single substance. The
[editorial mapping of `553`](../../sources/06-one-nature/case.json#L16-L30)
takes anathemas 7–8 to rule out that blending (fusion) and to count
two natures. Those two premises explain why B and C can both receive
the answer OPPOSED for different reasons.

| Speaker | Reading of either phrase | Answer | Grounds |
| --- | --- | --- | --- |
| A | Union without fusion or division (`united`) | SUPPORTED | Union and the denial of division from 4–5, together with the denial of fusion |
| B | Fusion (`fusion`) | OPPOSED | The direct denial `!fusion` |
| C | Exactly one nature (`count(natures,one)`) | OPPOSED | The count of two excludes one on the same axis |

For A, *one* expresses how Christ’s humanity and divinity are united.
That is why the very denial that defeats B completes A’s proof.
C could accept that denial and still face an objection. Only C takes
*one* as an exact count of the natures we can distinguish in Christ,
and a count of two excludes one.

The [interpreter](../../casaubon/dialogue.py#L43-L76) looks up both
phrases under `nature`. Once a speaker chooses a reading,
either wording gives the same precise claim, or **formula**. In any
fixed context the search for proofs for and against that claim
therefore starts from identical inputs.

A reader who took *incarnate* itself to exclude fusion would bar
B’s reading of the longer form. On that account, shortening B’s
question would make a reading available that the original wording
ruled out. As the
[study of the anathemas](../studies/06-one-nature.md#what-the-anathemas-distinguish)
explains, we have only a summary of 7–8 here. The English questions
belong to a constructed exchange. The external edition was not consulted.

## Two revisions with the same answers

The first transcript keeps lines 2 and 4–9 of case 06. We leave out
A’s first question at line 3 because A has yet to say what *one*
means. Both transcripts start empty. All three speakers share just
`553`, so they have the same evidence. Each `read` selects a meaning
for that speaker without committing anyone to the claim. The `?`
asks whether the evidence supports it.

```text
use 553
A read nature union
A ? one incarnate nature
B read nature fusion
B ? one incarnate nature
C read nature number
C ? one nature
```

In the first revision we imagine A and B dropping *incarnate*
and C adding it. Each speaker keeps the same reading.

```text
use 553
A read nature union
A ? one nature
B read nature fusion
B ? one nature
C read nature number
C ? one incarnate nature
```

On line 5 of each block, B asks whether Christ’s humanity and
divinity fuse. The comparison pairs B’s two questions because both
have the formula `fusion`. In each version the objection comes
straight from `!fusion` in anathemas 7–8. The heading of B’s row
reads `typed · same verdict and grounds`. A and C each get that
heading too. In the JSON for all three **typed** rows, `left.text`
and `right.text` preserve the different words, and `changes` is
empty because the verdict and selected proofs agree.

For the second revision we change just line 4 of the block above
to `B read nature number`. Comparing the two revisions, we now find
“one nature” on both sides of B’s row. On the left B still asks
about fusion. On the right B asks whether we can distinguish exactly
one nature, `count(natures,one)`. The count of two now supplies the
objection. Both verdicts are OPPOSED.

The label `meaning changed (same wording)` tells us why the
identical verdicts can be misleading. On a **meaning** row the words
let us pair the questions, but the formulas differ, so the program
skips the comparison of verdicts and grounds. Here an empty
`changes` list says nothing about agreement.

If we compare the first transcript directly with the second revision,
we lose even the common wording. With neither formula nor wording
to connect B’s questions, the old one appears as a deletion and the
new one as an insertion.

## Change one reading or one source

To see what a change of evidence can do, we need two questions
with the same formula. In [case 07](../../sources/07-wills/dialogue.txt),
“one will” gets AMBIGUOUS, OPPOSED, OPEN, and SUPPORTED at lines 3,
5, 11, and 14. Only the last two replies answer the same claim.

A and B share Constantinople III (`681`) so that we can vary the
reading while keeping the evidence fixed. At line 3 A has yet to
say what kind of will to count. By line 5 A is counting natural
faculties. The [local mapping](../../sources/07-wills/case.json) of
“Exposition, natural volitions and action” counts two natural wills.
Two such wills rule out just one. At line 11 B asks whether the
acting subject has one personal will. Neither that claim nor its
denial follows from these clauses and rules, so B gets OPEN.

B keeps the personal reading chosen at line 10. The replay viewer
shows B adding the Cairo agreement (`2014`) at line 13. The local
mapping of Cairo’s “§8, natural faculties and personal will” grants
one personal will. That is why the timeline shows B can already
prove the claim at 13, before asking again at 14. Reading that count
back into the council would erase the difference between B’s answers.
The [edition links](../../sources/07-wills/README.md) identify both sources.
Neither external edition was consulted.

We can isolate Cairo’s contribution by comparing the transcript
with a copy in which `B uses none` replaces `B uses 2014` at line 13.
B’s answer at line 11 stays OPEN. At line 14 it goes from SUPPORTED
to OPEN. This time the question stays the same and B loses the
proof, so the **typed** row records both `verdict` and `grounds`
in `changes`.

For A’s question about natural wills we can change the grounds
alone. If we substitute Cairo for the council, we can still infer
from two natural wills that there cannot be just one. A’s answer
remains OPPOSED, but the proof now cites §8 for the count of two.
Only `grounds` changes on that **typed** row.

## Compare two dialogue transcripts offline

From the repository root, the first command compares case 07 with
itself. The second compares two UTF-8 [dialogue files](../dialogues/README.md)
and returns the rows as JSON.

```sh
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/07-wills/dialogue.txt
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/10-premises/dialogue.txt --json
```

Both files undergo strict UTF-8 decoding, left then right, before
either replay. A damaged comment can thus take precedence over a
rejected command in the other file. In
`right.txt:8 Invalid UTF-8 at byte 107.` the line and byte of the
invalid sequence’s start both count from 1 at the beginning of the
file. Python’s `str.splitlines()` counts CRLF as one break and
recognizes Unicode line separators.

Each replay starts without documents, commitments, readings, or open
suppositions. `Session.turn` processes every physical line, but only
explicit `?` moves get rows. Commitments, reports, rule attempts, and
clash checks supply no questions.

In either output mode the first decoding failure or rejected command
goes to stderr with file and line. Nonprinting characters are escaped.
An unclosed supposition points to the innermost outstanding `push`.
These errors leave stdout empty and exit with status 2.

### Reproducing the revisions

With the two case 06 blocks saved as `left.txt` and `right.txt`,
compare them from the repository root.

```sh
python3.12 -B -m casaubon.dialogue_diff left.txt right.txt
```

To compare the two revisions, use the second block as `left.txt`
and a copy with `B read nature number` on line 4 as `right.txt`.
Run the same command again.

The Python interface takes one string per physical line. In this
reduction of case 07, switching A to the personal reading gives a
**meaning** row. Removing Cairo from B’s evidence leaves the first
OPEN intact and takes the second answer from SUPPORTED to OPEN.
The last check swaps sources for the natural count.

```python
from casaubon.dialogue_diff import compare, render

left = ["use 681", "A read will natural", "A ? one will",
        "B read will personal", "B ? one will", "B uses 2014", "B ? one will"]
right = left.copy()
right[1] = "A read will personal"
right[5] = "B uses none"
rows = compare(left, right)
print(render(rows))
assert [r["kind"] for r in rows] == ["meaning", "typed", "typed"]
assert rows[2]["changes"] == ["verdict", "grounds"]

# Same inference and verdict, different direct premise origin.
question = "A ? count(naturalwills,one)"
assert compare(["use 681", question], ["use 2014", question])[0]["changes"] == ["grounds"]
```

### Where did the reading come from?

Moving a reading can leave it in force. Here a comment trades
places with A’s choice. Both questions on line 3 still count natural
wills and, with no grants, both remain OPEN in this fragment.

```sh
python3.12 -B - <<'PY'
from casaubon.dialogue_diff import compare, render

left = ["A read will natural", "#", "A ? one will"]
right = ["#", "A read will natural", "A ? one will"]
row, = compare(left, right)
print(render([row]))
assert row["left"]["reading_lines"] == {"A": {"will": 1}}
assert row["right"]["reading_lines"] == {"A": {"will": 2}}
assert row["kind"] == "typed" and row["changes"] == []
PY
```

Beside **readings** the display gives **reading lines**. In JSON,
`reading_lines` mirrors `readings` by speaker and term, locating each
active `read` by physical line from 1. Repeating a choice updates
its line for later questions. A `pop` restores both choice and line.

Diagnostics keep this snapshot too, with an empty map for a speaker
without readings. Pools show each member’s choices even though the
explicit formula needs none. Reading lines affect neither matching
nor proof comparison.

### When the same phrase has several readings

In the reduced exchange about nature, each speaker asks once.
Suppose instead that A alone asks “one nature” first about union
and then about fusion. If the other copy has only A’s numerical
question, either earlier question could be its counterpart.

```python
from casaubon.dialogue_diff import compare, render

left = ["A read nature union", "A ? one nature",
        "A read nature fusion", "A ? one nature"]
right = ["A read nature number", "A ? one nature"]
rows = compare(left, right)
print(render(rows))
assert rows[0]["wording_candidates"] == {"left": 2, "right": 1}
```

The **meaning** row pairs union with number and shows
`wording candidates: left 2, right 1`. Fusion appears as a deletion.
Why does each occurrence still say `1/1`? A asks about each formula
once, but uses the same words twice on the left.

On **meaning** rows, `wording_candidates` counts questions left for
that actor and normalized wording after excluding diagnostics and
first-pass matches. The totals stay fixed throughout the second pass.
They show the alternatives without settling which pairing A intended.

## How to read a row

Both passes require the same actor. Names are case sensitive.
Pool order matters. `A&B` pools premises within one replay. The two
files stay independent.

* **typed** matches take priority. The canonical signed formula
  (the claim with its affirmation or denial) can match across reordering
  or a switch from phrase to formula.
* **meaning** pairs remaining typed questions by wording, ignoring
  comments, case, and whitespace runs. Unpaired typed questions give
  **deletion** on the left and **insertion** on the right.
* AMBIGUOUS and ILL-TYPED questions stay in separate **diagnostic**
  rows on each side. Comparing case 07 with itself thus gives ten
  typed matches and two diagnostics. No reading is guessed.

Each pass takes the earliest unused right match for each left question.
Rows follow left order, then unused right lines. Occurrences count
each actor/formula group per file. Repeated matches are provisional.
Inserting an identical question early can shift later matches and
leave the last occurrence marked as inserted. The pairing alone
cannot tell us where the edit occurred.

Open `push` line numbers record scope without constraining matches.
In [case 10](../../sources/10-premises/dialogue.txt) the pool asks four
times whether Mary is Mother of God. Lines 6, 11, 13, and 16 yield
OPEN, SUPPORTED, BOTH, and OPEN. The last answer returns to OPEN
because `pop` removes the trial identity and denial. Later readings
never rewrite saved questions.

`compare(left, right, left_label="left", right_label="right")` returns the
same list as `--json`. Labels identify errors in raised `ValueError`s.
Each row has `kind`, `left`, `right` (null for an absent side), and `changes`.
Only **typed** matches test verdict and grounds. Grounds compare the selected
proof trees for both signs, including rule and document origins or local
speaker. Local turn renumbering alone is ignored. Adding or losing a proof
changes grounds too. Unused grants and alternative proofs do not count.
The JSON fields `documents` and `local` give the effective context. Original
question text, readings, and proof turn numbers are retained.

The tool keeps both question lists in memory and makes two matching passes,
without searching for an optimal edit script or truncating results. It writes
no certificates. In [answers 52–54](../../agda/Sessions.agda#L691-L732)
the signed denial of fusion supplies a premise for A and an objection
to B. A separate proof maps any derivation of fusion in that context
to the empty type. That proof establishes constructive non-derivability.
[Agda](../../agda/README.md#what-the-check-establishes) checks the emitted
contexts. The revised questions and their alignment are Python checks.
