# Casaubon JSON CLI · version 1

Run these commands from the [repository root](../../README.md) with Python 3.10+.

```sh
python3 -m casaubon describe --json
python3 -m casaubon list --json
python3 -m casaubon source 2014 --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -m casaubon run 07 10 --json
python3 -m casaubon run all --quiet --json
```

Success writes one compact UTF-8 JSON object followed by a newline. Every
object at the top level has integer `version` equal to `1` and string `command`
equal to `describe`, `list`, `source` or `run`. Check both before reading the fields below.
Array order matters. Ignore unknown object fields. Errors exit nonzero with a
diagnostic on stderr and no JSON. Omit `--json` for the usual text output.
The separate [catalog search](../../sources/README.md#historical-catalog)
keeps its existing JSON array of transcriptions, glosses and local readings.

## Top-level help

These commands print the same list of subcommands without loading the
catalog, registry or dialogue interpreter. They work even if `sources/` is missing.

```sh
python3 -B -m casaubon --help
python3 -B -m casaubon
```

The short form `-h` also works. All subcommands except `catalog` can show
help without loading their execution modules. The [graph calculation](../patterns/README.md)
uses built-in examples, so it can also run without `sources/`.

```sh
python3 -B -m casaubon run --help
python3 -B -m casaubon source --help
python3 -B -m casaubon explore
```

`catalog --help` loads the catalog and registry to describe search options.
Running `list`, `run`, `source`, `catalog`, `check` or `generate` still requires
the corpus and validates its mappings. Help and `explore` skip that validation.

## describe

To inspect the same catalog from Python without loading the CLI parser,
dialogue interpreter, corpus or renderers, import `casaubon.commands` directly.
This example writes only to standard output. The `-B` flag disables Python's
bytecode cache writes.

```sh
python3 -B -c '
from casaubon.commands import command_inventory
for row in command_inventory():
    print(row["name"], row["guide"])
'
```

Each call returns a fresh list of dictionaries in the order of the
`commands` array below. Python tuples in `formats` become arrays in JSON.
The API supplies metadata only. It skips corpus validation, leaves examples
unexecuted and omits the CLI's `version` and `command` fields.

Run `python3 -B -m casaubon describe` for names and summaries. Add `--json`
to discover examples without running any of them. Both forms work without
loading the dialogue interpreter or discovering the corpus, even if the
`sources/` directory is missing. A listing does not verify that a command's
inputs are available or valid.

For example, print the argument arrays for tools that can produce JSON
and whose examples leave files untouched.

```sh
python3 -B -m casaubon describe --json | python3 -B -c '
import json, sys
data = json.load(sys.stdin)
assert (data["version"], data["command"]) == (1, "describe")
for row in data["commands"]:
    if "json" in row["formats"] and row["writes"] == "none":
        print(row["name"], row["argv"])
'
```

`commands` lists main subcommands, separately runnable `casaubon.*`
modules and Python scripts shipped with the source archive, in that order.
Use the unique `name` as the key. Each row includes a short `summary` and
a repository-relative `guide` path. Some entry points share an implementation.
For example, `dialogue.py` calls `casaubon.dialogue`. Library-only APIs,
Make targets and external programs are outside this inventory.

* `formats` lists available result formats across modes, including file
  outputs. Tools have their own schemas. The example selects `--json`
  wherever supported. Staging emits JSON by default.
* `argv` is one complete example from the repository root. Each string
  is one argument, including spaces within a phrase. Review examples as
  data before use. The inventory neither dispatches commands nor checks
  local prerequisites. The John importer shows help because its input
  archives are separate.
* `writes` describes **that example**. `none` leaves files alone, `create`
  requires a fresh destination and `replace` can overwrite files. For
  example, `generate` can replace both Agda modules. The `run` example
  leaves them alone, though adding `--emit` writes a new module.
* `exit` is the expected status with the bundled inputs and available
  destinations. The staging example deliberately submits the existing
  catalog as a hypothetical batch. Expect exit 1 and duplicate ID errors.
  The edition comparison uses the same snapshot twice as a no-change control.

Try the `catalog` and `source` examples in sequence.

```sh
python3 -B -m casaubon catalog crucifixus --json
python3 -B -m casaubon source Leo28 'suffered(word,human)' --json
```

The [catalog](../../sources/catalog.json) entry `leo-cross` transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” from
[Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
The gloss and reading are local. The [mapping](../../sources/04-ephesus/case.json)
identifies the Son with the Word and takes the contrast to specify the
human respect. It grants `crucified(word,human)` directly. The second
command shows how `cross` derives `suffered(word,human)`. On a
[report-only reading](../../sources/04-ephesus/README.md#god-suffered),
withholding the grant would leave the question OPEN in this fragment.
Neither discovery nor replay verifies the edition or settles that choice.

## list

`cases` is an array in registry order. Each entry has a two-digit string
`number`, folder `name`, `question` and `documents` array of case-sensitive
keys defined there. For example, case `07` has name `07-wills` and keys
`["681","2014"]`. A case can define no documents and still use other keys
in its dialogue. Pass a key to `source` to retrieve its mapping.

## source

| Field | Value |
| --- | --- |
| `document`, `case` | Document key and defining folder name |
| `title`, `url`, `path` | Registry title, source link and repository-relative mapping path |
| `passages` | Ordered array of objects with a `locator` string and ordered `grants` array of direct signed literals |
| `query`, `verdict` | Canonical signed literal and lowercase status, both null if no claim was given |
| `proofs` | Array of selected proof trees |
| `blocked` | Array of rules missing immediate premises for an open query, otherwise empty |

Each tree has a signed `claim`, display string `origin` and ordered array
`premises` of child trees. A direct grant has no children. Use `passages`
to look up its locator. Without a query, the roots are all additional
consequences in closure order. With a query, the roots are one proof for
each available sign, query first and opposite second, omitting absent signs.
For example, `431` derives the Marian title via `title` and `birth`.

For `open`, each rule concluding either sign appears in rule order with
`rule` (key), `conclusion` and `missing` (signed literals in premise order).
An empty array means no rule targets either sign. For the same question
with `Nestorius`, the `blocked` field is

```json
[{"rule":"title","conclusion":"theotokos(mary)","missing":["born(word,mary,human)"]}]
```

## run

`cases` contains resolved folder names in request order, including repeats.
`all` uses registry order. `samples` contains every replay judgment in order.
For example, the first sample of case 07 is

```json
{"documents":["681"],"local":[],"query":"count(naturalwills,one)","verdict":"opposed","provenance":"07-wills/dialogue.txt line 5, A"}
```

`documents` and `local` are the exact ordered arrays of document keys and
local signed literals used for this judgment. A pooled question combines
the speakers' grants for that question. `query` is the elaborated signed
literal. `provenance` is the replay label in the form
`FOLDER/dialogue.txt line N, SPEAKERS`, with one-based physical lines and
speakers joined by ` & `. Several judgments can share a line. Assertions
are judged before commitment and new clashes are judged afterwards.
Diagnostics such as the ambiguous question on line 3 produce no sample.

`--quiet` leaves JSON unchanged. Adding `--emit Trial.agda` writes a fresh
module from the same samples before printing JSON. An existing file causes
an error. Emission alone does not type-check the [certificates](../../agda/README.md).

For both commands, `supported` means only the query is derivable, `opposed`
only its opposite, `both` both signs and `open` neither within this fragment.
The prefix `!` is a signed denial. It does not establish constructive
negation. See the [dialogue guide](../dialogues/README.md) for the rules
governing readings, commitments and pooling.
