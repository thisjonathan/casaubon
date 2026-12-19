# Casaubon JSON CLI · version 1

Run these commands from the [repository root](../../README.md) with Python 3.10+.

```sh
python3 -m casaubon list --json
python3 -m casaubon source 2014 --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -m casaubon run 07 10 --json
python3 -m casaubon run all --quiet --json
```

Success writes one compact UTF-8 JSON object followed by a newline. Every
object at the top level has integer `version` equal to `1` and string `command`
equal to `list`, `source` or `run`. Check both before reading the fields below.
Array order matters. Ignore unknown object fields. Errors exit nonzero with a
diagnostic on stderr and no JSON. Omit `--json` for the usual text output.
The separate [catalog search](../../sources/README.md#historical-catalog)
keeps its existing JSON array of transcriptions, glosses and local readings.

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
