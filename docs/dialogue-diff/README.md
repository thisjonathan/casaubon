# Can a change of wording leave all answers unchanged?

In the [dialogue on Constantinople II](../../sources/06-one-nature/dialogue.txt#L2-L9),
A and B both ask about “one incarnate nature.” A asks whether
Christ’s humanity and divinity are united without losing their
distinction. B asks whether they blend into a single substance.
The evidence they share supports A’s claim and rules out B’s.

C asks about “one nature.” For C the question is whether we can
distinguish just one nature in Christ. C too meets an objection.
If B dropped *incarnate*, would the same objection answer both
B and C?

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

The denial of fusion does two jobs. A needs it to show that the
union preserves the distinction between humanity and divinity.
For B that denial is the whole objection. C could accept it and
still ask how many natures remain distinguishable. To rule out
C’s count of one we need the premise that there are two.

Why can B drop *incarnate* and still ask about fusion? The
[interpreter](../../casaubon/dialogue.py#L43-L76) looks up both
phrases under `nature`, so all three readings are available for
either phrase. Once a speaker chooses a reading, either wording
gives the same precise claim, or **formula**. If we also keep the
evidence fixed, the search for proofs for and against that claim
starts from identical inputs.

A reader who took *incarnate* itself to exclude fusion would bar
B’s reading of the longer form. On that account, shortening B’s
question would make a reading available that the original wording
ruled out. As the
[study of what the anathemas condemn](../studies/06-one-nature.md#what-the-anathemas-distinguish)
explains, we have only a summary of 7–8 here. The English questions
belong to a constructed exchange. The external edition was not consulted.

## Two revisions with the same answers

To vary the wording alone, we need to know each speaker’s reading.
We keep lines 2 and 4–9 of case 06, leaving out A’s first question
at line 3 because A has yet to say what *one* means.

Each replay starts empty. In both transcripts the three speakers
share just `553`, so they have the same evidence.
Each `read` selects a meaning for that speaker without committing
anyone to the claim. The `?` asks whether the evidence supports it.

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

On line 5 of each block B asks about `fusion`. The comparison
pairs the questions by that formula even though the words differ.
Both draw the same objection from the premise `!fusion` assigned
to anathemas 7–8. A and C likewise keep their respective answers
and proofs. All three rows read `typed · same verdict and grounds`.

In the JSON for these **typed** rows, `left.text` and `right.text`
preserve the different words. The list `changes` is empty because
the verdict and the selected proofs agree.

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

B’s change of meaning left the verdict intact. Could a speaker
keep the same meaning and get a different verdict? In the
[wills dialogue](../../sources/07-wills/dialogue.txt) of case 07,
A and B share Constantinople III (`681`) and each asks “one will”
twice. Between questions A settles what *will* means, while B
keeps the same reading and adds a source.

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

Cairo also counts two natural wills. That gives us a way to
change A’s grounds alone. If we substitute Cairo for the council,
we can still infer from two natural wills that there cannot be
just one. A’s answer remains OPPOSED, but the proof now cites
§8 for the count of two. Only `grounds` changes on that **typed** row.

## Compare two dialogue transcripts offline

Even when we compare case 07 with itself, the program cannot
pair A’s ambiguous question. Without a reading it has no formula
to match. The first command shows the two separate diagnostics
alongside ten typed matches. The second compares two different
UTF-8 [dialogue files](../dialogues/README.md), cases 07 and 10,
and returns the rows as JSON. Run both from the repository root.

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

To check whether changing the wording preserves all three
speakers’ verdicts and grounds, save the two case 06 blocks as
`left.txt` and `right.txt`. Compare them from the repository root.

```sh
python3.12 -B -m casaubon.dialogue_diff left.txt right.txt
```

To see what happens when B keeps the words but changes the
reading, use the second block as `left.txt` and a copy with
`B read nature number` on line 4 as `right.txt`. Run the same
command again.

In a shorter version of case 07 we can see both kinds of change
in one comparison. The Python interface takes one string per
physical line. Switching A to the personal reading gives a
**meaning** row. Removing Cairo leaves both of B’s questions
available for **typed** matches, but only the second loses its
proof. The last check swaps sources for the natural count alone.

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

If two questions have the same formula, can we still tell where
the speaker chose that reading? Here A’s choice trades places
with a comment. In both copies A asks about natural wills on
line 3. With no grants, both answers remain OPEN in this fragment.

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

The display puts **reading lines** beside **readings**, so we
can trace A’s choice to line 1 on the left and line 2 on the
right. In JSON, `reading_lines` mirrors `readings` by speaker and
term, locating each active `read` by physical line from 1.
Repeating a choice updates its line for later questions. A `pop`
restores both choice and line.

Diagnostics also record the readings in force, with an empty map
for a speaker without readings. A pool must use an explicit formula,
so it needs no reading. The display still shows each member’s
choices. Reading lines affect neither matching nor proof comparison.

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

On **meaning** rows, `wording_candidates` counts questions with
the same actor and normalized wording on each side. The program
sets aside diagnostics and matches by formula before counting.
The totals stay fixed throughout the second pass, when the program
pairs questions by wording. They show the alternatives without
settling which pairing A intended.

## How to read a row

Why did the program pair the numerical question with the first
of A’s two questions? In both passes it takes the left questions
in order and gives each the earliest unused right match. Both
passes require the same actor, whether a single speaker or a
pool. Names are case sensitive, and pool order matters. `A&B`
pools premises within one replay. The two files stay independent.

* **typed** matches take priority. The canonical signed formula
  (the claim with its affirmation or denial) can match across reordering
  or a switch from phrase to formula.
* **meaning** pairs remaining typed questions by wording, ignoring
  comments, case, and whitespace runs. Unpaired typed questions give
  **deletion** on the left and **insertion** on the right.
* AMBIGUOUS and ILL-TYPED questions stay in separate **diagnostic**
  rows on each side. The program never guesses a reading.

Rows follow left order, then unused right lines. Occurrences count
how often each actor asks about each signed formula in that file.
Even repeated matches by formula are provisional. Inserting an
identical question early can shift later matches and leave the last
occurrence marked as inserted. The pairing alone cannot tell us
where the edit occurred.

Repeated questions can also show what depended on a temporary
assumption. In [case 10](../../sources/10-premises/dialogue.txt)
A says that Mary bore a child, and B says that the Word is God.
The pool asks four times whether Mary is Mother of God. At line 6
the answer is OPEN. Once B identifies Mary’s child with the Word,
the pool can prove the title at line 11 (SUPPORTED). A then denies
the title, so at line 13 the pool has both a proof and a denial
(BOTH). At line 16 the answer returns to OPEN because `pop`
removes the trial identity and denial.

All four questions can match across files even if the suppositions
differ. The line numbers of open `push` commands record the scope
of each question without constraining matches. Later readings
never rewrite saved questions.

`compare(left, right, left_label="left", right_label="right")` returns the
same list as `--json`. Labels identify errors in raised `ValueError`s.
Each row has `kind`, `left`, `right` (null for an absent side), and
`changes`. The JSON fields `documents` and `local` give the effective
context for a question with a formula. The program retains original
question text, readings, and proof turn numbers.

Only **typed** matches test verdict and grounds. For the grounds,
the program compares the selected proof trees for both signs,
including the rules used and the document or local speaker
supplying each premise. Renumbering local turns alone has no
effect. Gaining or losing a proof changes the grounds. Unused
grants and alternative proofs do not count.

The tool keeps both question lists in memory and makes two matching
passes without searching for an optimal edit script or truncating
results. It writes no certificates.

What do the certificates for the original dialogue about nature
establish? In [answers 52–54](../../agda/Sessions.agda#L691-L732)
the signed denial of fusion supplies a premise for A and an
objection to B. For B’s answer to be OPPOSED, we also need to
show that fusion itself cannot be derived. A separate proof maps
any derivation of fusion in that context to the empty type.
That proof establishes constructive non-derivability.
[Agda](../../agda/README.md#what-the-check-establishes) checks
the emitted contexts. The revised questions and their alignment
are Python checks.
