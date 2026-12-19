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

## Find first grounds and later changes

Add `--evidence` to see when a signed formula or its opposite first becomes
available to each member and to the ordered pool. The line is the move that
changes the grounds, even if nobody asks the question until later. Turn order
says nothing about historical influence.

```sh
python3.12 -B -m casaubon.timeline 04 'C&N&R' 'theotokos(mary)' --evidence --first
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --evidence --speaker B --kind direct
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --evidence --speaker 'A&B' --json
```

* In [04](../../sources/04-ephesus/dialogue.txt), C can deduce the title
  at line 2. The [mapping](../../sources/04-ephesus/case.json) for
  [431](https://www.papalencyclicals.net/councils/ecum03.htm), “Cyril II, union
  and birth”, gives the premises for `birth` and `title`. Treating the title
  itself as a grant would add a direct ground. At line 20 R gets **both routes**
  from [1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
  “Union and Marian titles”. The verdict is SUPPORTED. BOTH requires evidence
  on opposite sides. These examples use local mappings, with linked editions
  unconsulted.
* In 07 B gains the personal count on line 13, before the question at 14.
  Shared grants apply even before a watched name appears. A supplement
  reaches its owner and the pool. It gives other members no private grant.
* In the hypothetical 10 trial the pool alone deduces the positive title at
  line 8. A's denial at 12 supports the signed query and leaves the pool
  with BOTH. Line 15 retracts both routes in the pool. A report or a question
  adds no ground. A minus move commits the flipped sign.

Combine `--speaker` (one listed name or the entire ordered pool), `--kind`
(`direct` or `deduction`) and `--side` (`query` or `opposite`). The side is
relative to the signed watch. Omit filters for all changes. `--first` retains
all ties on the earliest line per perspective, sign and kind across the
whole replay. Omit it to see withdrawals and returns. Filtering leaves
verdicts and line numbers intact. No matching events can also mean that
the filters excluded every change.

```python
from casaubon.timeline import evidence_history, trace

lines = ["A uses 1994", "push", "A uses none", "pop", "A - theotokos(mary)"]
_, record = trace(lines, "A", "theotokos(mary)")
rows = evidence_history(record, speaker="A", kind="direct", side="query")
assert [(r["line"], r["change"]) for r in rows] == [
    (1, "gained"), (3, "retracted"), (4, "restored")]
assert [r["line"] for r in evidence_history(record, first_only=True)] == [1, 1, 5]
```

The Python function takes a complete trace and returns the list under
`events` in evidence JSON. The envelope also carries `source`, `perspective`
and `question`. Each event records `line`, `text`, post-turn `depth`,
`speaker` (the observing member or pool), `sign`, `side`, `kind`, `first`,
`change`, post-turn `verdict` and indented `proof` lines. A retraction shows
the withdrawn proof. Other changes show the incoming proof. A changed
premise witness for the same rule is `replaced`. A returning ground or
witness on `pop` is `restored`. When the same rule remains enabled with
a changed witness, `previous_proof` shows the outgoing proof. Otherwise
it is null. Each direct origin has its own row, so withdrawing one document
can leave another grant and the verdict intact.

Direct grounds include document grants and local commitments with their
turn origins. Duplicate pooled commitments use the trace's first attribution.
The [provenance graph](../provenance/README.md) supplies every enabled last
step for the two signs. Each deduction shows one forward proof per premise.
Alternative internal trees are outside this view. The history scans the
complete trace without truncation and adds no judgment or Agda certificate.

## Compare each speaker with the pool

Use `--compare` to see the same signed question after every move, including
questions and reports. Each speaker gets the shared documents plus their own
supplements and commitments. The ordered pool combines grants before closure.
A **distributed** sign is present in that closure and absent from every
individual closure. Test the two signs separately. A pool can reach BOTH
through two speakers taking opposite sides without either sign being distributed.

```sh
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --compare
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --compare --json
```

In the [hypothetical trial](../../sources/10-premises/dialogue.txt) the two
speakers start empty. A grants a human birth at line 3 and B grants divinity
at 4. B's temporary identity grant at 8 lets the pool apply `birth`, then
`title`. Both speakers still see OPEN in this fragment. The pool sees OPPOSED
for the denial, BOTH after A's denial at 12 and OPEN after line 15 discharges
the supposition. Giving A the full [431 mapping](../../sources/04-ephesus/case.json)
instead would let A infer the title alone. In 07 B's 2014 supplement already
suffices for B, so the pool's support at line 13 is also individual.

Here is the trial reduced to its three commitments. Removing any one loses
the proof. This reduction tests sufficiency outside the original scope.

```python
from casaubon.timeline import compare, trace

lines = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
_, record = trace(lines, "A&B", "theotokos(mary)")
rows = compare(record)
detail = rows[-1]["distributed"]["theotokos(mary)"]
assert detail["first_line"] == 3
assert [g["claim"] for g in detail["grants"] if g["new"]] == ["sameperson(child,word)"]
assert detail["additions"] == {
    "A": ["god(word)", "sameperson(child,word)"], "B": ["born(child,mary,human)"]}
```

`compare(record)` returns the comparison JSON's `turns` list. The envelope
keeps `source`, `perspective` and `question`. Each row has `line`, `text`,
post-turn `depth`, `verdicts` by name and pool, and `distributed` keyed by
signed formula. A single speaker has no distributed signs. Use the default
trace for replies and readings or `--evidence` separately for changes of ground.

* `first_line` remembers the first distributed occurrence across scopes.
  `gained` means the preceding pool lacked the sign. A withdrawal can remove
  an individual route while the pooled proof survives.
* `proof` is the default pooled witness. Its distinct direct `grants` give the
  signed `claim`, selected `origin`, all members holding that direct claim
  (`providers`, including shared sources), and whether the claim is `new`
  among pooled direct grants since the previous move. Changing attribution
  alone adds nothing.
* `additions` gives one inclusion-minimal set of hypothetical extra signed
  grants per member. Starting with the witness leaves, try deleting each
  once in sorted formula order, keeping the deletion if the member can still
  derive the sign. This takes one closure check per distinct leaf per member.
  Removing further grants cannot make a failed deletion succeed. Other
  proofs or smaller sets outside that witness are not enumerated. No grants,
  samples or certificates are added to the dialogue.
