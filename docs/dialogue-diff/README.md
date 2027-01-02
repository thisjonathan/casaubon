# Can a change of wording leave all answers unchanged?

In the [dialogue on Constantinople II](../../sources/06-one-nature/dialogue.txt#L2-L9),
A and B ask about “one incarnate nature.” C asks about “one nature.”
B and C both meet an objection. If we shortened B’s question to
match C’s, would the same argument answer both?

**The two objections would still differ.** Suppose B first adopts
C’s wording and then takes the words in C’s sense. B gets the
same verdict throughout, but the grounds change with the second
revision.

## What does the objection rule out?

The [local account of anathemas 7 and 8](../../sources/06-one-nature/README.md)
describes two uses of the word *nature*. In 7 a speaker distinguishes
two natures and goes on to divide Christ into two individuals. In 8
a speaker appeals to “one incarnate nature” to argue that Christ’s
humanity and divinity blend into a single substance. The
[editorial mapping of `553`](../../sources/06-one-nature/case.json#L16-L30)
takes anathemas 7–8 to rule out that blending (fusion) and to count
two natures. Which of these premises bears on each question depends
on what the speaker means by *one*.

| Speaker | Reading of either phrase | Answer | Grounds |
| --- | --- | --- | --- |
| A | Union without fusion or division (`united`) | SUPPORTED | Union and the denial of division from 4–5, together with the denial of fusion |
| B | Fusion (`fusion`) | OPPOSED | The direct denial `!fusion` |
| C | Exactly one nature (`count(natures,one)`) | OPPOSED | The count of two excludes one on the same axis |

The same denial of fusion that completes A’s proof answers B’s
question outright. C could accept that denial and still face
an objection, since only C takes *one* to count the natures
we can distinguish in Christ.

All three readings are available for either phrase because the
[interpreter](../../casaubon/dialogue.py#L43-L76) looks up both
under `nature`. Once a speaker chooses a reading, either
wording gives the same precise claim, or **formula**. With the
evidence fixed, the search for proofs for and against that claim
therefore starts from identical inputs.

A reader who took *incarnate* itself to exclude fusion would bar
B’s reading of the longer form. On that account, shortening B’s
question would make a reading available that the original wording
ruled out. As the
[study of what the anathemas condemn](../studies/06-one-nature.md#what-the-anathemas-distinguish)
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

The comparison pairs B’s questions on line 5 of the two blocks
because both have the formula `fusion`. Both draw the same objection
from the premise `!fusion` assigned to anathemas 7–8. All three
speakers’ rows read `typed · same verdict and grounds`. In the JSON
for these **typed** rows, `left.text` and `right.text` preserve the
different words, and `changes` is empty because the verdict and
selected proofs agree.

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

To see what a change of evidence does to an argument, we need to
hold the formula fixed. In the [wills dialogue](../../sources/07-wills/dialogue.txt)
of case 07, A and B share Constantinople III (`681`) and each asks
“one will” twice. Only B has settled on a reading the first time.

A’s first question is AMBIGUOUS at line 3. By line 5 A is counting
natural faculties and gets OPPOSED. The [local mapping](../../sources/07-wills/case.json)
of “Exposition, natural volitions and action” grants two natural
wills, which rules out just one.

B chooses the personal reading at line 10 and asks twice whether
the acting subject has one personal will. At line 11 the answer is
OPEN because neither the claim nor its denial follows from the
selected council clauses and rules. At line 13 B adds the Cairo
agreement (`2014`). The mapping of “§8, natural faculties and personal will”
grants one personal will, so B already has the proof a line before
getting SUPPORTED at line 14. Reading that count back into the council
would erase the difference between B’s answers. The
[source notes and edition links](../../sources/07-wills/README.md)
identify both passages. Neither external edition was consulted.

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

The Python interface takes one string per physical line. This
reduction of case 07 combines two edits in one comparison. Switching
A to the personal reading gives a **meaning** row. Removing Cairo
leaves both of B’s questions available for **typed** matches.
The last check swaps sources for the natural count alone.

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
