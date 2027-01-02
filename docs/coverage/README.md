<a id="audit-transcription-coverage"></a>

# How much evidence is there for an editorial mapping?

According to the [local summary of Constantinople III’s *Exposition of faith*](../../sources/07-wills/README.md#L5-L14),
Christ’s human will follows his divine will. The two agree and remain
distinct. A reader might accept that the wills agree and still doubt
that agreement excludes opposition. Does the council itself rule out
opposition, or have we drawn that conclusion from its account of
how the wills agree?

The catalog gives us no quotation from the council. We do have the
editor’s [mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21).
Casaubon calls each claim the editor takes directly from a passage a
*grant*. Here the editor records agreement (`concord`) and the denial
of opposition (`!opposition`) as separate grants. A third grant counts
exactly two natural wills.

In the [dialogue](../../sources/07-wills/dialogue.txt#L2-L14), the reader A
receives the verdict **OPPOSED** for both questions below. Which
answer depends on the disputed denial? Each proof, or *certificate*,
shows us what to look for in the passage.

| A’s question about Constantinople III (`681`) | Direct grant | How the certificate answers |
| --- | --- | --- |
| Do the wills oppose each other? | `!opposition` | [Answer 64](../../agda/Sessions.agda#L848-L856) takes the denial directly from the document. |
| Is there one natural will? | `count(naturalwills,two)` | [Answer 61](../../agda/Sessions.agda#L806-L821) derives the denial by excluding a rival exact count. |

Only the first answer requires words that exclude opposition.
For the second we need words warranting the count of two. Even if
we suspend judgment about opposition, the [counting rule](../../casaubon/corpus.py#L94-L101)
excludes exactly one natural will because rival exact counts of
the same thing are incompatible.

The exclamation mark in `!opposition` and `!count(naturalwills,one)`
records a signed denial. Proving the denial settles only part of
what **OPPOSED** means. Conflicting evidence can support both sides, so
each certificate must also show that any derivation of the affirmation
from these grants would lead to a contradiction. This second step
is constructive negation of derivability.

The inventory of grants lists the catalog excerpts linked to each
premise. Under the council’s document key, `681`, each grant in the
middle column has a row with **zero excerpt links**.
The denial `!count(naturalwills,one)` has no row of its own because
it follows only by inference.

## What the blank leaves undecided

In [case 07 on the two readings of “one will”](../studies/07-wills.md),
a second reader, B, uses the same phrase as A. Can we tell whether
they disagree without a quotation from the council?

A and B share `681` to keep the evidence fixed. Their English
phrase is **AMBIGUOUS** until they say what they are counting. A counts
natural faculties, so the grant of two rules out one. B asks whether
the person who acts has one personal will.

The *Exposition* already gives B [one subject](../../sources/07-wills/case.json#L8-L15)
on the editor’s reading. But the counting rule compares numbers within
a single category, so it cannot take us from one subject to one personal
will. B’s question is **OPEN** in this fragment. With the selected clauses
and rules, [answer 66](../../agda/Sessions.agda#L868-L885) rules out derivations
of both `count(personalwills,one)` and its denial.

B keeps that reading and adds the Anglican–Oriental Orthodox agreement
of Cairo (`2014`). The [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
grants one personal will directly, so [answer 67](../../agda/Sessions.agda#L887-L908)
is **SUPPORTED**. B can now affirm one personal will without disputing
A’s count of two natural wills. Yet the catalog has neither a
transcription nor a gloss for either document. The share
of grants with an excerpt link is **0/10** for Constantinople III and
**0/8** for Cairo.

We can check what follows from the new premise. Python works forward
from the grants to find conclusions. The certificate search
works backward from a question using the same premises and rules.
[Agda checks](../../agda/README.md#what-the-check-establishes) the proofs
in the contexts emitted for it. To check the editor’s reading
we need the wording of the document that supplied the grant, in
this instance §8 at Cairo.

## The same count in two documents

On the editor’s reading, Chalcedon (`451`) and Constantinople III
both count two natures in Christ. The catalog quotes only Chalcedon.
How far does that quotation take us?

For the [Definition of Chalcedon](../../sources/05-chalcedon/case.json),
“Final confession, four adverbs”, the catalog entry
[chalcedon-natures](../../sources/catalog.json#L156-L174) transcribes
*ἐν δύο φύσεσιν*. The local gloss begins “Recognized in two natures”.
The editor maps the numeral to `count(natures,two)` and the four adverbs
to separate exclusions. This one excerpt covers **5 of 14** grants in
`451`. Even at the same registry locator, “Definition, final confession”,
`count(subjects,one)` has no excerpt link.

For Constantinople III the editor locates the count in the
[Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15).
When we ask about Christ’s two natures in each document separately,
both answers are **SUPPORTED**. In the inventory, the row for
`count(natures,two)` under `451` gives one link, to `chalcedon-natures`,
while the row under `681` gives zero. Counting the formula just once
would let Chalcedon’s Greek stand in for the missing words of
Constantinople III.

We can also have the words without a grant. At [john-word-grc](../../sources/catalog.json#L302-L314)
the catalog transcribes the final clause of John 1:1, *καὶ θεὸς ἦν ὁ λόγος*,
and glosses it as “and the Word was God”. Identifying ὁ λόγος with the
formal term `word` would require a separate reading. With `document: null`
and no grants, this transcription adds no row to the inventory.

The audit counts each direct signed grant in a `case.json` once per
document key. Across the [registry](../../casaubon/registry.py),
**32 of 114** such pairs have at least one link in the
[validated catalog](../../sources/catalog.json). That fraction tells us
how often we can put an excerpt beside the editor’s premise. It measures
neither the proportion of each work transcribed nor the share of
conclusions we can prove.

We consulted only local records. The audit never fetches the cited
editions. A zero reports a missing link in the catalog and makes
no constructive impossibility claim.

## How much does a second language add?

At Nicaea the [two catalog records](../../sources/catalog.json#L32-L63) for
[325, Profession §1](../../sources/01-nicaea/case.json) pair
[οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/) with
[non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
Both glosses say “not made”. A reader can compare the Greek
(`nicaea-son`, `grc`) with the Latin rendering (`nicaea-latin`, `la`)
and still dispute the editor’s decision to equate making with creation.
Both links to `!created(word)`, the denial that the Word was created,
depend on that decision.

The inventory gives the denial one row with two links. Across the
catalog, Greek covers 19 grants and Latin 15. Two rows occur in both
groups, `[325] !created(word)` and `[325] sameessence(word,father)`.
Counting each of those rows once gives 32 covered grants.

Suppose we keep the [Profession §1 mapping](../../sources/01-nicaea/case.json)
fixed and withdraw the Greek link to the denial of creation. Its row
would still have the Latin link. Withdrawing that link too would
lower coverage to 31/114. In both trials the mapping still grants
the denial directly, so `created(word)` remains OPPOSED.

The two links also raise a question about editions. Of the 19 edition
citations in the catalog, only the two Nicene citations share any
grants. The Greek citation also covers `!priorabsence(word)` at Closing
anathemas §2. Which excerpt belongs to which citation?

At Nicaea the language distinguishes the two excerpts for the denial
of creation. Suppose instead that two Greek copies of `nicaea-son`
have different IDs and edition labels and link only to the denial.
Swapping their labels changes which excerpt to
check under each citation, yet leaves the inventory and the lists
of shared grants unchanged.

By the [criterion for recovering a distinction](../../agda/README.md#which-distinctions-must-a-report-preserve),
identical reports must give the same answer to any question they can
settle. Here the same complete list of IDs fits both assignments of
excerpts to editions. Grouping IDs by citation
restores that information without changing the reading of “not made”.

## Which missing excerpt would help explain the most judgments?

Of the two premises behind A’s answers, which do the dialogues use
more often? The worklist ranks unlinked grants by the number of
judgments whose selected proofs use them.
First comes [Constantinople III’s grant](../../sources/07-wills/case.json#L16-L21)
of `count(naturalwills,two)`, with six judgments along two proof routes.

At [line 5](../../sources/07-wills/dialogue.txt#L5), `naturalwillsTwoExcludesOne`
uses the count to rule out one natural will. Lines 6, 15, and 17 in
that dialogue and [case 11 lines 40 and 42](../../sources/11-counterpositions/dialogue.txt#L40)
use the count directly. The objections in case 11 are hypothetical.

Cairo grants the same count. Where both documents are available in
these proofs, Constantinople III comes first and gets the credit.
Cairo appears among the [alternative witnesses](#check-for-alternative-direct-witnesses).
Neither frequency nor the presence of a quotation establishes
historical importance or verifies a translation.

## Reproduction and inventory reference

To check which council we can quote for two natures, run these
commands offline from the repository root. The two `source` results
locate the passages to which the editor assigns `count(natures,two)`.
In the first report, compare the rows for that grant under `451` and
`681` to see which gives an excerpt ID.

The catalog search for case 07 returns no excerpts. To trace the
answers about “one will” back to the grants, follow `run 07` or the
[additional trials that isolate Cairo’s contribution](../studies/07-wills.md#reproduction).
The last command checks for excerpts assigned to a document but
linked to none of its grants.

```sh
python3.12 -B -m casaubon.coverage
python3.12 -B -m casaubon.coverage --json
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon source 451 'count(natures,two)'
python3.12 -B -m casaubon source 681 'count(natures,two)'
python3.12 -B -m casaubon run 07
python3.12 -B -m casaubon.coverage --empty-grants --json
```

The inventory follows registry order. Each row gives the passage
locator, signed grant, link count, and matching IDs with languages
in catalog order. The default UTF-8 JSON report has three fields.

* `documents` gives each key, title, case folder, totals, and ordered `grants`.
  Each row has a registry `locator`, signed `grant`, `count`, and `excerpts`.
  Excerpt references give ID, language, work, and catalog locator.
* `totals` gives `covered` out of `grants`. The `zero`, `one`, and `multiple`
  bins group grants by link count overall and per document. Overall totals
  also count documents, catalog excerpts, and catalog-only excerpts.
* `catalog_only` lists excerpts with a null document. The text report
  compares their number with all catalog excerpts. An excerpt linked to a
  document but listing no grants counts only toward the excerpt total.
  `--empty-grants` (also `--e`) lists such entries in catalog order under
  `empty_grants`, currently empty.

### Compare languages and editions

To find the grants that Greek and Latin excerpts share, add
`--intersections` to the inventory or worklist. The ordinary inventory
gives the registry locator and excerpt IDs for each shared grant.
For Nicaea the last two commands show which excerpts the editor
links to the denial and how the creed answers the question whether
the Word was created.

```sh
python3.12 -B -m casaubon.coverage --intersections
python3.12 -B -m casaubon.coverage --intersections --json
python3.12 -B -m casaubon catalog --document 325 --grant '!created(word)'
python3.12 -B -m casaubon source 325 'created(word)'
```

In Python we can list the shared grants for each pair of languages
and then for each pair of edition citations.

```python
from casaubon import catalog, coverage, registry

report = coverage.intersections(registry.DOCS, catalog.load())
for axis, section in report["intersections"].items():
    for pair in section["pairs"]:
        print(axis, pair["left"], pair["right"], pair["grants"])
```

Pass a validated passage sequence and its matching registry.
Two excerpts can witness the same denial at Nicaea. Repeating it
inside `nicaea-son` would count one excerpt twice.

For callers constructing passages directly, `coverage.intersections`
rejects repeated grants within a passage and any grants with
`document=None`. Before building the inventory it raises `ValueError`
naming the first faulty passage in input order and, for a repetition,
the signed grant. An unlinked excerpt with empty grants remains
catalog-only.

The API and JSON add `intersections.languages` and `intersections.editions`.
Each has sorted `groups` keyed by language code or
[bibliography key](../bibliography/README.md), reporting `covered` out of
`totals.grants`. An edition gives the exact work, language, edition label,
and URL because labels like “The Latin Library” can span works.
Catalog-only citations remain visible with zero coverage.

Each unordered pair with shared grants appears once in key order.
Missing pairs have zero overlap. Each `grants` list follows registry
order, counting a signed grant once per document within each group.
A grant shared by three groups appears in all three pairs, so use
`totals.covered` for the union. Listing all pairs without truncation
can produce output quadratic in the number of citations sharing a
grant. The comparison neither pools premises nor computes consequences.

#### Trace a shared grant to both citations

Which Greek excerpt does the catalog link to the denial of creation?
The citation alone leaves two candidates. The option
`--edition-excerpts` includes the intersections and lists the matching
IDs under each citation for every shared grant. For `[325] !created(word)`,
the left citation has `nicaea-latin` and the right has `nicaea-son`.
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

To see which unlinked grants the dialogues use most often, add
`--worklist`. It replays the checked-in dialogues and ranks every
document–grant pair with zero links. The two `source` commands let
you check which of A’s denials the editor grants directly and which
requires the counting rule.

The text report appends the full inventory to the ranking. JSON
keeps the three inventory fields above and adds `policy` and an
ordered `worklist`. Only the worklist requires dialogue replay.

```sh
python3.12 -B -m casaubon.coverage --worklist
python3.12 -B -m casaubon.coverage --worklist --json
python3.12 -B -m casaubon source 681 opposition
python3.12 -B -m casaubon source 681 'count(naturalwills,one)'
```

#### Reproduction after an edit

A single link in either language takes a grant off the worklist.
Before adding a [catalog link](../../sources/README.md#historical-catalog),
check that the local reading and excerpt support it.
After a catalog edit, run `python3.12 -B -m casaubon check` and repeat the audit.

#### Check a score

To see how six judgments can yield just two routes, we can group
uses by the steps from conclusion to premise. This example prints
the first three grants in the ranking.

```python
from casaubon import catalog, coverage, dialogue

report = coverage.worklist(catalog.load(), dialogue.examples())
for row in report["worklist"][:3]:
    print(row["document"], row["locator"], row["grant"],
          row["judgments"], row["proof_routes"])
    for route in row["routes"]:
        print(route["root"], route["rules"], route["uses"])
```

For this calculation, supply validated catalog entries and ordered
`Session.samples` from this registry. The CLI starts each case empty
and uses every sample without a cutoff. It ranks gaps by two counts,
highest first.

1. `judgments` counts distinct one-based `sample` numbers across the row’s
   routes. Each use gives the transcript `source` (line and voices), signed
   `query`, and `verdict`. A judgment before commitment and a new clash
   on the same line count separately. BOTH checks both signs. OPEN
   contributes no path. Ambiguous readings produce no sample.
2. `proof_routes` breaks ties by counting distinct pairs of signed conclusion
   (`root`) and ordered `rules` leading back to this grant. An empty list
   means direct use. Repeated uses share one entry in `routes`.
   For the count of two, five direct uses share the empty list and
   one use goes through `naturalwillsTwoExcludesOne`. For a longer route,
   we can trace `theotokos(mary)` through `title` and then `birth` to
   `sameperson(child,word)` in
   [431, Cyril II, union and birth](../../sources/04-ephesus/dialogue.txt#L10).

Remaining ties follow registry order. An unused gap scores two zeros
and has an empty route list.

#### Can a saved OPEN judgment cite a denial?

With no documents or local commitments, a question about opposition
between the wills is OPEN. At [case 07 line 8](../../sources/07-wills/dialogue.txt#L8),
A has `681`. The [mapping of the Exposition, natural volitions and action](../../sources/07-wills/case.json)
grants `!opposition` directly, without any inference from `concord`.
The example shows why the worklist rejects OPEN if we copy it into
A’s sample. OPEN requires that neither sign follow in that context.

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

The worklist checks document keys in order and requires a canonical
signed query. It compares the saved verdict with what follows for both
signs in the full closure, which includes the grants, local commitments,
and all their consequences. With or without `include_comparisons`, the
first error raises `ValueError` and returns no report.

A comparison can still yield OPEN. It restricts one document to its
linked grants while keeping the other documents and local commitments
fixed. In this example the restriction removes the denial.

Judgments are numbered from one across the input. Here sample 1 falls
on line 2 because line 1 selects the council. For a five-field sample
the diagnostic includes the saved source label to locate the turn,
though the check cannot verify that label.

#### Check for alternative direct witnesses

Did the selected proofs ever use a premise for which Cairo scored
zero? When several documents grant the same premise, the first one
in the sample gets credit, even when a rule uses the premise. The
`alternative_witnesses` list for each of Cairo’s unscored grants shows
where another document got credit for it.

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
at line 17, shared `681` precedes B’s supplementary `2014`. Both grant
`count(naturalwills,two)`, so the Cairo row has zero selected uses and two
alternative references naming `681`. Reversing the documents in a trial
sample would credit Cairo and list the council as the alternative. The
answer would still be SUPPORTED.

By contrast, Cairo’s `count(operations,two)` has neither selected uses
nor alternative references. Only `681` is available at line 7, and no
later question with both documents uses that premise. An empty list
concerns only the selected proofs in these samples. Other rules or
documents could supply other arguments.

For each unlinked alternative, `alternative_witnesses` records the
same use fields as a selected route plus `selected_document`, the key
that got credit. Each row lists a sample at most once across both signs
and all paths, in sample order. The text report shows counts and
references only for nonempty lists. These references leave scores,
ordering, and coverage unchanged.

Like the dialogue, the worklist keeps the first occurrence of each
document key per sample. Thus `("681", "681", "2014")` gives the same
report as `("681", "2014")`. Only Cairo appears as an alternative for
the count of natural wills. Enabling comparisons gives one row for
the council followed by one for Cairo. Repeating the question counts
as a new judgment.

Since a `set` or `frozenset` can yield a different first witness on another
run, the worklist rejects either before selecting a proof. With comparisons
on or off, `ValueError` gives the sample number and saved source.

**Proof-selection bias.** Python’s forward search keeps the first proof
of each available sign. Document order, rule order, and the questions
asked can all affect rankings. Local commitments can enable rules but
receive neither document credit nor alternative references. A pooled
question uses the combined context. To compare documents independently,
ask each separately.

The [proof explorer](../provenance/README.md) shows other arguments.
The ranking alone cannot establish necessity, historical importance,
or which proof the Agda generator chose. Even when a speaker requests
a rule with `by`, the score still follows the first proof.

#### Which argument did the speaker ask to see?

When [case 06 ends](../../sources/06-one-nature/dialogue.txt#L15),
A asks whether Mary is *Theotokos*, Mother of God. The
[mapping of Constantinople II (`553`)](../../sources/06-one-nature/case.json)
grants the title directly in Anathema 6. But suppose A wants to
know how the title follows from the identity of the child Mary bore.

On the editor’s reading, Mary bore the Word in his humanity
(Anathemas 2–3), and the Word is divine (Anathema 10). The
[rule `title`](../../casaubon/corpus.py#L76-L77) lets us call Mary Mother
of God because the person she bore is divine. We would need to check
both premises against the wording. We consulted only the local mapping,
so whether the council made that argument remains open.

In two trials we give A the same document and vary only the second
line. A asks about the title in one trial and requests the rule
`title` in the other. Since the grants and the claim are the same,
the [uniqueness theorem for verdicts](../../agda/StatusLaws.agda#L13)
requires any certificates to agree on the verdict while allowing
different proofs. Here even the saved judgments coincide. Both record
**SUPPORTED** for the title on line 2. To recover A’s choice, the
example keeps the move alongside the judgment.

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
beginning with the requested rule, and the same `uses` fields as a selected
route. Here both uses point to sample 1, `trial line 2, A`.

A request leaves no extra route when the requested rule already
supplies the first proof, as with `use 431` and `A by title`. The
ordinary routes then suffice. A blocked request has no judgment.

`history_worklist` reads all supplied moves once and numbers judgments
across moves. A request fixes the rule only for the conclusion.
The interpreter uses the first proof of each premise, and the audit
records only unlinked grants from the first documents that supply
them. An empty list of requested routes can therefore coexist with
other possible arguments. The extra routes leave alternative witnesses,
scores, and ordering intact.
