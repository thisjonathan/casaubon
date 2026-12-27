# Can a change of wording leave all answers unchanged?

In the [dialogue on Constantinople II](../../sources/06-one-nature/dialogue.txt#L2-L9),
A and B ask about “one incarnate nature.” C asks about “one nature.”
B and C both meet with an objection. Has C lost anything by dropping
*incarnate*?

**All three speakers can exchange the long and short forms without
changing a single answer or its grounds.** Yet B could take up C’s
reading and still hear OPPOSED for an entirely different reason.
A record of verdicts alone would make the two revisions look alike.

## What does the objection rule out?

The [local account of anathemas 7 and 8](../../sources/06-one-nature/README.md)
distinguishes dividing Christ from confusing his natures. In the
[editorial mapping of `553`](../../sources/06-one-nature/case.json#L16-L30),
anathemas 7–8 supply both a denial of fusion and a count of two natures.
The first of these grants does double duty.

| Speaker | Reading of either phrase | Answer | Grounds |
| --- | --- | --- | --- |
| A | Union without fusion or division (`united`) | SUPPORTED | Union and the denial of division from 4–5, together with the denial of fusion |
| B | Fusion (`fusion`) | OPPOSED | The direct denial `!fusion` |
| C | Exactly one nature (`count(natures,one)`) | OPPOSED | The count of two excludes one on the same axis |

The denial that defeats B completes A’s proof. C could accept that
denial and still have to explain how a count of one could stand
alongside two. Only C’s reading makes the numeral an exact count.

The crucial choice precedes any appeal to the council. The
[interpreter](../../casaubon/dialogue.py#L43-L76) assigns both English
forms to the same entry for `nature`. Once a speaker chooses a sense,
either form asks for the same proposition. With the same premises and
rules, the search for a proof of each sign therefore has identical
inputs. This holds even in a context where the answer would differ
from the one in the table.

A reader who took *incarnate* itself to exclude fusion would bar B’s
reading of the longer form. The dialogue allows it. The
[study of the anathemas](../studies/06-one-nature.md#what-the-anathemas-distinguish)
explains the limits of the local evidence. These English questions
belong to a constructed exchange. The external edition was not consulted.

## Two revisions with the same answers

The first transcript retains lines 2 and 4–9 of case 06. Each replay
starts empty. Only the document `553` is shared among the speakers,
and each `read` selects a sense for that speaker without committing
anyone to the claim.

```text
use 553
A read nature union
A ? one incarnate nature
B read nature fusion
B ? one incarnate nature
C read nature number
C ? one nature
```

In the hypothetical revision A and B shorten their questions and C
expands the last one.

```text
use 553
A read nature union
A ? one nature
B read nature fusion
B ? one nature
C read nature number
C ? one incarnate nature
```

Comparing these transcripts gives three **typed** matches. Each row
preserves both questions in `left.text` and `right.text`. The empty
`changes` list records agreement in verdict and selected proofs even
though the words differ.

Suppose we change just line 4 of the revised transcript to
`B read nature number`. Comparing the two versions of that transcript
pairs B’s unchanged words in a **meaning** row. Both answers are
OPPOSED, but B now faces the same objection as C.
If we compared this last version directly with the first transcript,
both B’s wording and formula would differ. B’s old question would
appear as a deletion and the new one as an insertion.

## Change one reading or one source

What if a speaker keeps both the words and the reading but gains a
new premise? In [case 07](../../sources/07-wills/dialogue.txt), “one
will” gives AMBIGUOUS, OPPOSED, OPEN and SUPPORTED at lines 3, 5, 11
and 14. A counts natural faculties, while B asks about the will of
the acting subject.

The [local mapping](../../sources/07-wills/case.json) gives two natural
wills under Constantinople III (`681`), “Exposition, natural volitions
and action”. The exact-count rule therefore excludes one natural will
while leaving B’s question OPEN in this fragment. The Cairo agreement
(`2014`), “§8, natural faculties and personal will”, grants both two
natural wills and one personal will. Reading that personal count back
into the council would erase the difference B encounters on adding
Cairo. The [edition links](../../sources/07-wills/README.md) identify
the sources behind the mappings. Neither external edition was consulted.

B asks about one personal will twice in case 07. Although the answer
changes at line 14, both questions still depend on the reading B chose
at line 10. The new grounds come from the document B added at line 13.
Even if we ask only about natural wills, the two documents remain
distinguishable. Either one rules out a single natural will by the
same inference, but the proof identifies which passage supplied
the count of two.

## Compare two dialogue transcripts offline

From the repository root, the first command compares case 07 with
itself. The second compares two UTF-8 [dialogue files](../dialogues/README.md)
and returns the rows as JSON.

```sh
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/07-wills/dialogue.txt
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/10-premises/dialogue.txt --json
```

The comparator decodes the left file and then the right as strict UTF-8
before replaying either. A damaged comment can therefore take precedence
over a rejected command in the other file. For example,
`right.txt:8 Invalid UTF-8 at byte 107.` locates the start of the invalid
sequence on line 8, counting bytes from the start of the file. Both counts
start at 1. Physical lines follow Python’s `str.splitlines()`, so CRLF
counts as one break and a Unicode line separator also starts a new line.
In both text and JSON modes the first decoding failure goes to stderr
with nonprinting characters escaped. The command exits 2 with empty stdout.

Each replay starts empty, without documents, commitments, readings or open
suppositions. Every physical line goes through `Session.turn`. Only explicit
`?` moves get rows. Commitments, reports, rule attempts and clash checks
can affect replay but never stand in for questions. A rejected command stops
the comparison with file and line, exit 2 and no partial report. An unmatched
opening points to the innermost outstanding `push`.

### Reproducing the revisions

With the two case 06 blocks saved as `left.txt` and `right.txt`,
the same command accepts the reduced transcripts.

```sh
python3.12 -B -m casaubon.dialogue_diff left.txt right.txt
```

The Python interface takes one string per physical line. In this
reduction of case 07, A switches to the personal reading while B
loses Cairo. A’s question changes meaning. B’s first OPEN stays OPEN
and the second answer changes from SUPPORTED to OPEN. The last check
isolates the change of source for the natural count.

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

In case 07 B’s grounds change while the reading stays at line 10.
Here a comment trades places with A’s choice. The reading moves,
but both questions on line 3 still count natural wills. With no
grants, both answers are OPEN in this fragment.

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

The display puts **reading lines** beside **readings**.
In JSON, `reading_lines` mirrors `readings` by speaker and term. Each
number identifies the last active `read` command in that file, counting
physical lines from 1. Repeating a choice updates its line for later
questions. A `pop` restores the earlier choice and line together.
Diagnostics retain the same snapshot, with an empty map for a speaker
who has chosen no readings. A pooled question shows each speaker’s
choices separately even though its explicit formula needs none of them.
These lines describe the available readings and play no part in matching
questions or comparing proofs.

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
All three formula occurrences remain `1/1`. On each **meaning** row,
`wording_candidates` counts unmatched typed questions for that actor and
normalized wording immediately after the first pass. Diagnostics and
first-pass matches are excluded. The totals stay fixed as the second pass
pairs questions in order. They show how many choices existed, without
establishing which pairing the speakers intended.

## How to read a row

* The first pass matches the same case-sensitive actor and canonical signed formula,
  even across reordering or a switch from phrase to formula. Pool order
  matters. `A&B` pools their premises within one replay. The comparison
  never pools the two files.
* The second pass matches remaining typed questions by actor and identical wording
  ignoring comments, case and whitespace runs. These are **meaning** rows.
  The two verdicts answer different questions.
  Different wording and different formulas give **deletion** and **insertion**.
* Each pass takes the earliest unused right occurrence for each left question.
  Rows follow left order, then unused right lines. Occurrence numbers count
  each actor/formula group in its own file. Repeats are provisional.
  Inserting an identical question early can shift later matches and leave
  the last occurrence marked as inserted. Typed matches take precedence
  even when the same phrase changes sense elsewhere. This is no claim about
  edit history.
* AMBIGUOUS and ILL-TYPED questions remain separate **diagnostic** rows on
  each side, even for identical files. Thus the case 07 baseline has ten
  typed matches and two diagnostics. No reading is guessed.
* Open push line numbers show the scope at each question. They do not
  constrain pairing. In [case 10](../../sources/10-premises/dialogue.txt)
  the four pooled title queries at lines 6, 11, 13 and 16 yield OPEN,
  SUPPORTED, BOTH and OPEN. The hypothetical identity and denial vanish
  on `pop`. A later reading never rewrites a saved question.

`compare(left, right, left_label="left", right_label="right")` returns the
same list as `--json`. Labels identify errors in raised `ValueError`s.
Each row has `kind`, `left`, `right` (null for an absent side) and `changes`.
Only **typed** matches test verdict and grounds. Grounds compare the selected
proof trees for both signs, including rule and document origins or local
speaker. Local turn renumbering alone is ignored. Adding or losing a proof
changes grounds too. Unused grants and alternative proofs do not count.
The JSON fields `documents` and `local` give the effective context. Original
question text, readings and proof turn numbers are retained.

The tool keeps both question lists in memory and makes two matching passes,
without searching for an optimal edit script or truncating results. It writes
no certificates. In [answers 52–54](../../agda/Sessions.agda#L691-L732)
the signed denial of fusion supplies a premise for A and an objection
to B. A separate proof maps any derivation of fusion in that context
to the empty type. That proof establishes constructive non-derivability.
[Agda](../../agda/README.md#what-the-check-establishes) checks the emitted
contexts. The revised questions and their alignment are Python checks.
