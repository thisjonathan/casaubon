# What depends on one rule or a pair of rules?

Start with [leo-cross](../../sources/catalog.json), Leo28, Letter 28 to
Flavian, V, opening paragraph. The local Latin transcription includes
“crucifixus dicitur”. The catalog gloss says “is said to have been crucified”.
The [case mapping](../../sources/04-ephesus/case.json) identifies the Son
with the Word and supplies the human respect. It grants
`crucified(word,human)` directly. The editorial rule `cross` infers
`suffered(word,human)`. Reading the clause as mere report could withhold
the crucifixion grant itself, leaving suffering open even before the trial.
The [Latin edition](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
and [linked translation](https://www.newadvent.org/fathers/3604028.htm)
were not consulted. Only the local grants enter the calculation.

Run from the repository root. Each call pools the selected documents.
For comparison across sources, make separate calls with one key each.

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

Leo28 alone goes from supported to open. With
[431](https://www.papalencyclicals.net/councils/ecum03.htm), the verdict
stays supported through `passion`. Cyril II, union and birth, supplies
`sameperson(child,word)` and Cyril II, suffering, supplies
`suffered(child,human)`. The separate `passion` trial still has `cross`.
[Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve
Anathemas, 12, grants both crucifixion and suffering, so withholding
`cross` leaves direct support. These are local readings of case 04.
The linked editions were not consulted.

## Reading the JSON-ready report

* Give finite iterables of exact document keys and rule labels. Choose
  `rules=casaubon.corpus.RULES` for all rules. Both selections are validated,
  deduplicated and sorted before trials. Unknown keys raise `ValueError`.
  The nonnegative integer `max_checks` counts distinct omissions in lexical
  order, including inactive rules. Zero gives just the baseline.
  Compare `checked` with the length of `rules`. When `truncated` is true,
  the unchecked suffix has no results.
* `baseline` is the full [provenance graph](../provenance/README.md) for
  both signs. Each trial starts there with all grants fixed. `lost` lists
  signed literals with no surviving proof. `changes` indexes every sign
  that lost at least one proof. Empty changes mean no effect.
* Each change gives the verdict for the **unsigned** atom before and after
  the omission. For example, withholding `naturalwillsTwoExcludesOne` from
  [681](../../sources/07-wills/case.json) loses `!count(naturalwills,one)`.
  The verdict for one natural will goes from opposed to open. A signed
  denial differs from a constructive proof of impossibility. OPEN only
  concerns this fragment.
* `removed` lists disabled last rules. Follow `remaining` steps to document
  locators, local origins or premises, using each premise's change if present and
  its baseline otherwise. Steps are shared, so treat them as read-only.
  With 431 and 1994, withholding `birth` leaves a direct birth grant
  from 1994. The title still has the same last steps but fewer proofs
  through birth, so its change has an empty `removed` list.

Deletion can only remove proofs. Each hypothetical trial scans the enabled
acyclic graph once in premise order, without expanding proof trees. The
budget bounds trials only. Neither API changes dialogue moves or emits
new [Agda certificates](../../agda/README.md#what-the-check-establishes).

## What survives either omission but disappears under both?

Use `analyze_pairs` to withhold two rules at once. Start with
[`sources/catalog.json#142`](../../sources/catalog.json#L142) and the
grants in [`sources/04-ephesus/case.json`](../../sources/04-ephesus/case.json).
This offline example asks whether either inference can carry the conclusion
alone. It pools the grants before inference. Comparing the two documents
independently would instead intersect their separate conclusions.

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

With Leo28 and 431, either single omission preserves all 15 signed
conclusions. Withholding both leaves 14. Only `suffered(word,human)`
changes from SUPPORTED to OPEN. Neither sign follows in this fragment
under the remaining rules. Adding Cyril12 preserves all 15 even in the
joint trial. The surviving step points to its direct grant at Twelve
Anathemas, 12. These hypothetical omissions leave every documentary
grant in place, including Leo's crucifixion grant. See
[retractions](../retractions/README.md) for withdrawing grants.

The same selection and budget rules apply, counting **pairs**. With
`n` distinct labels there are `n * (n - 1) // 2` pairs, none for fewer
than two labels. Each pair costs one check even if inactive. The ordered
`trials` list contains the first `checked` pairs in lexical order.
`truncated` means at least one pair remains unchecked. Each entry adds
a two-label `pair` and `joint_only` to the usual `lost` and `changes`.
`joint_only` filters signed losses to those that survive both single
trials separately. The baseline graph supplies this test without extra
trials. A rule is individually necessary if every alternative requires it,
either as the last step or through a premise.

## What changes under a collective reading of the Quicumque?

In [quicumque-spirit](../../sources/catalog.json#L222), the Spirit clause
following *Filius a Patre solo*, the local Latin reads *a Patre et Filio*.
The catalog gloss gives “from Father and Son”. The [Quicumque mapping](../../sources/13-procession/case.json#L13)
reads this distributively and grants both procession relations directly.
The [linked Latin edition](https://sourcebooks.fordham.edu/source/quicumque.asp)
was not consulted.

To try the [collective reading](../studies/13-procession.md#does-the-quicumque-rule-out-the-father-as-sole-origin),
start with no documents. Keep the denial of creation and grant one joint
origin. Loading Quicumque as well would preserve its direct grants even
when the rules deriving procession are withheld.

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

Withholding `jointnotsole` loses only `!soleorigin(spirit,father)`.
Both local grants remain. Sole origin goes from opposed to open in this
fragment. The second trial deliberately adds a conflicting hypothesis.
Both signs of sole origin now hold at baseline. Either single omission
leaves procession from the Father supported. Withholding both rules
loses exactly `proceeds(spirit,father)`.

For either API, `local` maps canonical signed literals to origin strings.
Each `{"local": ...}` step labels a hypothetical grant and supplies no
documentary evidence. Grants pool with the selected documents before
inference. A shared literal keeps both origins. Omit `local` or pass
`None` for documents alone. Even at `max_checks=0`, the baseline validates
the mapping, literals and strings. Invalid inputs raise `ValueError`.
