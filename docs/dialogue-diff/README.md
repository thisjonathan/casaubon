# Compare two dialogue transcripts offline

From the repository root, pass two UTF-8 [dialogue files](../dialogues/README.md).
Start with an unchanged baseline or compare different cases.

```sh
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/07-wills/dialogue.txt
python3.12 -B -m casaubon.dialogue_diff sources/07-wills/dialogue.txt sources/10-premises/dialogue.txt --json
```

Each replay starts empty, without documents, commitments, readings or open
suppositions. Every physical line goes through `Session.turn`. Only explicit
`?` moves get rows. Commitments, reports, rule attempts and clash checks
can affect replay but never stand in for questions. A rejected command stops
the comparison with file and line, exit 2 and no partial report. An unmatched
opening points to the innermost outstanding `push`.

## Change one reading or one source

[Case 07](../../sources/07-wills/dialogue.txt) gives AMBIGUOUS, OPPOSED,
OPEN and SUPPORTED at lines 3, 5, 11 and 14. Run this reduced hypothetical
comparison in Python. Pass one string per physical line.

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

A switches from counting natural wills to counting personal wills. The two
answers concern different propositions. B's first OPEN stays OPEN and the
second answer changes from SUPPORTED to OPEN. OPEN applies only to this
fragment. The [local mapping](../../sources/07-wills/case.json) gives two
natural wills under 681, “Exposition, natural volitions and action”. An
exact-count rule derives the denial of one. The 2014 mapping at “§8,
natural faculties and personal will” grants both two natural wills and one
personal will. Reading that personal count back into 681 would change the
example. See the [edition links](../../sources/07-wills/README.md).
This compares editorial mappings without consulting the linked editions.

## Where did the reading come from?

B asks about one personal will twice in case 07. Although the answer
changes at line 14, both questions still depend on the reading B chose
at line 10. The new grounds come from the document B added at line 13.
Moving the reading command alone has a different effect, as this
hypothetical pair shows. Run it offline from the repository root.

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

Both questions on line 3 count natural wills. With no grants, both
answers are OPEN in this fragment. The display puts **reading lines**
beside **readings** so the reader can locate the choice even when its
meaning and the grounds for the answer stay the same.

In JSON, `reading_lines` mirrors `readings` by speaker and term. Each
number identifies the last active `read` command in that file, counting
physical lines from 1. Repeating a choice updates its line for later
questions. A `pop` restores the earlier choice and line together.
Diagnostics retain the same snapshot, with an empty map for a speaker
who has chosen no readings. A pooled question shows each speaker’s
choices separately even though its explicit formula needs none of them.
These lines describe the available readings and play no part in matching
questions or comparing proofs.

## When the same phrase has several readings

In this hypothetical comparison, each formula occurs once. Two left
questions still compete for the same right question.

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

* First match the same case-sensitive actor and canonical signed formula,
  even across reordering or a switch from phrase to formula. Pool order
  matters. `A&B` pools their premises within one replay. The comparison
  never pools the two files.
* Then match remaining typed questions by actor and identical wording
  ignoring comments, case and whitespace runs. These are **meaning** rows.
  Inspect both readings and formulas before comparing the answers.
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
Inspect `documents` and `local` in JSON for the effective context. Original
question text, readings and proof turn numbers are retained.

The tool keeps both question lists in memory and makes two matching passes,
without searching for an optimal edit script or truncating results. It writes
no certificates. Signed denial differs from constructive non-derivability.
[Agda](../../agda/README.md) checks emitted contexts and does not verify
this alignment.
