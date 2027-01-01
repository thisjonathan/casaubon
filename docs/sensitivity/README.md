# What depends on one rule or a pair of rules?

In the [local account of the *Exposition of faith*](../../sources/07-wills/README.md)
at Constantinople III, Christ’s human will follows his divine will.
A reader might take their agreement to imply a single natural will, or their
distinction to imply opposition. In the
[wills dialogue](../../sources/07-wills/dialogue.txt#L2-L9) A tests both
claims. Both receive the answer OPPOSED, but only the first denial
requires an inference.

The [editorial mapping for `681`](../../sources/07-wills/case.json#L16-L21)
records two natural wills and a denial of opposition (`!opposition`)
from the passage on natural volitions and action. Casaubon calls
these starting claims **grants**. To exclude exactly one natural
will we also need the [rule](../../casaubon/corpus.py#L94-L101)
`naturalwillsTwoExcludesOne`. An exact count of two excludes one
when both counts concern the same natural faculties.

| Question about `681` alone | With all rules | Without that step |
| --- | --- | --- |
| `count(naturalwills,one)` | OPPOSED | OPEN |
| `count(naturalwills,two)` | SUPPORTED | SUPPORTED |
| `opposition` | OPPOSED | OPPOSED |

Without that rule we can still cite the council for two wills that
agree. Only the denial of one disappears. OPEN means neither claim
nor denial follows in this fragment under the remaining rules.

B reaches OPEN with **all** the rules. The speakers share the council
passage so we can see the effect of changing **what they count**.
Initially “one will” is AMBIGUOUS. Where A counts natural faculties,
B asks about the will of the person who acts. The selected clauses
give no personal count. When B adds [Cairo §8](../studies/07-wills.md)
(`2014`), one personal will becomes SUPPORTED. Cairo also affirms
the council’s count of two natural wills.

## What survives either omission but disappears under both?

Can we cite Leo’s Letter 28 to Flavian for the claim that the Word
suffered in his humanity? In the opening paragraph of section V,
the local Latin excerpt
[leo-cross](../../sources/catalog.json#L142-L154) has *crucifixus dicitur*,
“is said to have been crucified” in the catalog gloss. The
[reading of Leo28](../../sources/04-ephesus/README.md#god-suffered)
takes Leo to attribute crucifixion to the Son. We identify the Son
with the Word and use Leo’s contrast with divinity to locate the
crucifixion in his humanity. That gives us one grant,
`crucified(word,human)`. From it the rule `cross` yields
`suffered(word,human)`.

Two readers could leave suffering OPEN for Leo alone. We can tell
their reasons apart by asking whether they can still cite Leo for
the crucifixion. A reader who **omits the rule** can do so but
declines to infer suffering from it. A reader who takes *dicitur*
as mere report **withdraws the grant**. This reader accepts the
inference but lacks the premise to use it. The
[study of retractions](../retractions/README.md) follows that second
choice.

What if Leo’s reference to suffering in the contrast itself counts
as a direct assertion? On that reading, suffering remains SUPPORTED
even without `cross`. We can see the difference between a second
argument and a direct assertion by keeping Leo’s single grant and
bringing in two works of Cyril.

In [Cyril’s second letter](../../sources/04-ephesus/case.json#L7-L19)
(`431`), “union and birth” identifies Mary’s child with the Word,
and “suffering” attributes suffering to the child in his humanity.
The rule `passion` lets us change the name of the sufferer from
child to Word while keeping the human qualification.

In the [twelfth anathema](../../sources/catalog.json#L126-L140)
(`Cyril12`), both *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* qualify
the Word in the required confession. The catalog gloss gives
“having suffered in flesh and been crucified in flesh.” Taking
“flesh” to mean his humanity gives us both claims directly.

Pooling the grants of Leo28 and 431 gives us two independent arguments
for the Word’s human suffering. Omitting either `cross` or `passion`
preserves all 15 signed conclusions (affirmations and denials counted
separately). With both rules omitted, 14 remain. Only the
Word’s human suffering moves from SUPPORTED to OPEN. Adding Cyril12
preserves all 15 even then, because we can quote the confession itself.

### When can readers agree without sharing an argument?

Suppose an editor records only the crucifixion in XII. Pooled with
the second letter, this gives exactly the grants of Leo28 with 431,
though Leo’s attribution and Cyril’s demand for confession remain
distinct acts.

Two readers of this pool can each affirm that the Word
suffered in his humanity. One withholds `cross` and argues from the
child’s identity. The other withholds `passion` and argues from
crucifixion. With only the rules they share, the question is OPEN.
Restore the first participle and they can cite XII together. Neither
the full list of conclusions nor either reader’s verdict reveals
that loss of a common argument. The reservations about the rules
belong to our readers alone.

The [argument from minimal supports](../research/minimal-rule-set.md#how-far-does-the-example-generalize)
explains the difference. Fix the grants and choose which rules may
be omitted. A **minimal rule cut** removes enough rules to lose a
previously established conclusion. Restoring any one of them brings
the conclusion back.

Compare suffering with Mary’s title in the same pool.
For suffering we have two alternatives, `{cross}` and `{passion}`,
so the only minimal cut contains both rules. In
[Cyril’s account of birth](../../sources/04-ephesus/README.md),
`birth` attributes the child’s human birth from Mary to the Word.
Since the Word is God, `title` then gives Mary the title Mother of God.
Here the two rules form one sequence, `{birth, title}`. Either
omission breaks it, giving two minimal cuts of one rule each.

A [minimal ground](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
lists the grants and rule permissions a proof needs, with none to spare.
With grants fixed, a proof survives exactly when some ground retains
all its permissions. That ground suffices, and conversely any surviving
proof uses finitely many inputs from which we can discard dispensable
ones to obtain a minimal ground.

A cut must therefore remove at least one permission from every
ground. Each rule in a minimal cut must be the **only** omission
affecting some ground. Otherwise restoring it would bring back no
proof. Conversely, such a ground for each rule guarantees that
each restoration succeeds.

Two records thus agree on one sign under **every** choice of rules
exactly when they agree at baseline and, if the sign is present,
have identical minimal cuts. Omission cannot create a proof. Since
there are finitely many rules, any set of omissions that loses the
sign contains a minimal cut, and further omissions cannot restore it.
Conversely, the complete answers determine the minimal losses.
This assumes independently selectable rules. Bundling them may
prevent the very omission that distinguishes the records.

For a four-way verdict we must compare affirmation and denial
separately. Both can have proofs, even in a dispute where the two
sides share a conclusion.

## What changes under a collective reading of the Quicumque?

In the Spirit clause following *Filius a Patre solo*, the local Latin
[quicumque-spirit](../../sources/catalog.json#L222-L237) reads
*a Patre et Filio*, “from Father and Son” in the catalog gloss.
The [Quicumque mapping](../../sources/13-procession/case.json#L13-L21)
takes the phrase distributively. It grants procession from each
person directly, so both claims survive every rule omission.

To see what depends on inference, the
[collective reading](../studies/13-procession.md#does-the-quicumque-rule-out-the-father-as-sole-origin)
replaces those two grants with a joint origin and keeps the denial
of creation. From joint origin, `jointnotsole` excludes the Father
as sole origin. Omitting it loses only `!soleorigin(spirit,father)`,
so sole origin moves from OPPOSED to OPEN in this fragment.

Now add sole origin as a hypothesis of our own. With all rules in
place we can both affirm and deny it. Yet whether the Father is the
sole origin or shares that role with the Son, the Spirit proceeds
from the Father. As with Leo and Cyril, it takes two omissions to
break both arguments. Removing `jointfather` and `solefather` together
loses only `proceeds(spirit,father)`.

## Finding cuts for one sign

The [focused check](../../tests/test_grounds_rule_interaction.py)
checks the cuts by deriving the conclusions afresh under all sixteen
selections of `cross`, `passion`, `birth` and `title`. The example
below allows every registered rule to be omitted.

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

`grants` holds canonical signed premises before inference. The
shorter record yields a frozen set of cuts, each a frozen set of
labels. For the full record the family is empty because a direct
grant survives every omission. Rules outside the selection
can also protect a conclusion. The denial has no proof even at
baseline, so its result is `None`.

The calculation builds minimal grounds, then takes one permission
from each in turn, discarding redundant supersets. It has no trial
budget or truncation and can require exponential time and space.
In the [present registry](../research/minimal-rule-set.md#why-the-search-stops),
at most two rules can contribute to any sign, including its final
steps. The single losses and `joint_only` pairs in the two reports
below therefore exhaust the minimal cuts here when both reports
run to completion. They also show document origins and changes to
proofs that survive.

## Reading the JSON-ready report

These examples run offline from the repository root. In the council
example, look up the denial in `changes` to see the verdict on the
positive question move from OPPOSED to OPEN.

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
one natural will. The dialogue pools their evidence and asks about
**two** natural wills. The council grants two and the speaker’s one
excludes two by `naturalwillsOneExcludesTwo`. Omitting the reverse
inference leaves that conflict intact.

Ask about **one** instead. The speaker alone gets SUPPORTED.
Pooling adds the council’s grounds for denying one, giving BOTH.
Now the same omission that left the council’s answer OPEN leaves
the speaker’s affirmation standing.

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

No single rule omission can erase both signs of either count.
Even dropping both exclusions leaves both direct affirmations.
SUPPORTED describes what follows in the pool and implies no
agreement between speakers.

### Single and paired withdrawals

What grounds remain for saying that the Word suffered in his humanity
if we set aside the inference from crucifixion? For each selection
of documents, `analyze` starts with all the rules and keeps the grants
fixed. The two labels in `rules` name the rules to omit in separate
trials. The example prints only the trial without `cross`.

The transcription at [sources/catalog.json#142](../../sources/catalog.json#L142)
gives Leo’s wording. The grants for all three documents appear in
[sources/04-ephesus/case.json](../../sources/04-ephesus/case.json).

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

With Leo alone, `lost` lists only `suffered(word,human)`. The verdict
changes from `supported` to `open`, and `remaining` is empty for
suffering. Leo’s grant of crucifixion still stands.

The next two results both show `supported` before and after the
omission, with an empty `lost` list. The difference lies in
`remaining`. With Leo and Cyril’s second letter, it names `passion`
and gives the two premises about Mary’s child. With the anathema
alone, it points straight to “Twelve Anathemas, 12”.

That difference tells us where omitting `passion` as well will
matter. In the pool of Leo and the second letter, suffering appears
in `joint_only` because it survives either omission alone and fails
under both. When we add Cyril12 to that pool, `joint_only` is empty
and the direct grant remains.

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

Using `docs=[]` keeps the distributive grants out of both trials.
Only the second adds sole origin to the collective reading.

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

### Recovering from a selection error

Cyril’s second letter has a numeric-looking key. Both `analyze` and
`analyze_pairs` expect a finite iterable such as `["431"]`. They check
the budget, then documents, then rules. Correcting the document
selection exposes a second error because labels are case sensitive.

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

Both functions report `Give a collection of document keys.` and then
`Unknown rule 'Cross'.` The corrected call returns the baseline with
zero trials. With valid documents, `rules=None` gives
`Give a collection of rule keys.` Both collection errors are
`ValueError` exceptions for bare strings or inputs on which `iter()`
raises `TypeError`. Once iteration begins, errors fetching keys
propagate unchanged.

### Limits and proof steps

* **Selection.** Both functions validate, deduplicate and sort exact
  document keys and rule labels. Passing
  `rules=casaubon.corpus.RULES` selects every rule for trial. Unknown
  keys, invalid local mappings, literals or origin strings raise
  `ValueError` even at `max_checks=0`.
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
that a derivation is impossible is a separate obligation. Forward
closure and backward certificate search share the registered premises
and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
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
