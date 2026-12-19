# Audit transcription coverage

What does an empty coverage cell tell us about a council’s teaching?
In [case 07](../studies/07-wills.md), Constantinople III (`681`) scores
**0/10** and Cairo (`2014`) **0/8**. Both mappings grant two natural
wills. The zero means that no catalog excerpt links to that signed grant
in that document. Only Cairo also grants one personal will.

## The same count in two documents

The [Chalcedon record](../../sources/05-chalcedon/case.json) gives us
a point of comparison. In the Definition, “Final confession, four adverbs”,
[chalcedon-natures](../../sources/catalog.json#L156-L174) transcribes
*ἐν δύο φύσεσιν*. The local gloss begins “Recognized in two natures”.
The editor maps the numeral to `count(natures,two)` and the four adverbs
to four separate exclusions. This excerpt covers **5 of 14** grants in
`451`. Even at the same registry locator, “Definition, final confession”,
`count(subjects,one)` has no excerpt link.

Constantinople III also grants `count(natures,two)` in the
[Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15).
The question returns **SUPPORTED** for each document separately.
Counting distinct formulas across the corpus would let the Greek words
at Chalcedon stand for both occurrences. We would lose sight of the
missing transcription for Constantinople III.

The audit therefore counts each document key paired with each direct
signed grant in its `case.json`. Across the [registry](../../casaubon/registry.py),
**32 of 114** such pairs have at least one explicit link in the
[validated catalog](../../sources/catalog.json). A second excerpt for the
same pair adds nothing to the numerator. Deductions never enter the denominator.

## What the blank leaves undecided

Neither case 07 document has a transcription or gloss in the catalog.
The [local summaries](../../sources/07-wills/README.md#L5-L14) describe
the human will following the divine in the *Exposition* and attribute
one personal will to the acting subject in Cairo §8, p. 5.
“One will” is the trial readers’ English question.

In the [dialogue](../../sources/07-wills/dialogue.txt#L2-L14), A and B
share `681` so that the evidence stays fixed while the reading changes.
At first the question is **AMBIGUOUS**. A chooses the natural sense.
The [grant of two natural wills](../../sources/07-wills/case.json#L16-L21)
yields a denial of `count(naturalwills,one)` by the
[exact count rule](../../casaubon/corpus.py#L94-L101). A gets **OPPOSED**.

B chooses the personal sense. Neither sign of `count(personalwills,one)`
follows in this fragment, so B gets **OPEN**. There is no row for that
claim in the `681` inventory. B keeps the reading and adds `2014`.
The answer becomes **SUPPORTED**. The [direct grant in §8](../../sources/07-wills/case.json#L34-L39)
has a row, and its link count is zero.

One might take the unity of the acting subject to imply one personal
will. Under that hypothetical rule, the single subject in `681` would
already give B support. Both coverage fractions would stay the same.
The current rule excludes rival numbers only for the same thing counted.

An excerpt can also lack a model. At [john-word-grc](../../sources/catalog.json#L302-L314)
the catalog transcribes the final clause of John 1:1, *καὶ θεὸς ἦν ὁ λόγος*,
and glosses it as “and the Word was God”. The editor reserves the identification
of ὁ λόγος with the formal term `word` for a separate reading. With
`document: null` and no grants, this excerpt lies outside the denominator.

Coverage cannot establish how much of an ancient work survives, verify a
translation or settle a disputed reading. Only local records were consulted.
The [Agda checks](../../agda/README.md) concern judgments in emitted contexts.

## Reproduction and inventory reference

The commands run offline from the repository root. The case search returns
no excerpts. The two source queries recover the same count from different
locators. The [shorter replay](../studies/07-wills.md#reproduction) isolates
what changes when B adds Cairo.

```sh
python3.12 -B -m casaubon.coverage
python3.12 -B -m casaubon.coverage --json
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon source 451 'count(natures,two)'
python3.12 -B -m casaubon source 681 'count(natures,two)'
python3.12 -B -m casaubon run 07
```

Rows follow registry order. Each gives the formal passage locator,
signed grant, number of links and matching IDs with languages in catalog order.

For example, in [325, Profession §1](../../sources/01-nicaea/case.json),
`!created(word)` has both `nicaea-son` (Greek, `grc`) and `nicaea-latin`
(Latin, `la`). The Latin rendering shares the Greek clause's formal mapping.
These two links cover one denial. Both also link to `sameessence(word,father)`,
which counts separately. The records appear under
`python3 -m casaubon catalog --document 325 --grant '!created(word)'`.

The UTF-8 JSON report has three fields.

* `documents` lists each key, title, case folder, totals and ordered `grants`.
  Each grant has a registry `locator`, signed `grant`, `count` and `excerpts`.
  Each excerpt reference gives its ID, language, work and own catalog locator.
* `totals` gives `covered` out of `grants`. The `zero`, `one` and `multiple`
  bins partition grants by link count both here and per document. Overall
  totals also count documents, catalog excerpts and catalog-only excerpts.
* `catalog_only` lists excerpts whose document is null. Their denominator in
  the text report is all catalog excerpts. An entry with a document but no
  grants contributes only to the excerpt total.

## Compare languages and editions

`--intersections` extends the inventory or worklist. The ordinary inventory
still gives the registry locator and excerpt IDs for each shared grant.

```sh
python3.12 -B -m casaubon.coverage --intersections
python3.12 -B -m casaubon.coverage --intersections --json
python3.12 -B -m casaubon catalog --document 325 --grant '!created(word)'
python3.12 -B -m casaubon source 325 'created(word)'
```

Greek covers 19 and Latin 15 of the 114 direct grants. The two languages
share `[325] !created(word)` and `[325] sameessence(word,father)`, so
their union covers 32. The same two grants connect the Greek and Latin
Nicaea citations, the only overlapping pair among 19 edition citations.
The Greek citation also covers `!priorabsence(word)` at Closing anathemas §2.

[The two catalog records](../../sources/catalog.json) pair
[οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/) with
[non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
The glosses say “not made”. Equating making with creation is an editorial
choice. A reader who distinguishes them might dispute the link.

**Counterfactual.** If the editor removed only the Greek link to the
denial, the Latin would still cover it. Removing both links to the denial
would lower coverage to 31/114. The unchanged
[Profession §1 mapping](../../sources/01-nicaea/case.json) would still
give OPPOSED for `created(word)`. The signed denial is a direct
grant. The audit makes no constructive impossibility claim. Edition URLs
are catalog references and are never fetched.

```python
from casaubon import catalog, coverage, registry

report = coverage.intersections(registry.DOCS, catalog.load())
for axis, section in report["intersections"].items():
    for pair in section["pairs"]:
        print(axis, pair["left"], pair["right"], pair["grants"])
```

The function takes a validated passage sequence with its matching registry. The API
and JSON add `intersections.languages` and `intersections.editions`.
Each has sorted `groups` keyed by language code or
[bibliography key](../bibliography/README.md). Each group reports
`covered` out of the common `totals.grants`. An edition also gives its
exact work, language, edition label and URL. Matching labels alone can
conflate works, as with “The Latin Library”. Catalog-only citations
remain visible with zero coverage.

Each unordered pair appears once in key order if it shares any grants.
Missing pairs have zero overlap. Each `grants` list gives document keys
and signed grants in registry order. Repeated links count once within a
group. The same formula under two keys stays separate. A grant in three
groups appears in all three pairs, so `totals.covered` gives the union.
The report enumerates all pairs per linked grant without truncation.
Output can grow quadratically in the number of citations sharing one
grant. These overlaps compare editorial links only, without pooling
premises or computing consequences.

## Prioritize transcription gaps

`--worklist` replays the checked-in dialogues and ranks every
document–grant pair with zero links. The text appends the full inventory.
JSON keeps the three inventory fields above and adds `policy` and an ordered
`worklist`. Without `--worklist` neither command runs the dialogues.

```sh
python3.12 -B -m casaubon.coverage --worklist
python3.12 -B -m casaubon.coverage --worklist --json
python3.12 -B -m casaubon run 07
python3.12 -B -m casaubon source 681 'count(naturalwills,one)'
```

The first entry comes from the
[`681` mapping](../../sources/07-wills/case.json), “Exposition, natural
volitions and action”. Its `count(naturalwills,two)` has six judgments
and two routes. At [line 5](../../sources/07-wills/dialogue.txt#L5),
`naturalwillsTwoExcludesOne` derives the opposite of A's question.
Lines 6, 15 and 17 and [case 11 lines 40 and 42](../../sources/11-counterpositions/dialogue.txt#L40)
use the grant directly. The objections in case 11 are hypothetical.
The denial concerns natural wills alone. [Cairo §8](../../sources/07-wills/README.md)
supplies the personal count at line 14. Importing that reading into
`681` would obscure the change of source.

### Reproduction after an edit

Check the local reading and any existing excerpt before proposing a
[catalog link](../../sources/README.md#historical-catalog). A gap means
no explicit link for this signed grant. Greek and Latin links to the
same grant, as with `325` above, keep it out of the queue together.
After a catalog edit, run `python3.12 -B -m casaubon check` and repeat the audit.

### Check a score

```python
from casaubon import catalog, coverage, dialogue

report = coverage.worklist(catalog.load(), dialogue.examples())
for row in report["worklist"][:3]:
    print(row["document"], row["locator"], row["grant"],
          row["judgments"], row["proof_routes"])
    for route in row["routes"]:
        print(route["root"], route["rules"], route["uses"])
```

The inputs are validated catalog entries and ordered `Session.samples` from this
registry. The CLI uses every sample from every case, each starting empty.
There is no cutoff. The score compares two counts in order, highest first.

1. `judgments` counts distinct one-based `sample` numbers across the row's
   routes. Each use gives the transcript `source` (including line and voices),
   signed `query` and `verdict`. A judgment before commitment and a new clash
   on the same line count separately. BOTH checks both signs. OPEN contributes
   no path. Ambiguous readings produce no sample.
2. `proof_routes` counts distinct pairs of signed proof `root` and ordered
   `rules` from that root down to this grant. An empty list means direct use.
   Repeated uses of a route share one entry in `routes`. For example,
   [431, Cyril II, union and birth](../../sources/04-ephesus/dialogue.txt#L10)
   supplies `sameperson(child,word)` via `title` then `birth` when tracing
   `theotokos(mary)` back to its premises.

Ties retain registry order. Gaps with no selected uses have two zeros and an
empty route list.

### Check for alternative direct witnesses

Each worklist row also lists `alternative_witnesses` in sample order. Each
reference has the same fields as a selected use plus `selected_document`,
the first document in the sample that directly grants the same signed leaf.
The row's document could supply that leaf too, even under a rule. Each
sample appears at most once per row across both signs and all paths. The
text report shows the count and references only for nonempty lists.
These references never change scores, ordering or coverage.

```python
from casaubon import catalog, coverage, dialogue

report = coverage.worklist(catalog.load(), dialogue.examples())
for row in report["worklist"]:
    if row["document"] == "2014" and row["judgments"] == 0:
        refs = row["alternative_witnesses"]
        print(row["grant"], len(refs))
        for ref in refs:
            print(ref["source"], ref["selected_document"])
```

At [case 07 line 15](../../sources/07-wills/dialogue.txt#L15) and again
at line 17, shared `681` precedes B's supplementary `2014`. Both grant
`count(naturalwills,two)`, so the Cairo row has zero selected uses and two
alternative references naming `681`. Cairo's `count(operations,two)` has
neither. At line 7 only `681` is available, and the later questions with
both documents never use that leaf. An empty list concerns only the
selected leaves in the supplied samples. It says nothing about proofs
through other rules or documents outside those contexts.

**Proof-selection bias.** The audit follows Python forward closure's first
proof per available sign, even for a `by` move requesting a particular rule.
Document order, rule order and the choice of questions affect rankings.
Local commitments can enable rules but receive neither document credit
nor alternative references. A pooled question uses its combined context.
Independent comparison requires a separate query for each document.
The [proof explorer](../provenance/README.md) shows alternative proofs. The ranking
measures selected use only. It cannot establish necessity, historical
importance or which proof the Agda generator chose.
