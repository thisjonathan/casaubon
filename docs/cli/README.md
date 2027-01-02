# How can Cyril call Mary *Theotokos* while denying that she gave divinity its beginning?

In his second letter to Nestorius, Cyril of Alexandria defends the
title *Theotokos*, Mother of God. Yet in the same passage he denies
that the Word’s divinity “took its beginning from the holy Virgin.”
If the title meant that Mary brought divinity into existence, Cyril’s
own words would count against it.

On the reading tested here, the title tells us **whom Mary bore**.
The child she bore in the flesh was the Word, the Son of God.

To compare the grounds for the title and the denial, run
**`python3 -B -m casaubon run 04`** from the [repository root](../../README.md)
in a terminal with Python 3.10 or later. This replays the dialogue
offline. C reads Cyril’s letter and N reads the reply attributed to
Nestorius. On line 10, C derives the title from the Word’s human
birth and his divinity. On line 11, C cites the denial directly.

| Where to look | What to look for |
| --- | --- |
| Source · [Cyril’s Greek](../../sources/catalog.json#L95-L109) | The indexed excerpt and its English gloss, under `cyril-birth` |
| Reading · [Union and birth](../../sources/04-ephesus/case.json#L8-L15) | The premises the editor assigns to the letter (`431`) |
| Replay · [The two letters](../../sources/04-ephesus/dialogue.txt#L2-L11) | Why `N by title` stops and `C by title` succeeds |

How much of C’s argument can we find in Cyril’s own words? Only an
indexed excerpt of his [closing explanation of the title](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
is available here. Searching `catalog` for “τὴν ἀρχὴν” finds the Greek
clause and the local English gloss quoted above. The editor takes
one premise (a *grant*) from it, `!originates(mary,divine)`.
The `!` marks the denial.

The clause names the Word without identifying him as Mary’s child.
That identification comes from the editor’s reading of the wider
letter. The [Ephesus study](../studies/04-ephesus.md) shows why we need
that premise again to say who suffered.

## Where the answers diverge

The [reply attributed to Nestorius](../../sources/04-ephesus/case.json#L25-L35)
prefers Mother of Christ, `christotokos(mary)`. Does that preference
exclude Mother of God? On line 8 the text replay marks `N by title`
**BLOCKED**. The diagnostic names the premise N lacks to apply the
rule C uses on line 10. It leaves unanswered whether N has grounds
to deny the title.

After the `catalog` search, the two `source` commands put the same
claim, `theotokos(mary)`, to each letter separately and check both
the claim and its denial. Compare the two forms of `run` to see which
moves produce judgments. The failed attempt on line 8 yields none
for [`run --json`](#run) to record.

```sh
python3 -B -m casaubon catalog 'τὴν ἀρχὴν' --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -B -m casaubon run 04
python3 -B -m casaubon run 04 --json
```

Both readings grant the Word’s divinity, `god(word)`. The rule
`title` also requires that the Word was born of Mary in the flesh,
`born(word,mary,human)`. The result for `Nestorius` lists this premise
as missing under `blocked`. No rule here turns a preference for Mother
of Christ into a denial of Mother of God. Since neither the title nor
its denial follows in this fragment, the [`source` verdict](#source)
is **OPEN**.

For Cyril’s letter (`431`), the missing premise appears under `proofs`.
Line 9 of the replay shows how C obtains it. Given
`sameperson(child,word)`, the [birth rule](../../casaubon/corpus.py#L68-L77)
lets C change only the child’s name in `born(child,mary,human)`.
The birth is still human. With both premises, C proves
`theotokos(mary)` by `title` (**SUPPORTED**, line 10). Line 11 asks
whether divinity began with Mary. The answer is **OPPOSED** on the
independent evidence of Cyril’s denial in the Greek excerpt.

## Who was crucified in Leo’s letter?

In Cyril’s letter we needed to establish that Mary’s child was the
Word. Leo names the Son of God outright, but writes that he “is said”
to have been crucified. Does Leo attribute the crucifixion to the Son
himself or merely report what others say?

The first search retrieves the excerpt. The second locates
*crucifixus* in it. The third asks how much this attribution tells us about the
Word’s suffering. We can compare what the editor takes directly from
the excerpt with what follows from the letter’s premises. The final
command shows the inference.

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
The gloss and reading are local. In the [mapping for `Leo28`](../../sources/04-ephesus/case.json),
the editor accepts the attribution, identifies the Son with the Word,
and takes Leo’s subsequent contrast between humanity and divinity
as grounds for locating the crucifixion in the Son’s humanity.

In the third result, `direct` is `OPEN` for `suffered(word,human)`.
The editor grants only `crucified(word,human)` from the excerpt,
so neither suffering nor its denial appears among the grants. Why,
then, is `document` marked `SUPPORTED`? In the proof for `Leo28`,
the rule `cross` infers suffering in the flesh from crucifixion in
the flesh.

Counting suffering as a separate grant would change the direct answer
to `SUPPORTED` while preserving the document verdict. On a
[report-only reading](../../sources/04-ephesus/README.md#god-suffered),
withholding the crucifixion grant would leave even the document question
`OPEN` in this fragment.

The case 04 speakers never adopt `Leo28`. The replay therefore supplies
no certificate for this example. The edition links identify the sources.
No external edition was consulted.

## Casaubon JSON CLI · version 1

For a comparison like the one about Mary’s title, `list` gives the
document keys for `source` and the case number for `run`. Use `source`
to examine each letter separately and `run` to follow the readers’
exchange. To find other tools, use `describe`.

```sh
python3 -m casaubon describe --json
python3 -m casaubon list --json
python3 -m casaubon source 2014 --json
python3 -m casaubon source 431 'theotokos(mary)' --json
python3 -m casaubon source Nestorius 'theotokos(mary)' --json
python3 -m casaubon run 07 10 --json
python3 -m casaubon run all --quiet --json
```

All four commands print text by default. With `--json`, each successful
call returns one compact UTF-8 JSON object followed by a newline.
Check the integer `version` (here `1`) and string `command` (the
subcommand name) at the top level. Preserve array order. You can
ignore unknown object fields. On error the command exits with a
nonzero status, writes a diagnostic to stderr, and prints no JSON.

The [catalog search](../../sources/README.md#historical-catalog) uses
unversioned JSON. In the [Leo example](#who-was-crucified-in-leos-letter),
`catalog crucifixus --json` returns an excerpt array with transcriptions,
glosses, and local readings. `catalog --phrase crucifixus --json` returns
an object with `hits` and `truncated`. Each hit locates an occurrence
within an excerpt. The single hit fits the default limit of 100,
so `truncated` is `false`. The [phrase-window guide](../catalog/README.md#ask-a-signed-question-about-each-hit)
explains each hit’s mapping and answers.

### Top-level help

Either command below lists the subcommands without loading the
catalog, registry, or dialogue interpreter. Both work even if
`sources/` is missing.

```sh
python3 -B -m casaubon --help
python3 -B -m casaubon
```

The short form `-h` also works. Except for `catalog` and `visualize`,
subcommands can show help without loading their execution modules.
The [graph calculation](../patterns/README.md) uses built-in examples,
so `explore` can also run without `sources/`.

```sh
python3 -B -m casaubon run --help
python3 -B -m casaubon source --help
python3 -B -m casaubon explore
```

`catalog --help` loads the catalog and registry to describe search
options. Help and `explore` skip validation of the source mappings.
Running `list`, `run`, `source`, `catalog`, `check`, or `generate`
requires the corpus and validates its mappings.

### describe

Which tools have examples you can run without writing files?
`python3 -B -m casaubon describe` prints names and summaries. Add
`--json` for examples and a record of which ones write files. Both
forms work without loading the dialogue interpreter or discovering
the corpus, even if `sources/` is missing.

To find the guide for each tool from Python, use `command_inventory`
in `casaubon.commands`. It loads independently of the CLI parser and
renderers. This example writes only to standard output. The `-B`
flag disables Python’s bytecode cache writes.

```sh
python3 -B -c '
from casaubon.commands import command_inventory
for row in command_inventory():
    print(row["name"], row["guide"])
'
```

Each call to `command_inventory()` returns a fresh list of dictionaries
in the same order as the JSON `commands` array, without the CLI’s
`version` and `command` fields. Python tuples in `formats` become arrays
in JSON. Neither interface runs the examples, validates the corpus,
or checks prerequisites.

This filter prints argument arrays for tools that can produce JSON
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
modules, and bundled Python scripts, in that order. Each has a unique
`name`, a short `summary`, and a repository-relative `guide` path.
Entries can share code. For example, `dialogue.py` calls `casaubon.dialogue`.
The inventory excludes library-only APIs, Make targets, and external programs.

* `formats` covers all modes, including file outputs. Schemas vary by tool.
  Examples select `--json` wherever supported. Staging emits JSON by default.
* `argv` gives one complete example from the repository root. Each string
  is one argument, even a phrase with spaces. The John importer shows
  help because its input archives are separate.
* `writes` describes **that example**. `none` leaves files alone, `create`
  requires a fresh destination, and `replace` can overwrite files.
  While `generate` can replace both Agda modules, the `run` example leaves
  them alone. Adding `--emit` writes a new module.
* `exit` gives the expected status with bundled inputs and available
  destinations. Staging the existing catalog as a hypothetical batch
  deliberately gives exit 1 with duplicate ID errors. The edition
  comparison uses the same snapshot twice as a no-change control.

### list

Which case defines a given document key? The `cases` array follows
registry order. Each entry gives the two-digit string `number`, folder
`name`, `question`, and `documents` array of case-sensitive keys defined
there. For example, case `07` has name `07-wills` and keys
`["681","2014"]`. A case can define no documents and still use other
keys in its dialogue. `source` retrieves a mapping by key.

### source

Which premises does the editor take from a passage, and which claims
follow by inference? With a document key alone, `source` lists the
grants under `passages` and gives a proof for each additional consequence
in closure order. With a query, `proofs` gives one tree per available
sign, first for the query and then for its opposite.

| Field | Value |
| --- | --- |
| `document`, `case` | Document key and defining folder name |
| `title`, `url`, `path` | Registry title, source link and repository-relative mapping path |
| `passages` | Ordered array of objects with a `locator` string and ordered `grants` array of direct signed literals |
| `query`, `verdict` | Canonical signed literal and lowercase status, both null if no claim was given |
| `proofs` | Array of selected proof trees |
| `blocked` | Array of rules missing immediate premises for an open query, otherwise empty |

To trace Mary’s title in `431`, follow `proofs` from `title` back through
`birth`. Each tree has a signed `claim`, a display string `origin`, and
an ordered array `premises` of child trees. At a direct grant the array
is empty. Find the grant’s locator in `passages`.

When the verdict is `open`, `blocked` lists the rules that conclude
either sign, in rule order. An empty list means no rule targets
either sign. Each entry gives the `rule` key, its `conclusion`, and
the `missing` signed literals in premise order. For `theotokos(mary)`
with `Nestorius`, the only entry identifies the premise about the
Word’s human birth that N lacked on line 8.

```json
[{"rule":"title","conclusion":"theotokos(mary)","missing":["born(word,mary,human)"]}]
```

### run

Why does the first judgment in case 07 come from line 5? On line 3,
A asks about *one will* without saying what to count. As with N’s
blocked argument for Mary’s title, the replay gives a diagnostic but
no judgment. Once A chooses to count natural wills on line 4, the
same question yields the first entry in `samples`.

```json
{"documents":["681"],"local":[],"query":"count(naturalwills,one)","verdict":"opposed","provenance":"07-wills/dialogue.txt line 5, A"}
```

The `cases` array gives resolved folder names in request order,
including repeats. `all` uses registry order. The `samples` array
records every judgment in replay order. Several judgments can share
a line because the interpreter judges assertions before commitment
and new clashes afterwards.

`provenance` identifies the line and speakers in the form
`FOLDER/dialogue.txt line N, SPEAKERS`. The interpreter counts physical
lines from one and joins speakers with ` & `. The `query` field gives the
signed literal the interpreter judged after applying any reading.
The `documents` and `local` arrays preserve the exact order of the
document keys and local signed literals used in that judgment. Pooling
combines speakers’ grants for that question alone.

`--quiet` leaves JSON unchanged. Adding `--emit Trial.agda` writes a fresh
module from the same samples before printing JSON. An existing file causes
an error. Emission alone does not type-check the [certificates](../../agda/README.md).

Both `source` and `run` ask which signs follow within the selected
fragment. The verdict is `supported` if only the query follows,
`opposed` if only its opposite follows, `both` if both signs follow,
and `open` if neither follows. The prefix `!` marks a signed denial.
Constructive negation would require a proof that no derivation exists.
The [dialogue guide](../dialogues/README.md) explains the rules
governing readings, commitments, and pooling.
