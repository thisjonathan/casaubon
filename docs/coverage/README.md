<a id="audit-transcription-coverage"></a>

# How much evidence is there for an editorial mapping?

In the [local account of the *Exposition of faith*](../../sources/07-wills/README.md#L5-L14)
of Constantinople III, the human will follows the divine. The wills
remain distinct even as they agree. How much of that
reading can we check when the catalog quotes none of the council’s words?

The [mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
makes two choices that a reader might want to examine separately.
The editor records the absence of opposition and counts exactly
two **natural** wills. Each choice supplies a premise, called a *grant*.
In the [dialogue](../../sources/07-wills/dialogue.txt#L2-L14) both lead
to the same verdict, **OPPOSED**, by different arguments.

| A’s question about Constantinople III (`681`) | Direct grant | How the certificate answers |
| --- | --- | --- |
| Do the wills oppose each other? | `!opposition` | [Answer 64](../../agda/Sessions.agda#L848-L856) takes the denial directly from the document. |
| Is there one natural will? | `count(naturalwills,two)` | [Answer 61](../../agda/Sessions.agda#L806-L821) derives the denial by excluding a rival exact count. |

The catalog has **zero excerpt links** for each premise. Only the first
premise is itself a denial. In the second argument the denial
`!count(naturalwills,one)` has no inventory row at all, because it comes
from the [counting rule](../../casaubon/corpus.py#L94-L101). A reader who
accepts the count but doubts that following excludes opposition could
therefore retain the second argument while disputing the first.

The exclamation mark records a signed denial. Since this calculus permits
conflicting evidence, each certificate must also show that a derivation
of the affirmation from these grants would yield a contradiction.
That second step is constructive negation of derivability.

## What the blank leaves undecided

In [case 07](../studies/07-wills.md), “one will” belongs to the trial
readers’ English vocabulary. A and B deliberately share `681` to hold
the evidence fixed. Their question begins **AMBIGUOUS**. A counts natural
faculties and gets the second answer above. B counts the will of the
acting subject. For that question [answer 66](../../agda/Sessions.agda#L868-L885)
excludes derivations of **both** signs of `count(personalwills,one)`.
The result is **OPEN** within this fragment.

One might infer one personal will from the [one subject](../../sources/07-wills/case.json#L8-L15)
of the *Exposition*. That hypothetical rule would settle B’s question
already. The registered rule compares numbers only within a single
category. B keeps the personal reading and adds the Anglican–Oriental
Orthodox agreement of Cairo (`2014`). The [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
supplies the personal count directly, so [answer 67](../../agda/Sessions.agda#L887-L908)
is **SUPPORTED**.

Although the answer changes, excerpt coverage remains **0/10** for
Constantinople III and **0/8** for Cairo. Neither has a catalog
transcription or gloss. Python’s forward search and the backward
certificate search share the same premises and rules. [Agda checks](../../agda/README.md#what-the-check-establishes)
the judgments in the emitted contexts. The question of wording
becomes especially acute when two councils share a premise and we
have a Greek excerpt for only one of them.

## The same count in two documents

In the [Definition of Chalcedon](../../sources/05-chalcedon/case.json),
“Final confession, four adverbs”, the catalog entry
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

An excerpt can also lack a model. At [john-word-grc](../../sources/catalog.json#L302-L314)
the catalog transcribes the final clause of John 1:1, *καὶ θεὸς ἦν ὁ λόγος*,
and glosses it as “and the Word was God”. The editor reserves the identification
of ὁ λόγος with the formal term `word` for a separate reading. With
`document: null` and no grants, this excerpt lies outside the denominator.

## How much does a second language add?

In [325, Profession §1](../../sources/01-nicaea/case.json),
`!created(word)` has both `nicaea-son` (Greek, `grc`) and `nicaea-latin`
(Latin, `la`). The Latin rendering shares the Greek clause's formal mapping.
These two links cover one denial. Both also link to `sameessence(word,father)`,
which counts separately.

Greek covers 19 and Latin 15 of the 114 direct grants. The two languages
share `[325] !created(word)` and `[325] sameessence(word,father)`, so
their union covers 32. The same two grants connect the Greek and Latin
Nicaea citations, the only overlapping pair among 19 edition citations.
The Greek citation also covers `!priorabsence(word)` at Closing anathemas §2.

The [two catalog records](../../sources/catalog.json#L32-L63) pair
[οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/) with
[non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
The glosses say “not made”. Equating making with creation is an editorial
choice. A reader who distinguishes them might dispute the link.

If the editor removed only the Greek link to the
denial, the Latin would still cover it. Removing both links to the denial
would lower coverage to 31/114. The unchanged
[Profession §1 mapping](../../sources/01-nicaea/case.json) would still
give OPPOSED for `created(word)`. The signed denial is a direct
grant. The audit makes no constructive impossibility claim. Edition URLs
are catalog references and are never fetched.

Language tells us which of these two excerpts belongs to each citation.
With two Greek editions that clue disappears. Suppose two hypothetical
copies of `nicaea-son` have different IDs and edition labels, and both
link only to the denial. Exchanging the labels reverses which excerpt
a reader should check under each citation, yet the ordinary inventory
and intersections remain identical.

This is an instance of the [criterion for recovering a distinction](../../agda/README.md#which-distinctions-must-a-report-preserve).
Any answer recoverable from a report must agree whenever the reports
agree. Even a complete list of IDs for the denial leaves their assignment
to editions undecided. Listing the IDs under each citation restores that
assignment while leaving the interpretation of “not made” fixed.

## Which missing excerpt would help explain the most judgments?

The worklist ranks unquoted premises by their use in the dialogues.
The natural count that settled A’s question comes first. Six judgments
use [the council’s grant](../../sources/07-wills/case.json#L16-L21) of
`count(naturalwills,two)` along two proof routes. At [line 5](../../sources/07-wills/dialogue.txt#L5),
`naturalwillsTwoExcludesOne` derives the opposite of A's question.
Lines 6, 15 and 17 and [case 11 lines 40 and 42](../../sources/11-counterpositions/dialogue.txt#L40)
use the grant directly. The objections in case 11 are hypothetical.

The ranking depends on which questions the speakers ask and which
proof the interpreter keeps. The [alternative witnesses](#check-for-alternative-direct-witnesses)
explain why Cairo can supply the very same count and receive no credit
for it. Neither frequency nor the presence of a quotation establishes
historical importance or verifies a translation. Only the local records
were consulted.

## Reproduction and inventory reference

The commands run offline from the repository root. The case search returns
no excerpts. The two source queries recover the same count from different
locators. The [replay with additional trials](../studies/07-wills.md#reproduction) isolates
what changes when B adds Cairo.

```sh
python3.12 -B -m casaubon.coverage
python3.12 -B -m casaubon.coverage --json
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon source 451 'count(natures,two)'
python3.12 -B -m casaubon source 681 'count(natures,two)'
python3.12 -B -m casaubon run 07
python3.12 -B -m casaubon.coverage --empty-grants --json
```

Rows follow registry order. Each gives the formal passage locator,
signed grant, number of links and matching IDs with languages in catalog order.

The default UTF-8 JSON report has three fields.

* `documents` lists each key, title, case folder, totals and ordered `grants`.
  Each grant has a registry `locator`, signed `grant`, `count` and `excerpts`.
  Each excerpt reference gives its ID, language, work and own catalog locator.
* `totals` gives `covered` out of `grants`. The `zero`, `one` and `multiple`
  bins partition grants by link count both here and per document. Overall
  totals also count documents, catalog excerpts and catalog-only excerpts.
* `catalog_only` lists excerpts whose document is null. Their denominator in
  the text report is all catalog excerpts. An entry with a document but no
  grants contributes only to the excerpt total. The optional
  `--empty-grants` (also `--e`) lists these document-linked entries in catalog order
  under `empty_grants`. The current list is empty.

### Compare languages and editions

`--intersections` extends the inventory or worklist. The ordinary inventory
still gives the registry locator and excerpt IDs for each shared grant.

```sh
python3.12 -B -m casaubon.coverage --intersections
python3.12 -B -m casaubon.coverage --intersections --json
python3.12 -B -m casaubon catalog --document 325 --grant '!created(word)'
python3.12 -B -m casaubon source 325 'created(word)'
```

```python
from casaubon import catalog, coverage, registry

report = coverage.intersections(registry.DOCS, catalog.load())
for axis, section in report["intersections"].items():
    for pair in section["pairs"]:
        print(axis, pair["left"], pair["right"], pair["grants"])
```

The function takes a validated passage sequence with its matching registry.
The Greek and Latin excerpts of the Nicene profession both link to
`[325] !created(word)`. Their distinct IDs let a reader trace two excerpts
for one covered grant. Listing the denial twice inside `nicaea-son` would
give the appearance of a second witness without supplying another passage.

For callers constructing passages directly, `coverage.intersections` checks
for repeated grants within a passage and for grants on excerpts with
`document=None`. Before building the inventory it raises `ValueError` naming
the first passage in input order with either fault and, for a repetition,
the signed grant. An unlinked excerpt with empty grants remains catalog-only.

The API and JSON add `intersections.languages` and `intersections.editions`.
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

#### Trace a shared grant to both citations

`--edition-excerpts` includes the intersections and lists the matching
IDs under each shared edition grant. For `[325] !created(word)`, the
left citation has `nicaea-latin` and the right has `nicaea-son`.
Although `nicaea-before` belongs to the same Greek citation, it links
to the closing anathemas and supplies no evidence for this denial.

```sh
python3.12 -B -m casaubon.coverage --edition-excerpts
python3.12 -B -m casaubon.coverage --edition-excerpts --json
```

```python
from casaubon import catalog, coverage, registry

report = coverage.intersections(registry.DOCS, catalog.load(), include_edition_excerpts=True)
for pair in report["intersections"]["editions"]["pairs"]:
    for row in pair["grants"]:
        for key in (pair["left"], pair["right"]):
            print(row["document"], row["grant"], key, row["excerpt_ids"][key])
```

In JSON and Python, `excerpt_ids` maps just the pair’s two bibliography
keys to all matching IDs in catalog order. Several IDs under one key
still give one shared row per document and signed grant for that pair.
For a grant shared by *k* citations, each matching ID appears in
*k* − 1 pairs, without truncation. Language rows and counts stay
unchanged. Omitting the option leaves out `excerpt_ids`.

### Prioritize transcription gaps

`--worklist` replays the checked-in dialogues and ranks every
document–grant pair with zero links. The text appends the full inventory.
JSON keeps the three inventory fields above and adds `policy` and an ordered
`worklist`. Only the worklist requires dialogue replay.

```sh
python3.12 -B -m casaubon.coverage --worklist
python3.12 -B -m casaubon.coverage --worklist --json
python3.12 -B -m casaubon source 681 opposition
python3.12 -B -m casaubon source 681 'count(naturalwills,one)'
```

#### Reproduction after an edit

A proposed [catalog link](../../sources/README.md#historical-catalog) needs
support from the local reading and excerpt. A single link in either
language suffices to keep a grant out of the queue.
After a catalog edit, run `python3.12 -B -m casaubon check` and repeat the audit.

#### Check a score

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

#### Can a saved OPEN judgment cite a denial?

At [case 07 line 8](../../sources/07-wills/dialogue.txt#L8), A asks whether
the wills are opposed. The [mapping of the Exposition, natural volitions
and action](../../sources/07-wills/case.json) records both `concord` and
`!opposition` for `681`. The second grant answers A directly. With no
documents or local commitments the same question is OPEN. Copying that
answer into the council sample would give an editor a route to a denial
while claiming that neither sign could be derived.

```python
from casaubon import catalog, coverage, dialogue

samples = dialogue.run(["use 681", "A ? opposition"], label="trial", quiet=True).samples
docs, local, query, verdict, source = samples[0]
print(verdict)  # opposed
try:
    coverage.worklist(catalog.load(), [(docs, local, query, "open", source)])
except ValueError as error:
    print(error)  # sample 1: 'opposition' supplied 'open', derived 'opposed' (source 'trial line 2, A')
```

Before crediting a route, the worklist checks document keys in order,
requires a canonical signed query and checks the saved verdict against
both signs in the full closure. With or without `include_comparisons`, the
first failure raises `ValueError` and returns no report. A comparison may
still yield OPEN after restricting the evidence.

The sample number counts judgments from one across the input, so it can
diverge from the line number even in a short dialogue. Here the first
judgment occurs on line 2 because line 1 selects the council. For a
five-field sample the diagnostic also gives the saved source label to
help locate the turn. The check establishes consistency with the supplied
context but cannot verify the label itself.

#### Check for alternative direct witnesses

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
alternative references naming `681`. Reversing the documents in a trial
sample would credit Cairo and list the council as the alternative. The
answer would still be SUPPORTED.

Repeating the council’s key adds no witness. Like the dialogue, the
worklist keeps the first occurrence of each key within a sample. Thus
`("681", "681", "2014")` gives the same report as `("681", "2014")`.
Only Cairo appears as an alternative for this grant, and enabling
comparisons gives one row for the council followed by one for Cairo.
Asking the question again still counts as a separate judgment.

Each sample therefore needs its document keys in witness order.
A `set` or `frozenset` can yield a different
first witness on another run. With comparisons enabled or disabled, the
worklist rejects either collection before selecting a proof and raises
`ValueError` with the sample number and saved source.

Cairo's `count(operations,two)` has neither selected uses nor alternative
references. At line 7 only `681` is available, and the later questions with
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

#### Which argument did the speaker ask to see?

When [case 06 ends](../../sources/06-one-nature/dialogue.txt#L15)
by asking whether Mary is *Theotokos*, the [mapping of Constantinople II
(`553`)](../../sources/06-one-nature/case.json) answers directly from
Anathema 6. Suppose A asks instead how the title follows from the identity
of the one Mary bore. The [rule `title`](../../casaubon/corpus.py#L76-L77)
combines the Word’s human birth (Anathemas 2–3) with his divinity
(Anathema 10). A reader following that argument needs to check both
premises against the council’s wording, even though neither earns a
point in this trial. Whether the council itself argued from those clauses
to the title remains open. Only the local mapping was consulted.

The [uniqueness theorem for verdicts](../../agda/StatusLaws.agda#L13)
settles how two certificates for the same grants and question must
agree. It leaves the derivation free to vary. Here even the saved
judgments are identical, since each session asks about the title on
line 2 and receives **SUPPORTED**. The offline example retains the move
alongside its judgment to recover the speaker’s choice.

```sh
python3.12 -B -c '
import json
from casaubon import catalog, coverage, dialogue

for move in ("A ? theotokos(mary)", "A by title"):
    history = dialogue.iter_history(["use 553", move], "trial")
    report = coverage.history_worklist(catalog.load(), history)
    print(move)
    for row in report["worklist"]:
        if row["requested_routes"]:
            print(row["document"], row["grant"], json.dumps(row["requested_routes"]))
    for entry in coverage.format_text(report).split("\n\n"):
        if "Requested route" in entry:
            print(entry)
'
```

Only `A by title` adds a **Requested route** for each of
`born(word,mary,human)` and `god(word)`. Both rows retain scores of
`(0, 0)`, while the direct `theotokos(mary)` keeps `(1, 1)`. Each
`requested_routes` entry gives the signed `root`, the ordered `rules`
beginning with the requested rule and the same `uses` fields as a selected
route. Here both uses point to sample 1, `trial line 2, A`.

`history_worklist` consumes all supplied history moves once, numbering
judgments across moves. A blocked request has no judgment. When the
requested rule already supplies the first proof, as with `use 431` and
`A by title`, the ordinary routes suffice. Only the requested conclusion
uses a specified rule. Its premises follow their first proofs, and only
unlinked grants of the first supplying documents appear in the audit.
An empty list can therefore coexist with other possible arguments.
The extra routes leave alternative witnesses, scores and ordering intact.
