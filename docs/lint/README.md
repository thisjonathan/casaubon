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
A clean check prints nothing in human mode and `[]` in JSON.

* Exit 0 means no errors. Warnings are allowed by default.
* Exit 1 means a rejected move, an unclosed frame or any warning under
  `--strict`. Strict mode leaves the diagnostics unchanged.
* Exit 2 means an input or command-line error and takes precedence over 1.

## Matching replay

Use the same input method for lint and replay. Piped stdin uses LF to
end a turn. CRLF works too. A bare CR stays inside the turn, so
`push\rpop\n` with literal control bytes is a malformed first turn.
File replay uses Python's `splitlines()`, which also splits at a bare CR
and Unicode line separators. The same bytes in a file open and close a
supposition successfully.
