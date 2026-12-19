# From a passage to a session answer

Run these read-only commands from the repository root with Python 3.10 or newer.
They need only local files and the standard library.

```sh
python3.12 -B -m casaubon catalog 'ομοουσιον'
python3.12 -B -m casaubon.crosswalk --case 01
python3.12 -B -m casaubon.crosswalk --case wills --json
python3.12 -B -m casaubon.crosswalk
```

The first search finds `nicaea-son` in the [catalog](../../sources/catalog.json).
The transcription includes **οὐ ποιηθέντα**. The local gloss renders those
words “not made”. Treating making as creation is an editorial choice.
[325, Profession §1](../../sources/01-nicaea/case.json) grants
`!created(word)`. The parallel Latin excerpt `nicaea-latin` links to the
same grant. These are two catalog links to one premise. The
[Greek edition link](https://www.fourthcentury.com/urkunde-24/) is attribution
only. The crosswalk never fetches editions.

At [line 10](../../sources/01-nicaea/dialogue.txt#L10) Defender asks
`created(word)`. Find [Scope-2.answer-6](../../agda/Sessions.agda#L75).
Its left root `absent-5` rules out a derivation of the question in this
context. The right root `proof-6` uses `from-325-2 read-325` to derive the
signed denial. Search [Councils.agda](../../agda/Councils.agda) for that
constructor. Withholding the identification of making with creation would
remove this particular ground for OPPOSED. A signed denial and a function
from derivations to the empty type have different meanings.

To find questions whose emitted proofs use an excerpt, follow the exact
document and signed grant links with the Python API.

```sh
python3.12 -B - <<'PY'
from casaubon.crosswalk import build

for row in build()["rows"]:
    if row["op"] != "?":
        continue
    for a in row["answers"]:
        for step in a["lemmas"]:
            if "nicaea-son" in step.get("excerpts", []):
                print(row["case"], row["line"], a["query"], a["scope"], a["name"], step["literal"])
PY
```

This prints `01-nicaea 10 created(word) Scope-2 answer-6 !created(word)`.
A document leaf can have an empty excerpt list. Its registry locator still
identifies the mapping. Excerpt locators, transcriptions, glosses and reading
notes remain in the catalog.

## Which questions have no answer?

Each case begins with no documents, readings or commitments. The crosswalk
keeps physical line numbers including comments. These seven `?` moves have
an empty `answers` list. The interpreter's `diagnostic` gives the alternatives
or failed argument check.

| Case and line | Reason |
| --- | --- |
| 02:3 | AMBIGUOUS · hypostasis as essence or person |
| 04:13 | ILL-TYPED · divine is a Nature where born requires a Person |
| 04:14 | AMBIGUOUS · suffering in flesh or divinity |
| 06:3 | AMBIGUOUS · nature as union, fusion or number |
| 07:3 | AMBIGUOUS · natural or personal will |
| 08:7 and 08:8 | ILL-TYPED · icon is an Image where both predicates require a Person |

Compare the [original case 07](../../sources/07-wills/dialogue.txt) with
this reduction retaining lines 2–5, 10–11 and 13–14. Enter it in a fresh
`python3.12 -B dialogue.py` session.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

The original and reduced queries give AMBIGUOUS, OPPOSED, OPEN and SUPPORTED.
In the full replay the last three are answers 61, 66 and 67.
[681, Exposition, natural volitions and action](../../sources/07-wills/case.json)
grants two natural wills. A rule excludes one on that axis. The personal
reading changes the question. OPEN has two absence proofs (`unsettled` in
Agda) relative to this fragment. [2014, §8](../../sources/07-wills/README.md)
then grants one personal will directly. Attributing that personal count to
681 would erase the observed change when B adds 2014.

## Which other books grant the same claim?

Compare [lines 6 and 15](../../sources/07-wills/dialogue.txt#L6) in the
text view or inspect the selected proof and its alternatives in Python.

```sh
python3.12 -B -m casaubon.crosswalk --case 07
python3.12 -B - <<'PY'
from casaubon.crosswalk import build

for row in build("07")["rows"]:
    if row["line"] in (6, 15):
        answer = row["answers"][0]
        leaf = next(s for s in answer["lemmas"] if s["name"] == answer["left"])
        print(answer["name"], leaf["constructor"], leaf["grant"], leaf["locator"])
        print(leaf["unused_alternatives"])
PY
```

Both questions ask `count(naturalwills,two)`. At line 6 only 681 is active,
so answer-62 prints an empty list. At line 15 the books sort with 2014 first,
but [answer-68](../../agda/Sessions.agda#L925) uses `from-681-7 read-681`
from “Exposition, natural volitions and action”. The text view labels
[2014, §8, natural faculties and personal will](../../sources/07-wills/case.json)
as an **Unused alternative** for this leaf. The same book supplies the
selected proof of the personal count one turn earlier.

Each document leaf lists the other active books that directly grant the
exact signed literal, in document key order. Each entry gives the document,
locator and local mapping path. These entries add no lemmas, roots or answers.
The list excludes personal premises, inferred support and inactive books.
An empty list leaves open whether another derivation exists.

## Reconcile the counts

```sh
python3.12 -B -m casaubon run all --quiet
python3.12 -B -m casaubon check
python3.12 -B -m unittest tests.test_crosswalk
```

* Of 127 question lines, 120 produce a judgment. Their 240 signed roots
  include 70 direct document grants, 22 rule conclusions, 20 hypothetical
  personal premises and 128 absence proofs. Counts include repeated uses.
  A derived root can depend on several direct leaves.
* Add 23 judgments before commitments, two new clashes after commitments
  and five successful rule requests to obtain 150 answers in 50 scopes.
  [Case 05, line 16](../../sources/05-chalcedon/dialogue.txt#L16) produces
  both a prior judgment and a clash. Two blocked rule attempts and one
  report have no answer and fall outside the question count.
* [Case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10) is a
  successful `by title` request. Answer 29 derives the title through birth
  using 431's union and birth mapping. [Case 10, line 13](../../sources/10-premises/dialogue.txt#L13)
  pools speakers' hypothetical premises and gives BOTH without any book.
  Pooling brings grants together before closure. Comparing separate closures
  would lose the distributed argument.

## Scope of the index

`build("07")` and `--case 07` select the same rows and totals. A number,
slug or folder name works. Omitting the selector includes all 13 cases.
The full replay always runs before filtering. Answer numbers follow sample
order. Equal document and local grant sets intentionally share scopes and
lemmas across turns, even when readings or speakers differ. Resolve names
within the displayed scope. Physical declaration order can differ from
answer order. Editing the inputs can change names and line numbers.

Rows cover questions, rule requests, reports and commitments. JSON adds
supposition depth, active readings, full normalized grants and reachable
[lemma dependencies](../certify/README.md), including exclusions and
blocked rules for absence. The text view shows both roots and expands only
successful derivations. Excluded constructors supply no passage evidence.
`input-N` indexes sorted personal assumptions from one. All trial premises
are hypothetical. A requested rule can differ from the proof chosen for
its conclusion.

The bound is the complete bundled replay with one emitted certificate per
judgment, without truncation. The lookup of unused direct grants does
not search for alternative derivations. The
crosswalk checks both generated modules in memory against the bundled bytes
and refuses stale output. Forward closure and backward certification share
the grants and acyclic rules. They can choose different proofs. The index
follows the emitted one. [Agda](../../agda/README.md) checks emitted contexts.
The index does not run Agda or certify historical readings, the interpreter
or the transcript-to-context mapping.
