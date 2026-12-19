# What depends on one rule?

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
  locators or to premises, using each premise's change if present and
  its baseline otherwise. Steps are shared, so treat them as read-only.
  With 431 and 1994, withholding `birth` leaves a direct birth grant
  from 1994. The title still has the same last steps but fewer proofs
  through birth, so its change has an empty `removed` list.

Deletion can only remove proofs. Each hypothetical trial scans the enabled
acyclic graph once in premise order, without expanding proof trees. The
budget bounds trials only. There are no joint omissions, dialogue moves,
or new [Agda certificates](../../agda/README.md#what-the-check-establishes).
