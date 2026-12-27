# When does an objection become a speaker’s own commitment?

<a id="watch-a-question-through-a-dialogue"></a>

Chalcedon says that Christ is recognized in two natures *ἀσυγχύτως*,
“without confusion” in the [local catalog’s gloss](../../sources/catalog.json#L156-L174).
If a reader repeats that objection to fusion, whose denial have we heard?
The [mapping of the Definition’s final confession](../../sources/05-chalcedon/case.json#L11-L25)
already gives the council’s answer. Under `451` the adverb supplies
`!fusion` directly. Counting two natures alone would leave the manner
of their union undecided.

**A speaker can take on a commitment and give it up again without
changing a single answer about fusion.** To see when the denial becomes
the reader’s own, we need to know who supplies each ground for it.
The catalog credits [Early Church Texts](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
for the Greek of the four adverbs. Only the local excerpt and mapping
were consulted for this passage.

## Reading the trace

In the [Chalcedon dialogue](../../sources/05-chalcedon/dialogue.txt#L12-L21),
A and B share the Definition. B first reports the rival thesis
(`B ~ fusion`, line 13). Asked about fusion, B gets `OPPOSED` from
the council’s denial. Only inside a supposition does B venture
`B + fusion` (line 16). The first judgment is still `OPPOSED` because
the interpreter judges the claim **before** adding it. Once B has
affirmed fusion, B has grounds for both signs. So does the pool of A
and B, although A alone still has only the council’s denial.

At line 20, `pop` discharges the supposition. B’s answer returns to
`OPPOSED`. The [certificates for the original exchange](../../agda/Sessions.agda#L641-L674)
preserve both judgments at line 16. The second needs the extra premise
from B. Neither judgment attributes that premise to a historical opponent.

### What if B voices the council’s objection?

Suppose B takes “one incarnate nature” to mean fusion, as B does in
[another exchange](../../sources/06-one-nature/dialogue.txt#L6-L7).
Keeping Chalcedon as the shared source, we can now let B first report
the denial and then make it. This hypothetical dialogue starts empty.
The English phrase belongs to the [dialogue language](../../casaubon/dialogue.py#L43-L59).

```text
use 451
B read nature fusion
push
B ~ !one incarnate nature
B - one incarnate nature
pop
B ? one incarnate nature
```

The fourth and fifth moves concern exactly the same signed claim.
The `!` inside the report makes the denial part of what B mentions.
The minus sign on the next line commits B to the opposite of the
affirmative phrase. **Only turn 5 adds a premise in B’s name.**

| Turn | Who supplies `!fusion` after this move? | B’s answer about `fusion` |
| --- | --- | --- |
| 4 · Report | Chalcedon | OPPOSED |
| 5 · Denial | Chalcedon and B | OPPOSED |
| 6 · Discharge | Chalcedon | OPPOSED |

Why does the reply at turn 5 say `SUPPORTED`? It judges the denial
B is about to make, while the timeline keeps asking about fusion.
Even the displayed proof against fusion stays the same throughout.
The evidence history records a second ground at turn 5 and its
withdrawal at turn 6. Since B chose the reading before opening the
supposition, the final question still means `fusion`.

On the [union reading](../language.md#what-does-one-nature-mean),
the same words would express `united`. Then B would deny a claim
that [follows](../../casaubon/corpus.py#L74-L75) from the council’s
affirmation of union **together with** its denials of fusion and
division. B would face a clash over `united` even as the answer about
fusion stayed fixed. After discharge the final question would receive
`SUPPORTED`.

The [law for a conversation](../laws/Conversation.md) explains what
the two exchanges share. In the two-voice calculus a report preserves
the grants, a commitment extends one voice and a completed supposition
returns to its starting grants. The council’s proof therefore survives
both trials. This is an instance of [preservation for each speaker](../../agda/Conversation.agda#L29-L52)
once the phrase has a fixed meaning. The theorem concerns proofs at
the endpoints. It leaves the choice of reading and the interpretation
of the transcript to us.

## What else can a verdict hide?

**A change of question.** In [case 07](../../sources/07-wills/dialogue.txt)
the replies to “one will” on lines 3, 5, 11 and 14 are `AMBIGUOUS`,
`OPPOSED`, `OPEN` and `SUPPORTED`. A and B deliberately share
Constantinople III (`681`) to hold the evidence fixed. A counts natural
faculties, so two exclude one. B counts the will of the acting subject.
Neither sign follows on that reading from these clauses and rules.
A timeline following the personal count stays `OPEN` through both
choices. The [Cairo mapping](../../sources/07-wills/case.json) grants
one personal will in §8. B’s supplement (`2014`) reaches B and the pool
at line 13, before the question at 14. A still has only the council.

**A change of grounds.** In [case 13](../../sources/13-procession/dialogue.txt)
the Quicumque names two relations without counting principles.
Augustine (`Augustine5`, *De Trinitate* V.14.15) supplies one principle,
which excludes two. Only Q’s trial claim at line 20 gives the pool
a reason to count two as well. Discharge at line 22 takes the pool
from `BOTH` back to `OPPOSED`. Even a [collective reading of the creed](../../sources/13-procession/README.md)
would leave the count open for Q. Attributing two principles to the
creed itself would make the clash survive discharge.

**A proof that needs two speakers.** In [case 10](../../sources/10-premises/dialogue.txt)
neither speaker adopts a document. A grants the child’s human birth
at line 3 and B the Word’s divinity at 4. When B identifies the child
with the Word at 8, the pool can apply `birth` and then `title` to
derive that Mary is *Theotokos*. Comparing the speakers’ separate
conclusions would miss the proof. Each still finds the title `OPEN`.
Giving A the whole [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15)
would let A derive it alone.

For a timeline following the **denial** `!theotokos(mary)`, the pooled
answer thus goes from `OPEN` to `OPPOSED` at 8. A’s denial at 12
makes it `BOTH`. Discharge at 15 removes B’s identity premise and A’s
denial, leaving the title `OPEN` again. The [study of the pooled proof](../studies/10-premises.md)
explains why the speakers’ remaining grants still matter.

## Replaying the exchanges

From the repository root, `python3 -m casaubon.timeline CASE WHO QUESTION [--json]`
follows one explicit typed formula through a case number or slug. Names
are case sensitive. Quotes protect ordered pools and formulas containing
`&`, `!` or parentheses from the shell.

```sh
python3.12 -B -m casaubon.timeline 05 B fusion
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

The observer never declares a speaker. Until a name has appeared, even if it
never appears, its contribution is empty and shared documents still apply.
Pool questions **in the transcript** must still use declared speakers.
The shared list comes first, then supplements in pool order. Duplicate local
claims retain the first speaker's attribution in the effective context.
Each member keeps their own commitments and readings.

### Inspecting JSON or a custom transcript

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
The observer adds no questions or certificates. Forward closure and backward
certificate search share grants and rules. [Agda](../../agda/README.md#what-the-check-establishes)
checks emitted contexts. A signed denial differs from a constructive proof
that a derivation is impossible. The timeline itself lies outside that check.

Pass one string per physical line and an optional fourth argument for the
source label. Invalid moves raise `ValueError` with the label and line.
An unmatched push points to the innermost unclosed opening. AMBIGUOUS,
ILL-TYPED and BLOCKED replies remain ordinary [dialogue](../dialogues/README.md)
events. The CLI exits with an error before printing any partial trace.

### Find first grounds and later changes

`--evidence` shows when a signed formula or its opposite first becomes
available to each member and to the ordered pool. The line is the move that
changes the grounds, even if nobody asks the question until later. Turn order
says nothing about historical influence.

```sh
python3.12 -B -m casaubon.timeline 04 'C&N&R' 'theotokos(mary)' --evidence --first
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --evidence --speaker B --kind direct
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --evidence --speaker 'A&B' --json
```

In B’s hypothetical denial of fusion, limiting the history to the
first direct ground would show only the council’s grant. The complete
history also shows B’s contribution.

```python
from casaubon.timeline import evidence_history, trace

lines = ["use 451", "B read nature fusion", "push", "B ~ !one incarnate nature",
         "B - one incarnate nature", "pop", "B ? one incarnate nature"]
_, record = trace(lines, "B", "fusion")
events = evidence_history(record, kind="direct", side="opposite")
assert [(e["line"], e["change"]) for e in events] == [
    (1, "gained"), (5, "gained"), (6, "retracted")]
```

In [04](../../sources/04-ephesus/dialogue.txt), C can deduce the title
at line 2. The [mapping](../../sources/04-ephesus/case.json) for
[431](https://www.papalencyclicals.net/councils/ecum03.htm), “Cyril II, union
and birth”, gives the premises for `birth` and `title`. Treating the title
itself as a grant would add a direct ground. At line 20 R gets **both routes**
from [1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
“Union and Marian titles”. The verdict is SUPPORTED. BOTH requires evidence
on opposite sides. These examples use local mappings, with linked editions
unconsulted.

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

With the default `first_only=False`, the history shows when A withdraws
the title and when `pop` restores it. With `first_only=True`, line 1
appears twice because A gains both a direct grant and a deduction.
The denial on line 5 is the first ground for the other sign.
Only Python Booleans are valid for `first_only`. A string such as
`"false"`, an integer or `None` raises `ValueError` before the function
scans any turns, even on an empty trace.

Selecting a speaker filters the events of a recorded pool. To change
the pool itself, replay the moves with `trace`. After checking the filters,
`evidence_history` checks both the speaker names and the pooled local
attributions in every snapshot against `perspective`, even when `speaker`
selects just one view. A mismatch raises `ValueError` before any evidence
is computed.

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

### Compare each speaker with the pool

`--compare` shows the same signed question after every move, including
questions and reports. Each speaker gets the shared documents plus their own
supplements and commitments. The ordered pool combines grants before closure.
A **distributed** sign is present in that closure and absent from every
individual closure. Each sign is tested separately. A pool can reach BOTH
through two speakers taking opposite sides without either sign being distributed.

```sh
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --compare
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --compare --json
```

Here is case 10 reduced to its three commitments. Removing any one loses
the proof. This reduction tests sufficiency outside the original scope.
By contrast, B’s support for one personal will in case 07 already
suffices individually, so the pool’s support there is never distributed.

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

Suppose the only move is `C + theotokos(mary)`. C’s commitment supports
the title for `A&B&C`, while A, B and `A&B` each leave it `OPEN`.
Changing only the saved `perspective` to `A&B` would leave C’s proof in
the pooled snapshot. A fresh trace gives the smaller pool its own
verdict and shows that it gained no evidence for the title.

```python
from casaubon.timeline import compare, evidence_history, trace

_, record = trace(["C + theotokos(mary)"], "A&B", "theotokos(mary)")
row = compare(record)[0]
assert row["verdicts"] == {"A": "OPEN", "B": "OPEN", "A&B": "OPEN"}
assert row["distributed"] == {}
assert evidence_history(record, speaker="A&B") == []
```

Even with the same speakers, the order can matter. Suppose A affirms
the title and B then does the same. Both pools retain `SUPPORTED`, but
the first speaker in pool order who holds the claim supplies its origin.
For `A&B`, A keeps that place throughout. For `B&A`, A supplies the only
ground on turn 1. On turn 2 the pool retracts A’s attribution and gains
B’s, although A still affirms the title.

```python
import json
from casaubon.timeline import evidence_history, trace

lines = ["A + theotokos(mary)", "B + theotokos(mary)"]
_, record = trace(lines, "B&A", "theotokos(mary)")
saved = json.loads(json.dumps(record, sort_keys=True))
events = evidence_history(saved, speaker="B&A")
assert [(e["line"], e["change"]) for e in events] == [
    (1, "gained"), (2, "retracted"), (2, "gained")]
```

Both `compare` and `evidence_history` take the order from the saved
`perspective` string, so sorting JSON keys leaves the result intact.
In the initial snapshot and every `before` and `after` snapshot, they
check the `speakers` keys and reconstruct `local` from the individual
`claims` in that order. Relabeling an `A&B` trace as `B&A` leaves A’s
origin on turn 2 and fails this check. A mismatch or a missing or
non-string perspective raises `ValueError` before either function
computes results. The search budget or evidence filters are checked
before the snapshots. When two orders select the same origins, this
check cannot distinguish them. It cannot authenticate saved proofs.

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
  (`providers`, including shared sources), the subset holding that specific origin
  (`origin_providers`), and whether the claim is `new`
  among pooled direct grants since the previous move. Changing attribution
  alone adds nothing.
* `additions` gives one inclusion-minimal set of hypothetical extra signed
  grants per member. Starting with the witness leaves, try deleting each
  once in sorted formula order, keeping the deletion if the member can still
  derive the sign. This takes one closure check per distinct leaf per member.
  Removing further grants cannot make a failed deletion succeed. Other
  proofs or smaller sets outside that witness are not enumerated. No grants,
  samples or certificates are added to the dialogue.

### Must A accept the premise used in the pooled proof?

In the [local reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15)
(`431`, “Cyril II, union and birth”), identifying the child with the Word
lets the reader attribute the child’s human birth to the Word. Suppose B
also grants the Word’s human birth outright. The pooled proof can now
skip the identification. Yet for A, who already grants the child’s birth,
the identification alone can still supply the missing step.

This variation on case 10 starts empty and gives the divinity premise
to A. The fourth move brings **one new grant to the pool**, `god(word)`.
It gives A no reason to choose between B’s two earlier grants. Either
would suffice as a **hypothetical addition to A’s own premises**.

```python
from casaubon.timeline import compare, trace

lines = ["A + born(child,mary,human)", "B + sameperson(child,word)",
         "B + born(word,mary,human)", "A + god(word)"]
_, record = trace(lines, "A&B", "theotokos(mary)")
detail = compare(record, max_checks=3)[3]["distributed"]["theotokos(mary)"]
assert detail["additions"]["A"] == ["born(word,mary,human)"]
assert detail["alternatives"]["A"]["sets"] == [
    ["born(word,mary,human)"], ["sameperson(child,word)"]]
assert detail["alternatives"]["B"]["sets"] == [["god(word)"]]
```

The distinction matters even when [pooling preserves every conclusion](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).
If B also grants the child’s birth, B can derive the Word’s birth without
stating it. Withdrawing that direct statement then leaves both speakers’
closures and the pooled closure unchanged. A loses one option all the
same, because only direct grants can be offered in this search.

For the original dialogue the same search runs offline from the repository root.

```sh
python3.12 -B -m casaubon.timeline 10 'A&B' 'theotokos(mary)' --compare --max-checks 3
```

Omitting the limit keeps the usual comparison. A nonnegative integer
enables `alternatives` only on the first distributed occurrence of each
sign across the trace, even if it later returns after `pop`. Each member
keeps their own context. The [completion search](../completions/README.md#search-and-limits)
draws from current pooled document grants and local commitments, retaining
only missing premises relevant to the sign. It tests nonempty subsets by
size, then lexically. Each entry in `sets` suffices on its own and loses
that property on removing any member.

The budget `max_checks`, actual subset count `checked` and flag `truncated`
apply per member and sign. In the four moves above, A’s three checks
include the pair, which adds nothing to either singleton. B finishes in
one check. With a limit of one, A sees only the Word’s birth and
`truncated` is true. Even an empty list at a cutoff of zero leaves the
possibilities undecided. These trials change no commitments or judgments.
