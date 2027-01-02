# Check a dialogue before emitting certificates

If the honour paid to an image of Christ reaches Christ himself, can
we also say of the image that it suffered in the flesh?

In case 08, we choose an icon of Christ and read the Definition of
Nicaea II (`787`) as permitting its veneration. Whom would we honour
by venerating it? On line 6, A invokes the rule `honour`. The honour
would reach the Word because he is the person the icon depicts.

A then asks whether the icon and the Word are the same person and
whether the icon suffered in the flesh. Replay displays both questions,
yet the judgments for Agda skip from line 6 to line 9.

Before we prepare proofs for Agda, we can use the linter to find
questions the interpreter could not turn into claims. The first command
checks all the case transcripts. The second isolates case 08 and treats
warnings as grounds for failure. The third checks a single dialogue
supplied on standard input.

Run the commands from the repository root with Python 3.10 or newer.

```sh
python3 -m casaubon.lint sources/*/dialogue.txt
python3 -m casaubon.lint --strict --json sources/08-images/dialogue.txt
python3 -m casaubon.lint < sources/07-wills/dialogue.txt
```

The linter runs each UTF-8 transcript in memory with no initial sources,
speakers, readings, or suppositions. It leaves files untouched and emits
no certificates. Omit filenames to read standard input through EOF.

## Reading the results

The first command flags both questions in case 08. On line 7, the
[dialogue language](../dialogues/README.md) requires both arguments
of `sameperson` to name persons. On line 8, the subject of `suffered`
must also be a person. The warning identifies the offending argument
and tells us what kind of thing `icon` names.

```text
sources/08-images/dialogue.txt:8: warning ILL-TYPED suffered argument 1 needs Person, got icon (Image).
```

If you meant to ask whether Christ suffered, replace `icon` with `word`
on line 8. We keep `icon` to show that the rule about honour does
not let us attribute Christ’s suffering to his image. Neither warning
amounts to a denial. In both cases the interpreter has no claim
to judge.

On line 9, A asks whether honour paid to the same icon reaches the
Father. Only the proposed recipient has changed since line 6. The
Father, like the Word, is a person, so the linter gives no warning.
The selected passages and rules establish neither the claim nor its
denial. Replay therefore reports `OPEN`, a judgment Agda can check
for this fragment.

When preparing a dialogue, we can use the diagnostic code to tell
which problems would stop replay.

| Code | Meaning |
| --- | --- |
| `AMBIGUOUS` or `ILL-TYPED` | The interpreter displays the problem and declares the speaker without adding a claim. These warnings allow demonstrations like cases 07 and 08. |
| `REJECTED` | The interpreter rejected the move. Check the command, document code, reading, rule, pooled question or unmatched `pop`. Only the line counter advances. |
| `UNCLOSED` | The indicated `push` still needs a `pop` at the end of the input. |
| `INPUT` | The input could not be read or decoded. The linter skips that input and continues with later files. |

File replay stops at the first rejection. The linter continues, so a
rejected move that leaves a speaker undeclared may explain a later
rejection. A type error like the one on line 8 causes rejection if
the question pools several speakers’ evidence. Blocked rules, opposed
answers, and conflicts are valid results.

Diagnostics go to standard output in argument order, then line order.
`--json` prints one array with `file`, `line`, `severity`, `code`, and `message`
per diagnostic. Standard input appears as `<stdin>`. Lines count from 1,
including comments and blank lines. An unreadable file has a null line.
With no diagnostics, expect silence in human mode and `[]` in JSON.

* Exit 0 means no errors. Warnings are allowed by default.
* Exit 1 means a rejected move, an unclosed frame, or any warning under
  `--strict`. Strict mode leaves the diagnostics unchanged.
* Exit 2 means an input or command-line error and takes precedence over 1.

## Select a turn in an editor

In [case 07](../../sources/07-wills/dialogue.txt), A asks on line 3
whether Christ has one will. A hasn’t specified whether to count
natural or personal wills. An editor can highlight the whole question
to show where a choice of reading is missing.

The first command locates that question. The second also locates the
lines where speakers choose readings or make commitments in case 02.
The last shows how much of a line to select when it includes indentation
or a comment.

```sh
python3.12 -B -m casaubon.lint --ranges sources/07-wills/dialogue.txt
python3.12 -B -m casaubon.lint --ranges --bindings sources/02-hypostasis/dialogue.txt
printf '  use 681 ξ  # trial\n\tA ? ONE   WILL\npop\n' | python3.12 -B -m casaubon.lint --ranges
```

The option `--ranges` implies `--json`. It adds `reason` and `range`
without changing the existing fields, diagnostic order, or exit status.
For the warning on line 3, the range selects `A ? one will`.

```json
{
  "reason": "ambiguous",
  "range": {
    "start": {"line": 2, "character": 0},
    "end": {"line": 2, "character": 12}
  }
}
```

Why does the selection start on line 2? The `line` field for display
counts from one. Within `range`, lines and offsets start at zero and
`end` is exclusive. Count UTF-16 units from the original line start
using the [same line breaks as replay](#matching-replay). A tab,
a Greek letter in the BMP, and a combining mark each count as one unit.
A supplementary character counts as two.

The selection drops indentation, trailing whitespace, and comments from
the first `#` onward, preserving case and internal spacing. The piped
example exits 1 and selects `use 681 ξ` at offsets [2, 11),
`A ? ONE   WILL` at [1, 15), and `pop` at [0, 3). The linter reports only
the first problem per turn. For an unclosed supposition it selects the
opening `push`. For a binding it selects the line that defines it.

Python callers can use `check_input(path, ranges=True)` or
`lint(lines, "trial", ranges=True)` with one original turn per string.
Both accept `bindings=True`. Use the stable pair `code` and `reason` for
dispatch and the message for display.

| Code | Reasons |
| --- | --- |
| `AMBIGUOUS`, `UNCLOSED`, `BINDING` | `ambiguous`, `unclosed`, `binding` respectively |
| `REJECTED` | `syntax`, `unmatched_pop`, `unknown_source`, `unknown_reading`, `unknown_rule`, `invalid_pool`, `pooled_phrase` |
| `ILL-TYPED` or a rejected pooled formula | [Parser codes](../terms/README.md) `syntax`, `unknown_predicate`, `arity`, `unknown_term`, `wrong_sort`. The fallback for an unclassified type warning is `ill_typed`. |
| `INPUT` | `unreadable` or `invalid_utf8` |

When the linter cannot read or decode the input, there is no turn to
select. Both input failures have a null `range`. Only `invalid_utf8`
adds `byte_range`, which covers the first sequence the decoder rejected
in the original byte stream. Its `start` counts from zero and its `end`
is exclusive. The message still counts bytes from one.

### What if Python cannot open the filename?

An editor can pass a string or `Path` to `check_input` and a list of
strings to `main`. Unlike command-line arguments, Python strings can
contain NUL. Python also fails before reading any bytes if it cannot
encode the filename, as with a lone high surrogate on a UTF-8 filesystem.

The example checks how the linter classifies a name containing NUL
and whether it still reports the readings in the next file.

```python
from pathlib import Path
from casaubon.lint import check_input, main

assert check_input(Path(chr(0)), ranges=True)[0]["reason"] == "unreadable"
status = main(["--ranges", "--bindings", "bad" + chr(0) + "path",
               "sources/07-wills/dialogue.txt"])
```

The first row from `main` reports `INPUT` and retains the filename in
`file`, with reason `unreadable` and null `line` and `range`. The array
continues with the case 07 warning and both readings. The call returns 2.

A failure to write the results can leave the editor with only part
of the array. On redirected output, `main` retries the remaining bytes
after a short binary write. If the buffer accepts zero bytes or returns
`None`, `main` raises `OSError`.

### Why does a pool reject “one will”?

In [case 07](../../sources/07-wills/dialogue.txt), A counts natural
wills and B counts personal wills. Pooling their evidence leaves
each speaker’s reading intact, so the interpreter still needs to know
what to count. Pooled questions require an explicit formula. To ask
B’s question of the pool, line 16 specifies `A&B ? count(personalwills,one)`.

The next command shows which variations of the phrase an editor can
flag together. Two reports declare A and B without adding premises.
The five questions vary the spacing or the number of denial markers.
All five yield `REJECTED` and the command exits 1.

```sh
printf 'A ~ fusion\nB ~ fusion\nA&B ? one will\nA&B ? one  will\nA&B ? one\twill\nA&B ? ! one will\nA&B ? !!one will\n' | python3.12 -B -m casaubon.lint --ranges
```

The first four questions share the reason `pooled_phrase` because the
linter lowercases the body, collapses whitespace, and strips at most one
leading `!` and any space after it before looking up a phrase. The second
denial marker in `!!one will` defeats that lookup, giving `syntax`.
An undeclared speaker takes precedence (`invalid_pool`), and a formula
such as `god(icon)` keeps its parser reason (`wrong_sort`).

This normalization affects only the editor reason. Replay and ordinary
`--json` messages can differ for spellings with the same reason. UTF-16
selections retain both spaces in `A&B ? one  will` at [0, 15) and both
markers in `A&B ? !!one will` at [0, 16).

## Trace readings and commitments

In [case 02](../../sources/02-hypostasis/dialogue.txt), Lucian reads
“one hypostasis” as one essence on line 4 and asserts it on line 5.
When he puts the same words as a question on line 15, the proof cites
document 362. Why might a proof pass over Lucian’s own assertion?

The first command uses `--bindings` to trace Lucian’s reading and
his commitment separately. The second shows which proofs use a
speaker’s premise when two speakers pool their evidence.

```sh
python3 -m casaubon.lint --bindings sources/02-hypostasis/dialogue.txt
python3 -m casaubon.lint --bindings --json sources/10-premises/dialogue.txt
```

Lucian temporarily counts persons instead of essences on lines 12–13.
The `pop` on line 14 restores his first reading for the question on
line 15. His assertion stays active throughout. The proofs on lines
8 and 15 cite document 362 because it supplies the same premise and
takes precedence over a speaker’s assertion.

Each `info BINDING` row points to the line that introduced the reading
or commitment and leaves exit status unchanged even under `--strict`.
In JSON, the `masked` field on Lucian’s line 5 records both occasions
when a proof used 362 instead.

| Fields | Meaning |
| --- | --- |
| `speaker`, `depth`, `kind`, `value` | Speaker, number of enclosing suppositions, and either a reading (`key=sense`) or a commitment (canonical signed formula). |
| `state`, `end` | `active` at EOF with null end, `superseded` at a replacement in the same scope, or `popped` at discharge. Repeating the same value starts a fresh binding. Opposite signs coexist. |
| `shadows` | Pairs of lines where an inner binding hides this one and a pop restores it. |
| `queries` | Explicit `?` lines that use the reading to resolve a phrase or use the commitment in a displayed proof of either sign. An empty list is independent of how the binding ended. |
| `utterances` | Other lines where a reading resolves a phrase for `+`, `-` or `~`. A later reading change leaves the signed commitment intact. |
| `masked` | For each proof that takes the same signed premise from a document or an earlier speaker in the pool, the query `line` and selected `origin`. |

In [the dialogue about Mary’s title](../../sources/10-premises/dialogue.txt)
(case 10), the second command traces a premise that the proofs do
use. On line 8, B supposes that the child Mary bore is the Word.
B asks on line 9 whether we can call Mary Mother of God. The speakers
put the same question to their pooled evidence on lines 11 and 13.
Why does `queries` for B’s supposition list only those last two lines?

B alone lacks A’s premise that Mary bore the child in his humanity.
With that premise and B’s identification of the child, the `birth`
rule lets us say that Mary bore the Word in his humanity. B also
holds that the Word is God, so the `title` rule gives us grounds to
call Mary Mother of God. The supposition ends on line 15.

For a commitment, an entry in `queries` tells us that a displayed proof
used it. The trace follows only one proof per sign, so it cannot tell
us whether another proof exists or whether deleting a line would change
the verdict. The list excludes rule checks, judgments before a commitment,
and automatic clash reports.

A rejected move or unclosed supposition suppresses the history for
that input alone. `AMBIGUOUS` and `ILL-TYPED` warnings contribute no
bindings or uses.

In `casaubon.lint`, `lint(lines, label, bindings=True)` and
`check_input(path, bindings=True)` return the same rows as JSON mode.

### How can a reading matter when the question uses a formula?

Suppose A asserts “two wills” and then asks explicitly about one natural
will. Only the assertion needs a reading. Counting two natural faculties
rules out exactly one, whereas counting two personal wills would leave
the natural count open in this fragment.

The command uses `--proof-links` to follow the natural reading through
A’s assertion to the proof of the denial.

```sh
printf 'A read will natural\nA + two wills\nA ? count(naturalwills,one)\n' | python3.12 -B -m casaubon.lint --proof-links --json
```

For the reading on line 1, `queries` stays empty because the question
already specifies natural wills. But `utterances` includes line 2,
and `"proof_links": [{"commitment": 2, "query": 3}]` shows where the
proof uses that assertion.

Inserting `A read will personal` before the question moves the question
to line 4. The link stays with line 1 because the assertion keeps its
original meaning. The replacement reading has an empty list.

`--proof-links` implies `--bindings`. Without `--json` or `--ranges`,
the original example prints “query 3 via commitment 2”. The Python
equivalents are `lint(lines, "trial", proof_links=True)` and
`check_input(path, proof_links=True)`.

Only reading rows gain `proof_links`. Each pair connects a `+` or `-`
resolved by that reading to an explicit question whose displayed proof
of either sign uses the commitment. Pairs sort by commitment line,
then query line.

A report supplies no premise, so it contributes no link. A commitment
masked by a document or earlier speaker contributes no link even if
an alternative proof could use it.

## Matching replay

Why might the linter flag a turn that replay accepted from a file?
Piped standard input ends turns at LF or CRLF, leaving a bare CR inside
the turn. Thus `push\rpop\n` with literal control bytes is one malformed
turn. File replay uses Python’s `splitlines()`, which also splits at bare
CR and Unicode line separators. The same bytes in a file open and close
a supposition.

To check the turns that replay will see, use the same input method for
both commands.
