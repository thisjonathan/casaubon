# Audit transcription coverage

Run either command from the repository root. Both read the local registry and
[validated catalog](../../sources/catalog.json) offline.

```sh
python3 -m casaubon.coverage
python3 -m casaubon.coverage --json
```

Start with the fraction beside each document. Its denominator counts direct
signed grants in that document's `case.json`. Its numerator counts those
with at least one explicit excerpt link. The overall fraction uses all
document–grant pairs. A formula shared by two documents is counted separately
in each. Signs matter. The audit never adds deductions.

Read down the rows in registry order. Each gives the formal passage locator,
signed grant, number of links and matching IDs with languages in catalog order.
A zero marks a place to review. A passage can already have an excerpt for a
different grant. Look up the wording and local reading before adding links.

For example, in [325, Profession §1](../../sources/01-nicaea/case.json),
`!created(word)` has both `nicaea-son` (Greek, `grc`) and `nicaea-latin`
(Latin, `la`). The Latin rendering shares the Greek clause's formal mapping.
These two links cover one denial. Both also link to `sameessence(word,father)`,
which counts separately. Inspect the records with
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

Coverage measures editorial links. It cannot establish how much of an ancient
work survives, verify a translation or settle a disputed reading. The
[Agda checks](../../agda/README.md) concern judgments in emitted contexts.
