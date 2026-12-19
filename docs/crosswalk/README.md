# From a passage to a session answer

**What does οὐ ποιηθέντα deny?** In the Nicene dialogue, Defender
can deny that the Son was created because the editors read “made” as
“created”. Even with begetting and shared essence granted, the other
Nicene premises leave that question open in this fragment.

## Two claims in one clause

The [catalog](../../sources/catalog.json) records the Greek of Nicaea I,
Creed (325), under [nicaea-son](../../sources/catalog.json#L32-L47),
“Profession, clause on the Son”.

> γεννηθέντα οὐ ποιηθέντα, ὁμοούσιον τῷ πατρὶ

The local English gloss reads “Begotten, not made, of the same substance
as the Father.” The catalog credits Fourth Century Christianity,
[Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/).
The edition links record attribution only. No external edition was consulted.

A search for ὁμοούσιον finds the clause by its last expression. The
editors read that expression as shared essence, `sameessence(word,father)`.
The ground for denying creation lies a few words earlier. In the contrast
with γεννηθέντα, **οὐ ποιηθέντα** excludes making. Identifying making
with creation gives [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13)
the direct signed premise `!created(word)`. The Latin rendering
[nicaea-latin](../../sources/catalog.json#L48-L63), credited to
[Early Church Texts](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm),
has *non factum*. Both records link to the same denial under one document key.

The [Nicaea study](../studies/01-nicaea.md#compare-the-two-languages-of-the-profession)
also distinguishes what the two short records illustrate from what the
wider profession grants. Neither record links `begotten(word,father)`,
though it too belongs to §1.

## Why the certificate needs two proofs

The invented reader Defender accepts [`325` alone](../../sources/01-nicaea/dialogue.txt#L4)
and asks `Defender ? created(word)` on [line 10](../../sources/01-nicaea/dialogue.txt#L10).
In the [typed vocabulary](../../casaubon/corpus.py#L12-L24), `created` takes
a Person and `word` names the Son. The question asks for the affirmation.
[Scope-2.answer-6](../../agda/Sessions.agda#L75) gives **OPPOSED**.

* On the left, [`absent-5`](../../agda/Sessions.agda#L68-L69) maps any
  derivation of the affirmation to the empty type `⊥`. Its sole case,
  `given ()`, would require a local grant. [Scope-2](../../agda/Sessions.agda#L43-L45)
  admits only the book.
* On the right, [`proof-6`](../../agda/Sessions.agda#L71-L72) applies
  [`from-325-2`](../../agda/Councils.agda#L90) to `read-325`. This derives
  the signed denial directly.

An absence proof leaves open whether the opposite sign follows.
A signed denial leaves open whether both signs follow. Together the
two proofs establish the verdict for these grants. Agda checks
the pair in the emitted context. It cannot decide how far the Greek
contrast extends.

The gloss says “made”. A reader might accept the contrast with
“begotten” yet hesitate to extend it to everything counted as creation.
In a [hypothetical trial](#hypothetical-trial-without-the-identification),
the four remaining grants of `325` yield neither sign of `created(word)`.
Restoring just the denial changes OPEN to OPPOSED. The trial tests the
consequences of that narrower reading without attributing it to the council.

## Which questions have no answer?

An OPEN question has a certificate. An ambiguous phrase has yet to
identify a single question. Each case begins with no documents, readings
or commitments. The crosswalk keeps physical line numbers including
comments. These seven `?` moves have an empty `answers` list. The
interpreter's `diagnostic` gives the alternatives or failed argument check.

| Case and line | Reason |
| --- | --- |
| 02:3 | AMBIGUOUS · hypostasis as essence or person |
| 04:13 | ILL-TYPED · divine is a Nature where born requires a Person |
| 04:14 | AMBIGUOUS · suffering in flesh or divinity |
| 06:3 | AMBIGUOUS · nature as union, fusion or number |
| 07:3 | AMBIGUOUS · natural or personal will |
| 08:7 and 08:8 | ILL-TYPED · icon is an Image where both predicates require a Person |

The [original case 07](../../sources/07-wills/dialogue.txt) and this
reduction start from the same empty session. The reduction retains
lines 2–5, 10–11 and 13–14.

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

In both replays “one will” gives AMBIGUOUS, OPPOSED, OPEN and SUPPORTED.
In the full replay the last three are answers 61, 66 and 67. Answers
61 and 66 share `Scope-15` because the grants stay fixed while the
reading changes.

[681, Exposition, natural volitions and action](../../sources/07-wills/case.json)
grants two natural wills. A rule excludes one on that axis. The personal
reading changes the question. OPEN has two absence proofs (`unsettled` in
Agda) relative to this fragment. [2014, §8](../../sources/07-wills/README.md)
then grants one personal will directly. Attributing that personal count to
681 would erase the observed change when B adds 2014.

## Which other books grant the same claim?

At [line 6](../../sources/07-wills/dialogue.txt#L6) and
[line 15](../../sources/07-wills/dialogue.txt#L15) the question stays fixed
while the available books change.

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

* Of 127 question lines, 120 produce a judgment. Their 240 signed roots
  include 70 direct document grants, 22 rule conclusions, 20 hypothetical
  personal premises and 128 absence proofs. Counts include repeated uses.
  A derived root can depend on several direct leaves.
* Another 23 judgments before commitments, two new clashes after commitments
  and five successful rule requests bring the total to 150 answers in 50 scopes.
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

A case selector accepts a number, slug or folder name. Omitting the
selector includes all 13 cases.
The full replay always runs before filtering. Answer numbers follow sample
order. Equal document and local grant sets intentionally share scopes and
lemmas across turns, even when readings or speakers differ. Names are local
to the displayed scope. Physical declaration order can differ from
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
not search for alternative derivations. The crosswalk checks both
generated modules in memory against the bundled bytes
and refuses stale output. Forward closure and backward certification share
the grants and acyclic rules. They can choose different proofs. The index
follows the emitted one. [Agda](../../agda/README.md) checks emitted contexts.
The index does not run Agda or certify historical readings, the interpreter
or the transcript-to-context mapping.

## Reproduction and command reference

These read-only examples run offline from the repository root with
Python 3.10 or newer and the standard library. The crosswalk never fetches
editions. The first search finds `nicaea-son` even without accents.

```sh
python3.12 -B -m casaubon catalog 'ομοουσιον'
python3.12 -B -m casaubon.crosswalk --case 01
python3.12 -B -m casaubon.crosswalk --case wills --json
python3.12 -B -m casaubon.crosswalk
```

### Hypothetical trial without the identification

In a fresh `python3.12 -B dialogue.py` session, the following moves
supply the grants as personal assumptions. No books, commitments or
readings are active initially. The first four moves reproduce three
grants from the profession and one from the [closing anathemas](../../sources/01-nicaea/case.json#L14-L16).

```plaintext
Trial + begotten(word,father)
Trial + sameessence(word,father)
Trial + god(word)
Trial - priorabsence(word)
Trial ? created(word)
Trial - created(word)
Trial ? created(word)
```

The two questions give OPEN and OPPOSED. Each commitment displays the
judgment **before** the premise enters the context. This Python trial
has no answer number in the bundled Agda sessions.

### Which questions use the excerpt?

The Python API matches a document and an exact signed grant to the
catalog records linked to that pair.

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

### Wills comparison and replay totals

The case 07 reduction above runs in a fresh `python3.12 -B dialogue.py`
session. The case selector below gives the same rows and totals as `build("07")`.
The Python example prints the selected leaf and its unused alternatives.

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

The full replay and consistency checks run from the same directory.

```sh
python3.12 -B -m casaubon run all --quiet
python3.12 -B -m casaubon check
python3.12 -B -m unittest tests.test_crosswalk tests.test_paper_crosswalk
```
