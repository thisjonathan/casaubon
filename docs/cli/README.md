# How can Cyril call Mary *Theotokos* while denying that she gave divinity its beginning?

The title turns on **whom Mary bore**. In the reading of Cyril’s second
letter, the child she bore in the flesh is the Word. If the title meant
that Mary brought divinity into existence, Cyril’s denial would count
against it.

| Where to look | What to look for |
| --- | --- |
| Source · [Cyril’s Greek](../../sources/catalog.json#L95-L109) | The indexed excerpt and its English gloss, under `cyril-birth` |
| Reading · [Union and birth](../../sources/04-ephesus/case.json#L8-L15) | The premises the editor assigns to the letter (`431`) |
| Replay · [The two letters](../../sources/04-ephesus/dialogue.txt#L2-L11) | Why `N by title` stops and `C by title` succeeds |

The [closing explanation of the title](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
is available here only as an indexed excerpt. The search below finds
“τὴν ἀρχὴν” in the clause where, in the local gloss, Cyril denies that
divinity “took its beginning from the holy Virgin.”
The catalog links this passage to just one signed grant,
`!originates(mary,divine)`. The argument for the title comes from the
[wider reading of the letter](../studies/04-ephesus.md).

## Where the answers diverge

These commands run offline from the [repository root](../../README.md)
with Python 3.10 or later. The first finds the passage. The next two ask
the same question of each letter separately. The last two replay case 04
as a conversation and as a record of judgments.

```sh
python3 -B -m casaubon catalog 'τὴν ἀρχὴν' --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -B -m casaubon run 04
python3 -B -m casaubon run 04 --json
```

Both mappings grant `god(word)`. C uses Cyril’s letter. In the
[birth rule](../../casaubon/corpus.py#L68-L77), `sameperson(child,word)`
lets C change the name of the child in `born(child,mary,human)` while
keeping the birth human. With `born(word,mary,human)`, `title` yields
`theotokos(mary)`. Line 10 records **SUPPORTED**. On line 11 C asks
whether divinity began with Mary and gets **OPPOSED**.

The [reply attributed to Nestorius](../../sources/04-ephesus/case.json#L25-L35)
grants `christotokos(mary)`. Does preferring one title exclude the other?
No such rule appears here. With only the reply, the answer about
*Theotokos* changes to **OPEN**. Neither sign follows in this fragment.
The [`source` result](#source) names the missing premise in `blocked`. In the text
replay, N’s attempt at `title` on line 8 is **BLOCKED**. It produces no
judgment in [`run --json`](#run). An open question and a failed rule application
leave different records.

## Who was crucified in Leo’s letter?

The same choice of subject matters for suffering. In Leo’s Latin, what
does “is said” commit the writer to?

```sh
python3 -B -m casaubon catalog crucifixus --json
python3 -B -m casaubon catalog --phrase crucifixus --json
python3 -B -m casaubon catalog --phrase crucifixus --with-mapping --question 'suffered(word,human)' --json
python3 -B -m casaubon source Leo28 'suffered(word,human)' --json
```

The [catalog](../../sources/catalog.json#L141-L155) entry `leo-cross` transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” from
[Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
The phrase search locates *crucifixus* at character offsets
`[21,31)` in the excerpt, counting from zero and excluding the end.
The gloss and reading are local. The [mapping](../../sources/04-ephesus/case.json)
identifies the Son with the Word and takes the following contrast to
locate the crucifixion in his humanity.

The third command asks whether the Word suffered in the flesh. Since the
excerpt grants only `crucified(word,human)`, the direct answer is `OPEN`.
Neither sign of `suffered(word,human)` appears among the grants.
The document answer is `SUPPORTED` because `cross` derives suffering from
crucifixion. The final command shows that step in the proof for `Leo28`.
Counting suffering as a separate grant would change the direct answer
while preserving the document verdict. On a
[report-only reading](../../sources/04-ephesus/README.md#god-suffered),
withholding the crucifixion grant would leave the document question
`OPEN` in this fragment.

The case 04 speakers never adopt `Leo28`. The replay therefore supplies
no certificate for this example. The edition links identify the sources.
No external edition was consulted.

## Casaubon JSON CLI · version 1

```sh
python3 -m casaubon describe --json
python3 -m casaubon list --json
python3 -m casaubon source 2014 --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -m casaubon run 07 10 --json
python3 -m casaubon run all --quiet --json
```

With `--json`, each successful invocation of `describe`, `list`, `source` or
`run` writes one compact UTF-8 JSON object followed by a newline. Its
top-level fields include the integer `version` equal to `1` and the string
`command` naming the subcommand. Readers can check both fields
before interpreting the result. Array order matters. Unknown object fields
can be ignored. Errors exit nonzero with a diagnostic on stderr and no JSON.
Without `--json` the same commands print text.

The [catalog search](../../sources/README.md#historical-catalog) uses
unversioned JSON. In the [Leo example](#who-was-crucified-in-leos-letter),
`catalog crucifixus --json` returns an excerpt array with transcriptions,
glosses and local readings. By contrast, `catalog --phrase crucifixus --json`
returns an object with `hits` and `truncated`. Each hit locates an occurrence
within an excerpt. Here `truncated` is `false` because the single hit fits
within the default limit of 100. The [phrase-window guide](../catalog/README.md#ask-a-signed-question-about-each-hit)
explains how to read the mapping and answer attached to each hit.

### Top-level help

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

### describe

The Python inventory in `casaubon.commands` loads independently of the
CLI parser, dialogue interpreter, corpus and renderers.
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

`python3 -B -m casaubon describe` prints names and summaries. With `--json`
the inventory includes examples without running them. Both forms work without
loading the dialogue interpreter or discovering the corpus, even if the
`sources/` directory is missing. A listing does not verify that a command's
inputs are available or valid.

This filter selects argument arrays for tools that can produce JSON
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
The key is the unique `name`. Each row includes a short `summary` and
a repository-relative `guide` path. Some entry points share an implementation.
For example, `dialogue.py` calls `casaubon.dialogue`. Library-only APIs,
Make targets and external programs are outside this inventory.

* `formats` lists available result formats across modes, including file
  outputs. Tools have their own schemas. The example selects `--json`
  wherever supported. Staging emits JSON by default.
* `argv` is one complete example from the repository root. Each string
  is one argument, including spaces within a phrase. These examples are
  data for review. The inventory neither dispatches commands nor checks
  local prerequisites. The John importer shows help because its input
  archives are separate.
* `writes` describes **that example**. `none` leaves files alone, `create`
  requires a fresh destination and `replace` can overwrite files. For
  example, `generate` can replace both Agda modules. The `run` example
  leaves them alone, though adding `--emit` writes a new module.
* `exit` is the expected status with the bundled inputs and available
  destinations. The staging example deliberately submits the existing
  catalog as a hypothetical batch. It exits 1 with duplicate ID errors.
  The edition comparison uses the same snapshot twice as a no-change control.

### list

`cases` is an array in registry order. Each entry has a two-digit string
`number`, folder `name`, `question` and `documents` array of case-sensitive
keys defined there. For example, case `07` has name `07-wills` and keys
`["681","2014"]`. A case can define no documents and still use other keys
in its dialogue. `source` retrieves a mapping by key.

### source

| Field | Value |
| --- | --- |
| `document`, `case` | Document key and defining folder name |
| `title`, `url`, `path` | Registry title, source link and repository-relative mapping path |
| `passages` | Ordered array of objects with a `locator` string and ordered `grants` array of direct signed literals |
| `query`, `verdict` | Canonical signed literal and lowercase status, both null if no claim was given |
| `proofs` | Array of selected proof trees |
| `blocked` | Array of rules missing immediate premises for an open query, otherwise empty |

Each tree has a signed `claim`, display string `origin` and ordered array
`premises` of child trees. A direct grant has no children. Its locator
appears in `passages`. Without a query, the roots are all additional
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

### run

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

For `source` and `run`, `supported` means only the query is derivable, `opposed`
only its opposite, `both` both signs and `open` neither within this fragment.
The prefix `!` is a signed denial. It does not establish constructive
negation. See the [dialogue guide](../dialogues/README.md) for the rules
governing readings, commitments and pooling.
