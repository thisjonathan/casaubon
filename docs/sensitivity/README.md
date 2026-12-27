# What depends on one rule or a pair of rules?

In the account of Christ’s willing at Constantinople III, the human
will follows the divine. A reader might take their agreement to mean
there is only one natural will, or take their distinction to imply
that they oppose each other. In the
[wills dialogue](../../sources/07-wills/dialogue.txt#L2-L9) A puts
both claims to the same passage. Both receive the answer OPPOSED.
Only the first answer depends on how we reason from an exact count.

The [local account of the *Exposition of faith*](../../sources/07-wills/README.md)
distinguishes two natural wills and describes their agreement. For
the passage on natural volitions and action, the
[editorial mapping for `681`](../../sources/07-wills/case.json#L16-L21)
records the count of two and the denial of opposition (`!opposition`)
as premises. To exclude **exactly one** natural will, Casaubon takes
a further step. The [rule](../../casaubon/corpus.py#L94-L101)
`naturalwillsTwoExcludesOne` makes two and one incompatible when
both count natural faculties.

| Question about `681` alone | With all rules | Without that step |
| --- | --- | --- |
| `count(naturalwills,one)` | OPPOSED | OPEN |
| `count(naturalwills,two)` | SUPPORTED | SUPPORTED |
| `opposition` | OPPOSED | OPPOSED |

The council still counts two, and the human will still follows the
divine. What disappears is the argument against a count of one.
OPEN means that neither the claim nor its denial follows in this
fragment with the remaining rules. No argument for one has appeared.

There is another way to get OPEN in the same dialogue. Before either
speaker chooses a reading, “one will” is AMBIGUOUS. Where A counts
natural faculties, B keeps the same council passage and all the rules but
asks about the will of the acting subject. The selected clauses supply
no personal count. When B adds [Cairo §8](../studies/07-wills.md)
(`2014`), one personal will becomes SUPPORTED alongside two natural
wills. The apparent disagreement between the documents thus turns on
**what is counted**, even though the answer to A’s question about
natural faculties depends on a single rule.

## What survives either omission but disappears under both?

A reader of Leo’s Letter 28 to Flavian can lose an argument for
suffering without losing the attribution of crucifixion. In V, opening
paragraph, the local Latin [leo-cross](../../sources/catalog.json#L142-L154)
has *crucifixus dicitur*, “is said to have been crucified” in the
catalog gloss. The [reading of Leo28](../../sources/04-ephesus/README.md#god-suffered)
identifies the Son with the Word and takes the contrast with divinity
to specify the human respect. That gives `crucified(word,human)`.
The rule `cross` then yields `suffered(word,human)`.

Withholding `cross` leaves suffering OPEN for Leo alone. Reading
*dicitur* as mere report could give the same answer even with the
rule in place, since that reading withholds the crucifixion premise
itself. Conversely, taking the reference to suffering in Leo’s
contrast as a direct assertion would keep suffering SUPPORTED even
without `cross`. The difference becomes visible when we compare two
passages of Cyril.

In [Cyril’s second letter](../../sources/04-ephesus/case.json#L7-L19)
(`431`), “union and birth” identifies Mary’s child with the Word,
and “suffering” attributes suffering to the child in his humanity.
The rule `passion` carries the predicate from child to Word without
changing the respect. In the [twelfth anathema](../../sources/catalog.json#L126-L140)
(`Cyril12`), *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* both qualify
the Word in the required confession. The catalog gloss gives
“having suffered in flesh and been crucified in flesh.” Reading
“flesh” as the human respect gives both claims directly.

Pooling Leo28 and 431 preserves all 15 signed conclusions when either
rule is withheld alone. Without `cross`, Cyril’s identification does
the work. Without `passion`, Leo’s crucifixion premise suffices.
With both rules withheld, 14 conclusions remain. Only the Word’s
human suffering moves from SUPPORTED to OPEN. Adding Cyril12 preserves
all 15 even then, because the anathema supplies the conclusion itself.

### When can readers agree without sharing an argument?

The [argument from minimal supports](../research/minimal-rule-set.md#how-far-does-the-example-generalize)
explains the paired loss. Collecting all such losses lets us compare two
records of the same passage under **every** choice of rules. Suppose
an editor keeps the crucifixion in XII but leaves suffering to be
inferred. Pooled with the second letter, this shorter record supplies
exactly the same premises as Leo28 pooled with 431. The coincidence
concerns the signed grants alone. Leo’s attribution and Cyril’s demand
for confession remain distinct acts.

Two readers now receive that same pool. One withholds `cross`, the
other `passion`. Each can affirm that the Word suffered in his
humanity, yet the rules they both accept leave the event OPEN. With
both participles recorded directly, they can cite XII together.
Neither the full set of conclusions nor either reader’s separate
verdict reveals what the shorter record costs them. The trial varies
how much of the confession the editor records. It assigns no refusal
of an inference to either author.

For a signed conclusion present at baseline, a **minimal rule cut**
is an inclusion-minimal set of withdrawals that loses it. Fix the
grants and choose which rule labels may be withdrawn. Each
[minimal ground](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
specifies grants and permissions. Since all its grants remain available,
only its permissions can be lost. A proof survives exactly when some
ground uses none of the withdrawn rules. Indeed, any surviving proof uses a
finite set of inputs containing a minimal ground, and that ground
alone suffices for the converse.

Thus a cut must meet every permission set, and each member of a
minimal cut must be the **only** member meeting some set. Otherwise
that withdrawal could be undone without restoring a proof. Conversely,
those witnesses restore a proof whenever any one member is returned.
For the shorter record the two permission sets are `{cross}` and
`{passion}`, so both labels must go. For Mary’s title in the same
pool, [Cyril’s account of birth](../../sources/04-ephesus/README.md)
requires `birth` followed by `title`. The single set `{birth, title}`
gives two singleton cuts. Counting two rules in each argument would
miss the difference between alternatives and successive steps.

Two records therefore give the same answer to a signed question
under every withdrawal exactly when they agree at baseline and, for
a present sign, have identical minimal cuts. Every losing withdrawal
contains a minimal one by finiteness, and every superset still loses
the sign. Conversely, the complete answers determine the minimal
losing sets. This assumes independently selectable labels. If an
editor allows only bundled changes, a distinguishing withdrawal may
be unavailable. A four-way verdict needs the test on both signs.

In the case of suffering the two arguments can stand together. Does
the same test work when their premises conflict?

## What changes under a collective reading of the Quicumque?

In the Spirit clause following *Filius a Patre solo*, the local Latin
[quicumque-spirit](../../sources/catalog.json#L222-L237) reads
*a Patre et Filio*, “from Father and Son” in the catalog gloss.
The [Quicumque mapping](../../sources/13-procession/case.json#L13-L21)
takes the complements distributively. It grants procession from each
person directly. With those grants in place, no withdrawal of rules
could tell us how much depends on deriving either relation from a
joint origin.

The [collective reading](../studies/13-procession.md#does-the-quicumque-rule-out-the-father-as-sole-origin)
therefore starts a separate trial with just two local premises,
joint origin and the denial of creation. On that hypothesis the rule
`jointnotsole` excludes the Father as sole origin. Withholding it
leaves both premises intact and loses only `!soleorigin(spirit,father)`.
Sole origin moves from OPPOSED to OPEN in this fragment.

Suppose we now grant sole origin as well. Both signs of sole origin
hold at baseline, yet either account supplies a reason for procession
from the Father. Only the joint withdrawal of `jointfather` and
`solefather` loses `proceeds(spirit,father)`, the sole loss in that
trial. The conflicting premise belongs to the experiment. The creed
has acquired no new assertion.

## Finding cuts for one sign

The [focused check](../../tests/test_grounds_rule_interaction.py)
compares the result with direct closure under all sixteen withdrawals
from `cross`, `passion`, `birth` and `title`. The example below allows
every registered rule to be withdrawn.

```sh
python3.12 -B - <<'PY'
from casaubon.corpus import DOCS, RULES
from casaubon.sensitivity import minimal_rule_cuts

event = "suffered(word,human)"
full = set(DOCS["431"].claims) | set(DOCS["Cyril12"].claims)
short = full - {event}
assert minimal_rule_cuts(grants=short, rules=RULES, claim=event) == {
    frozenset({"cross", "passion"})}
assert minimal_rule_cuts(grants=full, rules=RULES, claim=event) == frozenset()
assert minimal_rule_cuts(grants=short, rules=RULES, claim="!" + event) is None
PY
```

`grants` contains canonical signed premises, before closure. An absent
sign returns `None`. A present sign with an empty family of cuts
survives every allowed withdrawal, whether through a direct grant or
through rules outside the selection. Otherwise the result is a frozen
set of frozen sets of labels. The calculation builds minimal grounds
and then minimal sets meeting them, adding one permission from each
ground in turn. It is exact, with no trial budget or truncation.
Although minimal grounds can require exponential time and space, the
[present registry](../research/minimal-rule-set.md#why-the-search-stops)
has at most two labels upstream of any sign, including its final rules.
So the singleton losses and `joint_only` pairs together exhaust the
minimal cuts here when both reports run to completion. The reports
also retain document origins and show changes to proofs that survive.

## Reading the JSON-ready report

The examples run offline from the repository root. The first holds
the council passage fixed and reports the change under the signed
denial. Both verdicts answer the positive question.

```sh
python3.12 -B - <<'PY'
from casaubon.sensitivity import analyze

rule = "naturalwillsTwoExcludesOne"
report = analyze(docs=["681"], rules=[rule], max_checks=1)
trial = report["trials"][rule]
assert trial["lost"] == ["!count(naturalwills,one)"]
print(trial["changes"][trial["lost"][0]])
PY
```

### Why does the same loss leave one natural will SUPPORTED?

In [case 11](../../sources/11-counterpositions/dialogue.txt#L38-L41),
`Third` adopts `681` and the constructed speaker `Monothelite` affirms
one natural will. Their pooled question concerns **two** natural
wills. The council supplies two directly, while the speaker’s one
excludes two by `naturalwillsOneExcludesTwo`. That conflict survives
when we withhold the inference in the opposite direction.

Asking about **one** natural will in the same pool shows what changes.
The speaker alone already has SUPPORTED. Pooling adds the council’s
grounds for denying one, giving BOTH. Withholding the step from two
to the denial of one loses exactly the same sign as in the council
example above, but now the speaker’s affirmation remains.

```sh
python3.12 -B - <<'PY'
from casaubon.dialogue import status
from casaubon.sensitivity import analyze

one = "count(naturalwills,one)"
two = "count(naturalwills,two)"
rule = "naturalwillsTwoExcludesOne"
local = {one: "Monothelite, turn 38"}
pool = analyze(docs=["681"], local=local, rules=[rule], max_checks=1)
trial = pool["trials"][rule]
assert trial["lost"] == ["!" + one]
change = trial["changes"]["!" + one]
assert (change["before"], change["after"]) == ("both", "supported")
surviving = pool["baseline"].keys() - set(trial["lost"])
assert status(surviving, two) == "both"
PY
```

Neither direct count needs a rule. With these grants fixed, no
single registered omission can remove both signs of either count.
Even withdrawing both directions of exclusion would leave the two
affirmations in the pool. SUPPORTED here tells us what the pool
can establish under the remaining rules. It implies no agreement
between the speakers.

### Single and paired withdrawals

The inputs for Leo and Cyril are the local transcription at
[sources/catalog.json#142](../../sources/catalog.json#L142) and the
grants in [sources/04-ephesus/case.json](../../sources/04-ephesus/case.json).
Each call pools its document keys. The calls with one key isolate the
individual witnesses.

```sh
python3.12 -B - <<'PY'
from casaubon.sensitivity import analyze

q = "suffered(word,human)"
for docs in [["Leo28"], ["Leo28", "431"], ["Cyril12"]]:
    report = analyze(docs=docs, rules=["cross", "passion"], max_checks=2)
    assert not report["truncated"]
    trial = report["trials"]["cross"]
    change = trial["changes"][q]
    print(docs, change["before"], change["after"], trial["lost"])
    print(change["remaining"])
PY
```

The paired trial distinguishes a loss that requires both omissions
(`joint_only`) from one already caused by either alone. With Cyril12,
the surviving direct step points to “Twelve Anathemas, 12”.

```sh
python3.12 -B - <<'PY'
from casaubon.sensitivity import analyze, analyze_pairs

q = "suffered(word,human)"
rules = ["cross", "passion"]
for docs in [["Leo28", "431"], ["Leo28", "431", "Cyril12"]]:
    singles = analyze(docs=docs, rules=rules, max_checks=2)
    assert all(t["changes"][q]["after"] == "supported"
               for t in singles["trials"].values())
    report = analyze_pairs(docs=docs, rules=rules, max_checks=1)
    assert report["checked"] == 1 and not report["truncated"]
    trial, = report["trials"]
    change = trial["changes"][q]
    print(docs, trial["pair"], trial["joint_only"], change["before"], change["after"])
    print(change["remaining"])
PY
```

### A change of premises

Here `docs=[]` keeps the registered distributive reading out of both
trials. The second adds the conflicting premise to the first.

```sh
python3.12 -B - <<'PY'
from casaubon.sensitivity import analyze, analyze_pairs

local = {"!created(spirit)": "trial denial",
         "jointorigin(spirit,father,word)": "collective reading"}
sole = "soleorigin(spirit,father)"
report = analyze(docs=[], local=local, rules=["jointnotsole"], max_checks=1)
trial = report["trials"]["jointnotsole"]
change = trial["changes"]["!" + sole]
print(change["before"], change["after"], trial["lost"])

extra = {**local, sole: "extra hypothesis"}
rules = ["jointfather", "solefather"]
q = "proceeds(spirit,father)"
singles = analyze(docs=[], local=extra, rules=rules, max_checks=2)
print([t["changes"][q]["after"] for t in singles["trials"].values()])
pairs = analyze_pairs(docs=[], local=extra, rules=rules, max_checks=1)
assert pairs["checked"] == 1 and not pairs["truncated"]
print(pairs["trials"][0]["joint_only"])
PY
```

For either function, `local` maps canonical signed literals to origin
strings. A `{"local": ...}` step records a hypothesis. If a document
also grants that literal, both origins survive in the pool. Omitting
`local` or passing `None` selects documents alone.
The [study of retractions](../retractions/README.md) explores withdrawing grants.

### Recovering from a selection error

The key for Cyril’s second letter looks like a number. Both `analyze`
and `analyze_pairs` expect a finite iterable of keys, so even a single
letter needs a selection such as `["431"]`. After checking the budget,
the functions validate documents before rules. Fixing the document
selection below reveals a second error because rule labels are case
sensitive.

```sh
python3.12 -B - <<'PY'
from casaubon.sensitivity import analyze, analyze_pairs

for api in (analyze, analyze_pairs):
    for selection in (dict(docs=431, rules=["Cross"]),
                      dict(docs=["431"], rules=["Cross"])):
        try:
            api(**selection, max_checks=0)
        except ValueError as error:
            print(error)
    report = api(docs=["431"], rules=["cross"], max_checks=0)
    print(report["documents"], report["rules"], report["checked"])
PY
```

Each function reports `Give a collection of document keys.` and then
`Unknown rule 'Cross'.` before returning a baseline with zero trials.
Passing `rules=None` with valid documents gives `Give a collection of rule keys.`
Both collection diagnostics are `ValueError` exceptions. They apply to
bare strings and to selections for which `iter()` raises `TypeError`.
Once iteration begins, exceptions raised while fetching keys propagate
unchanged.

### Limits and proof steps

* **Selection.** Both functions validate, deduplicate and sort finite
  collections of exact document keys and rule labels. Passing
  `rules=casaubon.corpus.RULES` selects every rule for trial. Unknown
  keys, invalid local mappings, literals or origin strings raise
  `ValueError` even at `max_checks=0`, which returns the baseline
  without trials.
* **Budget.** The nonnegative integer `max_checks` bounds trials only.
  In `analyze`, `trials` maps labels to results. In `analyze_pairs` it
  lists results with a two-label `pair`. For `n` distinct labels there
  are `n * (n - 1) // 2` pairs, none below two labels. Each omission
  or pair costs one check even if inactive. Both reports cover the
  first `checked` trials in lexical order. A true `truncated` leaves
  the suffix untested.
* **Evidence.** The full [provenance graph](../provenance/README.md)
  for both signs forms the `baseline`. Deletion can only remove proofs,
  so each trial scans the acyclic graph once, premises first, without
  expanding trees. A rule is necessary when every proof needs it at
  the last step or through a premise. This baseline test supplies
  `joint_only` without running extra single trials.
* **Losses.** The `lost` list contains signs with no surviving proof.
  The `changes` mapping includes every sign that lost any proof, even
  if its verdict stayed fixed. Empty `changes` means no effect.
  Each entry gives `before` and `after` for the unsigned atom,
  `removed` for disabled last rules and `remaining` for surviving
  steps. These shared steps are read-only for callers. A premise’s
  surviving steps come from its change if present, otherwise from
  the baseline, back to a document locator or local origin.

For example, with 431 and 1994, withholding `birth` leaves the direct
grant of the Word’s human birth from 1994. The Marian title retains
its last steps but loses a proof through birth. Its `removed` list is
empty even though the title appears in `changes`.

A signed denial is evidence against a claim. A constructive proof
that a derivation is impossible is a separate obligation. The
interpreter and backward certificate search share the registered
premises and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
These hypothetical calculations neither alter dialogue moves nor
emit certificates.

### Sources consulted

The comparisons use the local notes, catalog and mappings. External
references for [Constantinople III](https://www.papalencyclicals.net/councils/ecum06.htm),
[Cairo §8](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5),
[Leo’s Latin](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
[the linked translation](https://www.newadvent.org/fathers/3604028.htm),
[431 and Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm),
[the Greek anathemas](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
and [the Latin Quicumque](https://sourcebooks.fordham.edu/source/quicumque.asp)
were not consulted.
