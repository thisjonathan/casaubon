<a id="audit-transcription-coverage"></a>

# How much evidence is there for an editorial mapping?

If Christ’s human will follows the divine will, can the two ever be
opposed? The [local account of the *Exposition of faith*](../../sources/07-wills/README.md#L5-L14)
of Constantinople III says that the wills agree and remain distinct.
A reader might accept that the wills agree and still doubt that
agreement excludes opposition. How much of the argument about Christ’s
wills depends on that last step? We can follow two answers back to
the premises they use, then ask which of those premises we can check
against a quotation. The same question arises when two councils agree
on a count or two languages give us versions of a single clause.

The catalog quotes none of the council’s words. Our starting point is
the editor’s [mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21).
Casaubon calls each claim the editor takes directly from a passage a
*grant*. Here the editor records agreement (`concord`) and the denial
of opposition (`!opposition`) as separate grants. A third grant counts
exactly two natural wills.

In the [dialogue](../../sources/07-wills/dialogue.txt#L2-L14), the reader
A receives the verdict **OPPOSED** for both questions below. The proof
of each answer, called a certificate, lets us distinguish the denial
we might dispute from one we can derive by counting.

| A’s question about Constantinople III (`681`) | Direct grant | How the certificate answers |
| --- | --- | --- |
| Do the wills oppose each other? | `!opposition` | [Answer 64](../../agda/Sessions.agda#L848-L856) takes the denial directly from the document. |
| Is there one natural will? | `count(naturalwills,two)` | [Answer 61](../../agda/Sessions.agda#L806-L821) derives the denial by excluding a rival exact count. |

Only the first answer depends on the editor’s decision to exclude
opposition. For the second, the [counting rule](../../casaubon/corpus.py#L94-L101)
rules out rival exact counts of the same thing. Once we accept exactly
two natural wills, we can exclude exactly one even if we suspend
judgment about how the two wills act.

That difference tells us where to look for a quotation. The inventory
lists the two grants in the middle column under the council’s document
key, `681`. Both rows show **zero excerpt links**. To check the first
denial against the council’s words we would need the passage about how
the wills act. For the second we would look for the words that warrant
the count of two. The denial `!count(naturalwills,one)` has no row of
its own. The editor grants the count of two and leaves the denial
to the counting rule.

In both answers the exclamation mark records a signed denial. Proving
the denial settles only part of what **OPPOSED** means. Conflicting
evidence can support both sides, so each certificate must also show that
any derivation of the affirmation from these grants would lead to a
contradiction. This second step is constructive negation of derivability.

## What the blank leaves undecided

Even if we accept the count of two natural wills, we still need to
know what a reader means by “one will”.
In [case 07](../studies/07-wills.md), the phrase belongs to the trial
readers’ English vocabulary. The question begins **AMBIGUOUS** because
the readers have yet to say what they are counting. A and B deliberately
share `681` so that only the reading varies. A counts natural faculties,
so the grant of two rules out one. B asks whether the one person who
acts has one personal will.

Why doesn’t the [one subject](../../sources/07-wills/case.json#L8-L15)
of the *Exposition* settle B’s question? To infer one personal will
from one subject we would need a rule connecting the two counts.
The registered rule compares numbers only within a single category.
With the selected clauses and rules, [answer 66](../../agda/Sessions.agda#L868-L885)
rules out derivations of both the affirmation and the denial of
`count(personalwills,one)`. B’s question is **OPEN** in this fragment.

B keeps that reading and adds the Anglican–Oriental Orthodox agreement
of Cairo (`2014`). The [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
grants one personal will directly, so [answer 67](../../agda/Sessions.agda#L887-L908)
is **SUPPORTED**. Adding Cairo changes what B can prove while leaving
the gaps in the catalog untouched. Neither document has a transcription
or gloss there. The inventory shows how many of each document’s grants
have an excerpt link, **0/10** for Constantinople III and **0/8** for Cairo.

Python works forward from the grants to find conclusions. The certificate
search works backward from a question using the same premises and rules.
[Agda checks](../../agda/README.md#what-the-check-establishes) the proofs
in the contexts emitted for it. To check how the editor read the words,
we need the wording of the particular document that supplied the grant.

## The same count in two documents

Consider a count we can check against the Greek. In the
[Definition of Chalcedon](../../sources/05-chalcedon/case.json),
“Final confession, four adverbs”, the catalog entry
[chalcedon-natures](../../sources/catalog.json#L156-L174) transcribes
*ἐν δύο φύσεσιν*. The local gloss begins “Recognized in two natures”.
The editor maps the numeral to `count(natures,two)` and the four adverbs
to separate exclusions. This one excerpt covers **5 of 14** grants in
`451`. Even at the same registry locator, “Definition, final confession”,
`count(subjects,one)` has no excerpt link.

Constantinople III grants the same count of natures in the
[Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15).
Asked separately whether Christ has two natures, each council answers
**SUPPORTED** on the editor’s reading. In the inventory, the row for
`count(natures,two)` under `451` gives one link, to `chalcedon-natures`,
while the row under `681` gives zero. Counting the formula just once
would let Chalcedon’s Greek stand in for the missing words of
Constantinople III.

We can also have the words without a grant. At [john-word-grc](../../sources/catalog.json#L302-L314)
the catalog transcribes the final clause of John 1:1, *καὶ θεὸς ἦν ὁ λόγος*,
and glosses it as “and the Word was God”. Identifying ὁ λόγος with the
formal term `word` would require a separate reading. With `document: null`
and no grants, this transcription adds no row to the inventory.

The audit therefore counts each direct signed grant in a `case.json`
once per document key. Across the [registry](../../casaubon/registry.py),
**32 of 114** such pairs have at least one link in the
[validated catalog](../../sources/catalog.json). That fraction tells us
how often we can put an excerpt beside the editor’s premise. It measures
neither the proportion of each work transcribed nor the share of
conclusions we can prove.

## How much does a second language add?

The [two catalog records](../../sources/catalog.json#L32-L63) for
[325, Profession §1](../../sources/01-nicaea/case.json) pair
[οὐ ποιηθέντα](https://www.fourthcentury.com/urkunde-24/) with
[non factum](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm).
Both glosses say “not made”. A reader can compare the Greek
(`nicaea-son`, `grc`) with the Latin rendering (`nicaea-latin`, `la`)
and still dispute the editor’s decision to equate making with creation.
Both links to `!created(word)` depend on that decision.

The inventory gives the denial one row with two links. Across the
catalog, Greek covers 19 grants and Latin 15. Two rows occur in both
groups, `[325] !created(word)` and `[325] sameessence(word,father)`.
Counting each of those rows once gives 32 covered grants. Of the 19
edition citations, only the two Nicene citations share any grants.
The Greek citation also covers `!priorabsence(word)` at Closing
anathemas §2.

Suppose we keep the [Profession §1 mapping](../../sources/01-nicaea/case.json)
fixed and withdraw the Greek link to the denial of creation. Its row
would show one link, since the Latin would still cover it. Withdrawing
the Latin link as well would lower coverage to 31/114. In both trials
the mapping still grants the denial directly, so `created(word)`
remains OPPOSED.
The audit itself makes no constructive impossibility claim. We consulted
only local records. The audit never fetches the cited editions.

Language identifies the two excerpts here. Suppose instead that two
Greek copies of `nicaea-son` have different IDs and edition labels and
link only to the denial. Swapping their labels changes which excerpt
to check under each citation, yet leaves the inventory and intersections
identical.

By the [criterion for recovering a distinction](../../agda/README.md#which-distinctions-must-a-report-preserve),
identical reports must give the same answer to any question they can
settle. Even a complete list of IDs for the denial therefore fails to
tell us which edition supplied which excerpt. Grouping IDs by citation
restores that information without changing the reading of “not made”.

## Which missing excerpt would help explain the most judgments?

The worklist ranks unquoted premises by how often the dialogues use
them. First comes [Constantinople III’s grant](../../sources/07-wills/case.json#L16-L21)
of `count(naturalwills,two)`, with six judgments along two proof routes.

At [line 5](../../sources/07-wills/dialogue.txt#L5), `naturalwillsTwoExcludesOne`
uses the count to rule out one natural will. Lines 6, 15, and 17 in
that dialogue and [case 11 lines 40 and 42](../../sources/11-counterpositions/dialogue.txt#L40)
use the count directly. The objections in case 11 are hypothetical.

The ranking depends on the speakers’ questions and the proof the
interpreter keeps. Cairo grants the very same count but receives no
credit for it, as the [alternative witnesses](#check-for-alternative-direct-witnesses)
show. Neither frequency nor the presence of a quotation establishes
historical importance or verifies a translation.

## Reproduction and inventory reference

The commands run offline from the repository root. Compare the
`count(natures,two)` rows under `451` and `681` in the first report
with the two `source` results. Both results give **SUPPORTED** and name
different passages. Only the `451` row gives an excerpt ID. The catalog
search for case 07 returns no excerpts.

The `run 07` command follows the readers as they change the meaning of
“one will” and then the evidence available to B. The
[replay with additional trials](../studies/07-wills.md#reproduction)
isolates what changes when B adds Cairo.

```sh
python3.12 -B -m casaubon.coverage
python3.12 -B -m casaubon.coverage --json
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon source 451 'count(natures,two)'
python3.12 -B -m casaubon source 681 'count(natures,two)'
python3.12 -B -m casaubon run 07
python3.12 -B -m casaubon.coverage --empty-grants --json
```

In registry order, each row gives the passage locator, signed grant,
link count, and matching IDs with languages in catalog order. The default
UTF-8 JSON report has three fields.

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

Pass a validated passage sequence and its matching registry. Two IDs
can witness the same denial at Nicaea. Listing it twice inside
`nicaea-son` would invent a second witness. For callers constructing
passages directly, `coverage.intersections` rejects repeated grants
within a passage and any grants with `document=None`. Before building
the inventory it raises `ValueError` naming the first faulty passage
in input order and, for a repetition, the signed grant. An unlinked
excerpt with empty grants remains catalog-only.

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
`totals.covered` for the union. Enumerating every pair without truncation
can produce output quadratic in the number of citations sharing a grant.
The comparison neither pools premises nor computes consequences.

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

Supply validated catalog entries and ordered `Session.samples` from this
registry. The CLI starts each case empty and uses every sample without
a cutoff. It ranks gaps by the following counts, highest first.

1. `judgments` counts distinct one-based `sample` numbers across the row’s
   routes. Each use gives the transcript `source` (line and voices), signed
   `query`, and `verdict`. A judgment before commitment and a new clash
   on the same line count separately. BOTH checks both signs. OPEN
   contributes no path. Ambiguous readings produce no sample.
2. `proof_routes` breaks ties by counting distinct pairs of signed conclusion
   (`root`) and ordered `rules` leading back to this grant. An empty list
   means direct use. Repeated uses share one entry in `routes`. For example,
   tracing `theotokos(mary)` through `title` then `birth` leads to
   `sameperson(child,word)` in
   [431, Cyril II, union and birth](../../sources/04-ephesus/dialogue.txt#L10).

Remaining ties follow registry order. An unused gap scores two zeros
and has an empty route list.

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

The worklist checks document keys in order and requires a canonical
signed query. It compares the saved verdict with what follows for both
signs in the full closure, which includes the grants, local commitments,
and all their consequences. With or without `include_comparisons`, the
first error raises `ValueError` and returns no report. A comparison can
still yield OPEN when it restricts one document to its linked grants.

Judgments are numbered from one across the input. Here sample 1 falls
on line 2 because line 1 selects the council. For a five-field sample
the diagnostic includes the saved source label to locate the turn,
though the check cannot verify that label.

#### Check for alternative direct witnesses

When several documents grant the same premise in a selected proof,
the first one in the sample gets credit. Each other unlinked grant’s
`alternative_witnesses` lists the same use fields plus `selected_document`,
the key that got credit. This applies even when a rule uses the premise.
Each row lists a sample at most once across both signs and all paths,
in sample order. The text report shows counts and references only for
nonempty lists. These references leave scores, ordering, and coverage unchanged.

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

By contrast, Cairo’s `count(operations,two)` has neither selected uses
nor alternative references. Only `681` is available at line 7, and no
later question with both documents uses that premise. An empty list
concerns only the selected proofs in these samples. Other rules or
documents could supply other arguments.

Like the dialogue, the worklist keeps the first occurrence of each
document key per sample. Thus `("681", "681", "2014")` gives the same
report as `("681", "2014")`. Only Cairo appears as an alternative for
the natural count. Enabling comparisons gives one row for the council
followed by one for Cairo. Repeating the question counts as a new judgment.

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
grants the title directly in Anathema 6. Suppose A asks how it follows
from the identity of the child Mary bore. The [rule `title`](../../casaubon/corpus.py#L76-L77)
combines the Word’s human birth (Anathemas 2–3) with his divinity
(Anathema 10). Both premises now need checking against the wording,
though neither earns a point in this trial. Only the local mapping
was consulted, so whether the council made that argument remains open.

The [uniqueness theorem for verdicts](../../agda/StatusLaws.agda#L13)
requires certificates for the same grants and question to agree on the
verdict while allowing different proofs. Here even the saved judgments
coincide. Both trials ask about the title on line 2 and receive
**SUPPORTED**. To recover the speaker’s choice, the example keeps the
move alongside the judgment.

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

`history_worklist` consumes all supplied history moves once, numbering
judgments across moves. A blocked request has no judgment. When the
requested rule already supplies the first proof, as with `use 431` and
`A by title`, the ordinary routes suffice. Only the requested conclusion
uses a specified rule. Its premises follow their first proofs, and only
unlinked grants of the first supplying documents appear in the audit.
An empty list can therefore coexist with other possible arguments.
The extra routes leave alternative witnesses, scores, and ordering intact.
