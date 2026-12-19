# Watch a question through a dialogue

From the repository root, run `python3 -m casaubon.timeline CASE WHO QUESTION [--json]`.
Use a case number or slug, a case-sensitive name or ordered pool, and an explicit
typed formula. Quote the pool and formula so the shell leaves `&`, `!` and parentheses intact.

```sh
python3 -B -m casaubon.timeline 07 B 'count(personalwills,one)'
python3 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)'
python3 -B -m casaubon.timeline 13 'Q&A' 'count(principles,two)' --json
```

Each case starts with no grants, readings or commitments. The **reply** is the
first line returned by the [actual turn](../../casaubon/dialogue.py). A commitment
is judged before insertion. The **watch** gives the verdict before and after the
whole turn, including any restoration on `pop`. Text shows scope depth, changes to
the selected speakers' context and the affected proof branches. A report can
leave the watch entirely unchanged. Blank lines and comments count toward
source locations but have no rows.

## Reading the trace

* In [07](../../sources/07-wills/dialogue.txt), the replies to “one will” on
  lines 3, 5, 11 and 14 are AMBIGUOUS, OPPOSED, OPEN and SUPPORTED. A reads
  naturally and B personally. The watch stays fixed even when a reading changes.
  Shared 681 grants two natural wills. B's supplementary 2014 §8 supplies one
  personal will on line 13. See the [local mapping](../../sources/07-wills/case.json).
* In [10](../../sources/10-premises/dialogue.txt), A supplies a birth premise
  and B supplies divinity and then identity. Pooling combines premises before
  closure. Comparing separate consequences would miss this proof. Watching
  the denial, expect OPEN → OPPOSED at line 8, BOTH at 12 and OPEN at 15.
  `!` indicates signed denial. It does not construct a refutation in Agda.
  OPEN concerns only the selected fragment.
* In [13](../../sources/13-procession/dialogue.txt), Quicumque supplies two
  relations without a count. Augustine5 V.14.15 supplies one principle, from
  which a rule excludes two. Q's line 20 commitment temporarily adds evidence
  for two, producing BOTH. Line 22 restores OPPOSED. The trial claim belongs
  to Q. See the [alternative readings](../../sources/13-procession/README.md).

The observer never declares a speaker. Until a name has appeared, even if it
never appears, its contribution is empty and shared documents still apply.
Pool questions **in the transcript** must still use declared speakers.
The shared list comes first, then supplements in pool order. Duplicate local
claims retain the first speaker's attribution in the effective context.
Each member keeps their own commitments and readings.

## Inspecting JSON or a custom transcript

JSON includes `source`, `perspective`, the canonical `question`, `initial` and
`turns`. Each row gives the physical `line`, stripped `text`, full `reply`,
`before` and `after` snapshots, `verdict_changed` and `evidence_changes`.
Each snapshot records `depth`, `shared`, per-member `speakers` (documents,
claims and readings), effective `documents` and `local`, `verdict` and `proofs`.
Each sign maps to indented proof lines or null. Origins identify document
grants, local turns and rule applications. Only changed signs appear in
`evidence_changes`. A proof can be gained, lost or replaced. For example,
both 681 and 2014 supply the same natural count in this legal transcript.

```python
from casaubon.timeline import render, trace

session, record = trace(["use 681", "use 2014"], "A", "!count(naturalwills,one)")
print(render(record))
assert record["turns"][1]["evidence_changes"] == {"!count(naturalwills,one)": "replaced"}
assert not record["turns"][1]["verdict_changed"]
assert not session.samples
```

Only the proof selected by forward closure is shown for each sign. A different
premise origin can change that proof even if its last rule stays the same.
The observer adds no questions or certificates. [Agda](../../agda/README.md)
checks emitted contexts. It does not verify this trace.

Pass one string per physical line and an optional fourth argument for the
source label. Invalid moves raise `ValueError` with the label and line.
An unmatched push points to the innermost unclosed opening. AMBIGUOUS,
ILL-TYPED and BLOCKED replies remain ordinary [dialogue](../dialogues/README.md)
events. The CLI exits with an error before printing any partial trace.
