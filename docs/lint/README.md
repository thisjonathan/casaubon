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

## Matching replay

Use the same input method for lint and replay. Piped stdin uses LF to
end a turn. CRLF works too. A bare CR stays inside the turn, so
`push\rpop\n` with literal control bytes is a malformed first turn.
File replay uses Python's `splitlines()`, which also splits at a bare CR
and Unicode line separators. The same bytes in a file open and close a
supposition successfully.
