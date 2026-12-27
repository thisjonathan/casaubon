# Check a dialogue before emitting certificates

From the repository root, run the linter with Python 3.10 or newer.

```sh
python3 -m casaubon.lint sources/*/dialogue.txt
python3 -m casaubon.lint --strict --json sources/08-images/dialogue.txt
python3 -m casaubon.lint < sources/07-wills/dialogue.txt
```

The linter reads UTF-8 and runs the [dialogue language](../dialogues/README.md)
in memory. It leaves transcripts untouched and emits no certificates. Each
file starts with empty sources, speakers, readings and suppositions. Omit
the filenames to read standard input through EOF.

## Reading the results

Case 08 deliberately uses an image where a person is required. Its second
warning looks like this in the default output.

```text
sources/08-images/dialogue.txt:8: warning ILL-TYPED suffered argument 1 needs Person, got icon (Image).
```

| Code | Meaning |
| --- | --- |
| `AMBIGUOUS` or `ILL-TYPED` | The interpreter displays the problem and declares the speaker without adding a claim. These warnings allow demonstrations like cases 07 and 08. |
| `REJECTED` | The interpreter rejected the move. Check the command, document code, reading, rule, pooled question or unmatched `pop`. Only the line counter advances. |
| `UNCLOSED` | The indicated `push` still needs a `pop` at the end of the input. |
| `INPUT` | The input could not be read or decoded. The linter skips that input and continues with later files. |

Lint continues after rejected moves so you can fix several errors in one pass.
A pooled question with a type error is rejected. A blocked rule or an open,
opposed or conflicting judgment is a valid dialogue result.

Diagnostics go to standard output in argument order, then line order.
`--json` prints one array with `file`, `line`, `severity`, `code` and `message`
per diagnostic. Standard input is labeled `<stdin>`. Lines start at 1 and
include comments and blank lines. An unreadable file has a null line.
By default a clean check prints nothing in human mode and `[]` in JSON.

* Exit 0 means no errors. Warnings are allowed by default.
* Exit 1 means a rejected move, an unclosed frame or any warning under
  `--strict`. Strict mode leaves the diagnostics unchanged.
* Exit 2 means an input or command-line error and takes precedence over 1.

## Select a turn in an editor

```sh
python3.12 -B -m casaubon.lint --ranges sources/07-wills/dialogue.txt
python3.12 -B -m casaubon.lint --ranges --bindings sources/02-hypostasis/dialogue.txt
printf '  use 681 ξ  # trial\n\tA ? ONE   WILL\npop\n' | python3.12 -B -m casaubon.lint --ranges
```

`--ranges` implies `--json`. It keeps every existing field, the diagnostic
order and the exit status. Python callers can use `check_input(path, ranges=True)`
or `lint(lines, "trial", ranges=True)` with one original turn per string.
Both accept `bindings=True` too.

In [case 07](../../sources/07-wills/dialogue.txt) the warning on line 3
selects `A ? one will`. The extra fields are

```json
{
  "reason": "ambiguous",
  "range": {
    "start": {"line": 2, "character": 0},
    "end": {"line": 2, "character": 12}
  }
}
```

Keep the top-level one-based `line` for display. Inside `range` both
coordinates start at zero and the end is exclusive. Count UTF-16 code
units from the original line start. A tab, a Greek letter in the BMP and
a combining mark each count as one, a supplementary character as two.
Use the [same line breaks as replay](#matching-replay) when indexing a buffer.

The selection covers the whole command, excluding indentation, trailing
whitespace and the first `#` and everything after it. It preserves case and
internal spacing. An unclosed frame selects its opening `push`, a binding
its definition. The hypothetical pipe above exits 1 and selects
`use 681 ξ` at offsets [2, 11), `A ? ONE   WILL` at [1, 15) and `pop` at
[0, 3). Lint reports the first problem per turn and continues on later turns.

Use the stable pair `code` and `reason` for dispatch. Messages are for readers.

| Code | Reasons |
| --- | --- |
| `AMBIGUOUS`, `UNCLOSED`, `BINDING` | `ambiguous`, `unclosed`, `binding` respectively |
| `REJECTED` | `syntax`, `unmatched_pop`, `unknown_source`, `unknown_reading`, `unknown_rule`, `invalid_pool`, `pooled_phrase` |
| `ILL-TYPED` or a rejected pooled formula | [Parser codes](../terms/README.md) `syntax`, `unknown_predicate`, `arity`, `unknown_term`, `wrong_sort`. The fallback for an unclassified type warning is `ill_typed`. |
| `INPUT` | `unreadable` or `invalid_utf8` |

Both input failures have a null `range`. Only `invalid_utf8` adds
`byte_range` with zero-based `start` and exclusive `end` in the original
byte stream. It covers the first sequence rejected by the decoder.
The message still counts bytes from one. The entire input is skipped.

### What if Python cannot open the filename?

An editor can pass a string or a `Path` to `check_input` and a list of
argument strings to `main`. A Python string can contain NUL even though
an operating system cannot pass it in a command-line argument. A filename
can also contain a character the filesystem cannot encode, such as a lone
high surrogate on a UTF-8 filesystem. Both failures occur before the
linter can inspect any transcript bytes.

```python
from pathlib import Path
from casaubon.lint import check_input, main

assert check_input(Path(chr(0)), ranges=True)[0]["reason"] == "unreadable"
status = main(["--ranges", "--bindings", "bad" + chr(0) + "path",
               "sources/07-wills/dialogue.txt"])
```

The first row preserves the filename in `file` and reports `INPUT` with
reason `unreadable` and null `line` and `range`. The same JSON array then
includes the warning and both readings from case 07. The call returns 2.

When an editor redirects standard output, `main` writes the remaining
bytes after a short write to the binary buffer. If the buffer accepts
zero bytes or returns `None`, the call raises `OSError`. The editor may
have received only part of the array in that case.

### Why does a pool reject “one will”?

In [case 07](../../sources/07-wills/dialogue.txt), A counts natural wills
and B counts personal wills. Pooling their evidence gives the speakers
no common reading of “one will”. Their joint questions therefore name
the count explicitly, as in `A&B ? count(personalwills,one)`.

In this example the two reports declare A and B without adding premises.
The five questions all produce `REJECTED` and the command exits 1.

```sh
printf 'A ~ fusion\nB ~ fusion\nA&B ? one will\nA&B ? one  will\nA&B ? one\twill\nA&B ? ! one will\nA&B ? !!one will\n' | python3.12 -B -m casaubon.lint --ranges
```

For a question from declared speakers, the editor lowercases the body,
collapses whitespace and removes at most one leading `!` and any space
after it before looking up a registered phrase. The first four reasons
are `pooled_phrase`. A second denial marker leaves `!!one will` with
reason `syntax`. An undeclared speaker takes precedence (`invalid_pool`),
and a formula such as `god(icon)` keeps its parser reason (`wrong_sort`).

Only the editor reason uses this convention. Replay and ordinary `--json`
keep their original messages, so two spellings with the same reason can
still have different messages. The UTF-16 selection retains both spaces
in `A&B ? one  will` at [0, 15) and both markers in `A&B ? !!one will`
at [0, 16).

## Trace readings and commitments

```sh
python3 -m casaubon.lint --bindings sources/02-hypostasis/dialogue.txt
python3 -m casaubon.lint --bindings --json sources/10-premises/dialogue.txt
```

Follow the line numbers back to [case 02](../../sources/02-hypostasis/dialogue.txt).
Lucian's reading on line 4 resolves the assertion on line 5. Line 12 hides
that reading for question 13. The pop on line 14 restores it for question 15.
The commitment on line 5 stays active throughout. Questions 8 and 15 use
the same signed claim from document 362, which takes precedence.

Each `info BINDING` row starts at the defining line. It leaves exit status
unchanged even under `--strict`. JSON adds the following fields.

| Fields | Meaning |
| --- | --- |
| `speaker`, `depth`, `kind`, `value` | Speaker, number of enclosing suppositions, and either a reading (`key=sense`) or a commitment (canonical signed formula). |
| `state`, `end` | `active` at EOF with null end, `superseded` at a replacement in the same scope, or `popped` at discharge. Repeating the same value starts a fresh binding. Opposite signs coexist. |
| `shadows` | Pairs of lines where an inner binding hides this one and a pop restores it. |
| `queries` | Explicit `?` lines that use the reading to resolve a phrase or use the commitment in a displayed proof of either sign. An empty list is independent of how the binding ended. |
| `utterances` | Other lines where a reading resolves a phrase for `+`, `-` or `~`. A later reading change leaves the signed commitment intact. |
| `masked` | For each proof that takes the same signed premise from a document or an earlier speaker in the pool, the query `line` and selected `origin`. |

In [case 10](../../sources/10-premises/dialogue.txt), the hypothetical
identity on line 8 contributes through two rules to pooled questions 11 and
13. It disappears at line 15. Simply having it available for question 9
doesn't count. The trace follows one proof per sign. It cannot tell you
whether another proof exists or whether deleting a line would change the
verdict. Rule checks, pre-commitment judgments and automatic clash reports
are outside the query list.

Fix any rejected move or unclosed supposition first. The linter omits the
entire binding history for that input and continues with the next file.
`AMBIGUOUS` and `ILL-TYPED` remain displayed warnings and contribute no
bindings or uses. For Python callers, `lint(lines, label, bindings=True)`
and `check_input(path, bindings=True)` in `casaubon.lint` return the same
rows as JSON mode.

### How can a reading matter when the question uses a formula?

In this hypothetical exchange A asks about one natural will explicitly.
The question needs no reading. The difficulty lies in the earlier
assertion of “two wills”. A counts natural faculties there, so the
assertion excludes one on the same axis. Had A counted personal wills
instead, the question about natural wills would have remained open
in this fragment.

```sh
printf 'A read will natural\nA + two wills\nA ? count(naturalwills,one)\n' | python3.12 -B -m casaubon.lint --proof-links --json
```

On the reading at line 1, `queries` stays empty and `utterances` contains
line 2. The new field `"proof_links": [{"commitment": 2, "query": 3}]`
shows how that utterance enters the proof of the denial. Inserting
`A read will personal` before the question moves the query to line 4.
The link still belongs to line 1 because the earlier assertion keeps
its meaning. The replacement reading has an empty list.

`--proof-links` implies `--bindings`. Without `--json` or `--ranges` the
reading says “query 3 via commitment 2”. The Python equivalents are
`lint(lines, "trial", proof_links=True)` and `check_input(path, proof_links=True)`.
Only reading rows gain the field, ordered by commitment line and then
query line. Each pair traces a `+` or `-` resolved by that reading to
an explicit question whose displayed proof of either sign uses that
commitment. Reports supply no premise. If a document or earlier speaker
supplies the selected premise, the masked commitment contributes no link.
An empty list leaves open whether another proof could use the commitment.

## Matching replay

Use the same input method for lint and replay. Piped stdin uses LF to
end a turn. CRLF works too. A bare CR stays inside the turn, so
`push\rpop\n` with literal control bytes is a malformed first turn.
File replay uses Python's `splitlines()`, which also splits at a bare CR
and Unicode line separators. The same bytes in a file open and close a
supposition successfully.
