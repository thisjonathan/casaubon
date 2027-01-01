# How can Cyril call Mary *Theotokos* while denying that she gave divinity its beginning?

If *Theotokos*, Mother of God, meant that Mary brought divinity into
existence, Cyril’s denial would count against the title. On the reading
of his second letter tested here, the title tells us **whom Mary bore**.
The child she bore in the flesh was the Word, the Son of God.

From the [repository root](../../README.md), enter
**`python3 -B -m casaubon run 04`** in a terminal with Python 3.10
or later. This replays the dialogue offline. Compare the reasons
given for the title on line 10 and for the denial on line 11.

| Where to look | What to look for |
| --- | --- |
| Source · [Cyril’s Greek](../../sources/catalog.json#L95-L109) | The indexed excerpt and its English gloss, under `cyril-birth` |
| Reading · [Union and birth](../../sources/04-ephesus/case.json#L8-L15) | The premises the editor assigns to the letter (`431`) |
| Replay · [The two letters](../../sources/04-ephesus/dialogue.txt#L2-L11) | Why `N by title` stops and `C by title` succeeds |

The [closing explanation of the title](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
is available here only as an indexed excerpt. Searching for “τὴν ἀρχὴν”
with `catalog` finds the clause where, in the local gloss, Cyril denies that divinity
“took its beginning from the holy Virgin.” The editor takes one premise
(a *grant*) from this excerpt. The `!` in `!originates(mary,divine)`
marks the denial. The clause names the Word but does not identify
him as Mary’s child. Look under **Union and birth** for the premises
the editor draws from the wider letter. The [Ephesus study](../studies/04-ephesus.md)
explains why the child’s identity matters for both birth and suffering.

## Where the answers diverge

On line 8, N cannot establish Mary’s title from the reply to Cyril.
Does the reply go so far as to deny it?
While `run 04` replays the whole exchange, `source` lets us ask
about `theotokos(mary)` in each letter separately. Use `431` for
Cyril’s letter and `Nestorius` for the reply.

```sh
python3 -B -m casaubon catalog 'τὴν ἀρχὴν' --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -B -m casaubon run 04
python3 -B -m casaubon run 04 --json
```

C speaks from Cyril’s letter (`431`). On line 9 the argument begins
with the child Mary bore in the flesh, `born(child,mary,human)`.
Because the child is the Word,
`sameperson(child,word)`, the [birth rule](../../casaubon/corpus.py#L68-L77)
lets C say `born(word,mary,human)`. Only the name changes. Since the
Word is God, `god(word)`, the rule `title` gives `theotokos(mary)`
(**SUPPORTED**, line 10). Line 11 asks whether divinity began with
Mary. The answer is **OPPOSED** on the independent evidence of
Cyril’s denial in the Greek excerpt.

N reads the [reply attributed to Nestorius](../../sources/04-ephesus/case.json#L25-L35),
which also grants `god(word)`. Does preferring Mother of Christ,
`christotokos(mary)`, exclude Mother of God? No rule here says so.
The [`source` result](#source) for `Nestorius` is **OPEN** because
neither the title nor its denial follows in this fragment. The
`blocked` field names the premise that `title` lacks, the Word’s
human birth.

To see N’s **BLOCKED** attempt on line 8, use the text replay.
[`run --json`](#run) records judgments, and a failed attempt to
apply a rule produces none.

## Who was crucified in Leo’s letter?

Leo writes that the Son of God “is said” to have been crucified.
If Leo attributes the crucifixion to the Son himself, what can we
conclude about the Word’s suffering?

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

Compare `direct` and `document` in the third result. The excerpt grants
only `crucified(word,human)`, so neither sign of `suffered(word,human)`
appears directly (`OPEN`). The final command shows why the document
answer is `SUPPORTED`. In the proof for `Leo28`, the rule `cross` infers
suffering in the flesh from crucifixion in the flesh.

Counting suffering as a separate grant would change the direct answer
to `SUPPORTED` while preserving the document verdict. On a
[report-only reading](../../sources/04-ephesus/README.md#god-suffered),
withholding the crucifixion grant would leave even the document question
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

`describe` lists tools. Use `list` to find a document key for `source`
or a case number for `run`. All four print text by default. With
`--json`, success gives one compact UTF-8 JSON object followed by a
newline. Check the integer `version` (here `1`) and string `command`
(the subcommand name) at the top level. Preserve array order. Unknown
object fields can be ignored. Errors exit nonzero with a diagnostic
on stderr and no JSON.

The [catalog search](../../sources/README.md#historical-catalog) uses
unversioned JSON. In the [Leo example](#who-was-crucified-in-leos-letter),
`catalog crucifixus --json` returns an excerpt array with transcriptions,
glosses and local readings. `catalog --phrase crucifixus --json` returns
an object with `hits` and `truncated`. Each hit locates an occurrence
within an excerpt. The single hit fits the default limit of 100,
so `truncated` is `false`. The [phrase-window guide](../catalog/README.md#ask-a-signed-question-about-each-hit)
explains each hit’s mapping and answers.

### Top-level help

These commands print the same list of subcommands without loading the
catalog, registry or dialogue interpreter. They work even if `sources/` is missing.

```sh
python3 -B -m casaubon --help
python3 -B -m casaubon
```

The short form `-h` also works. Except for `catalog` and `visualize`,
subcommands can show help without loading their execution modules.
The [graph calculation](../patterns/README.md)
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

`python3 -B -m casaubon describe` prints names and summaries. Add
`--json` for examples. Both forms work without loading the dialogue
interpreter or discovering the corpus, even if `sources/` is missing.

The Python inventory in `casaubon.commands` also loads independently
of the CLI parser and renderers. This example writes only to standard
output. The `-B` flag disables Python’s bytecode cache writes.

```sh
python3 -B -c '
from casaubon.commands import command_inventory
for row in command_inventory():
    print(row["name"], row["guide"])
'
```

Each call returns a fresh list of dictionaries in `commands` order,
without the CLI’s `version` and `command` fields. Python tuples in
`formats` become arrays in JSON. Neither interface runs the examples,
validates the corpus or checks prerequisites.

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
modules and bundled Python scripts, in that order. Each has a unique
`name`, a short `summary` and a repository-relative `guide` path.
Entries can share code. For example, `dialogue.py` calls `casaubon.dialogue`.
The inventory excludes library-only APIs, Make targets and external programs.

* `formats` covers all modes, including file outputs. Schemas vary by tool.
  Examples select `--json` wherever supported. Staging emits JSON by default.
* `argv` gives one complete example from the repository root. Each string
  is one argument, even a phrase with spaces. The John importer shows
  help because its input archives are separate.
* `writes` describes **that example**. `none` leaves files alone, `create`
  requires a fresh destination and `replace` can overwrite files.
  While `generate` can replace both Agda modules, the `run` example leaves
  them alone. Adding `--emit` writes a new module.
* `exit` gives the expected status with bundled inputs and available
  destinations. Staging the existing catalog as a hypothetical batch
  deliberately gives exit 1 with duplicate ID errors. The edition
  comparison uses the same snapshot twice as a no-change control.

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

To trace the title in `431`, follow `proofs` from `title` back through
`birth`. Each tree has a signed `claim`, a display string `origin` and
an ordered array `premises` of child trees. At a direct grant the array
is empty. Find its locator in `passages`.

With a query, `proofs` gives one tree per available sign, query first,
opposite second. Without one, it gives all additional consequences
in closure order.

For `open`, `blocked` lists rules concluding either sign in rule order.
Each entry gives the `rule` key, `conclusion` and `missing` signed
literals in premise order. An empty list here means no rule targets
either sign. For `theotokos(mary)` with `Nestorius` the list is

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

Line 3’s ambiguous question produces only a diagnostic, so the first
judgment comes from line 5. Several judgments can share a line.
Assertions are judged before commitment and new clashes afterwards.

`provenance` uses `FOLDER/dialogue.txt line N, SPEAKERS` with one-based
physical lines and speakers joined by ` & `. For each elaborated signed
literal (`query`), `documents` and `local` give the exact ordered arrays
of document keys and local signed literals used. Pooling combines
speakers’ grants for that question alone.

`--quiet` leaves JSON unchanged. Adding `--emit Trial.agda` writes a fresh
module from the same samples before printing JSON. An existing file causes
an error. Emission alone does not type-check the [certificates](../../agda/README.md).

For `source` and `run`, `supported` means only the query is derivable, `opposed`
only its opposite, `both` both signs and `open` neither within this fragment.
The prefix `!` marks a signed denial. Constructive negation would
require a proof that no derivation exists. See the
[dialogue guide](../dialogues/README.md) for the rules
governing readings, commitments and pooling.
