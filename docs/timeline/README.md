# When does an objection become a speaker’s own commitment?

<a id="watch-a-question-through-a-dialogue"></a>

Chalcedon says that Christ is recognized in two natures *ἀσυγχύτως*,
“without confusion” in the [local catalog’s gloss](../../sources/catalog.json#L156-L174).
Why add the adverb? Counting two natures leaves open how Christ’s
humanity and divinity are united. In the [mapping of the Definition’s final confession](../../sources/05-chalcedon/case.json#L11-L25),
we take the adverb to rule out a blending of the two natures.
Casaubon records this denial of fusion as `!fusion` under the
council’s document key `451`.

When a reader repeats the council’s objection to fusion, what
warrants attributing the objection to the reader as well? In the
Chalcedon dialogue a reader first reports and then, for the sake
of argument, affirms what the council denies. The resulting clash
makes the new commitment easy to spot. We’ll use that exchange to
understand a harder case. **A reader can adopt the council’s denial
and give it up again without changing the answer about fusion.**

The catalog credits [Early Church Texts](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
for the Greek of the four adverbs. Only the local excerpt and mapping
were consulted for this passage.

## Reading the trace

In the [Chalcedon dialogue](../../sources/05-chalcedon/dialogue.txt#L12-L21),
A and B share the Definition from line 2. On line 13 B reports the rival thesis
(`B ~ fusion`). When B asks about fusion on the next line, the answer
is `OPPOSED`. Merely mentioning the thesis gives B no grounds to
affirm what the council denies.

On line 15 `push` opens a supposition in which B can try accepting
the thesis. The next line, `B + fusion`, shows why the timing matters.
The **reply** begins `BEFORE COMMITMENT  OPPOSED  fusion`. It tells
us how the claim fares on the evidence B already has. B can still
adopt it. The timeline’s **watch** follows the same question about
fusion for B before and after each move. At line 16 it reads
`OPPOSED → BOTH` because B’s affirmation now stands alongside the
council’s denial.

Pooling A’s and B’s premises gives the same clash, although A alone
still has only the denial. At line 20, `pop` closes the supposition.
B loses the trial premise and returns to `OPPOSED` because the speakers
adopted the Definition before the trial began. The [certificates for the original exchange](../../agda/Sessions.agda#L641-L674)
record both judgments at line 16. Only the second uses B’s premise.
Neither attributes it to a historical opponent.

### What if B voices the council’s objection?

Suppose B takes “one incarnate nature” to mean fusion, as B does in
[another exchange](../../sources/06-one-nature/dialogue.txt#L6-L7).
The English phrase belongs to the [dialogue language](../../casaubon/dialogue.py#L43-L59).
This hypothetical exchange starts empty. The first two moves make
Chalcedon the shared source and fix B’s reading before the trial.

```text
use 451
B read nature fusion
push
B ~ !one incarnate nature
B - one incarnate nature
pop
B ? one incarnate nature
```

On turn 4 the `!` puts the denial inside B’s report. We learn
which objection B is reporting, but only Chalcedon supplies it as
a premise. On turn 5 the minus sign commits B to that same denial,
`!fusion`. Only the middle column of the table shows how briefly
B supplies a second ground for the objection.

| Turn | Who supplies `!fusion` after this move? | B’s answer about `fusion` |
| --- | --- | --- |
| 4 · Report | Chalcedon | OPPOSED |
| 5 · Denial | Chalcedon and B | OPPOSED |
| 6 · Discharge | Chalcedon | OPPOSED |

The reply at turn 5 reads `BEFORE COMMITMENT  SUPPORTED  !fusion`.
Chalcedon already supports **the denial**. The watch follows
**the claim B denies**, `fusion`, so it still reads `OPPOSED`.
Even the displayed proof against fusion stays the same because
Casaubon selects the council’s grant first. To reconstruct the middle
column we need the evidence history, which records each direct
ground for the denial.

On turn 6 `pop` withdraws B’s own denial. Both the shared Definition
and B’s reading of “one incarnate nature” predate the supposition,
so both survive. That is why B’s question on turn 7 still concerns
fusion and why Chalcedon alone supplies the objection.

If we change only B’s reading on turn 2 to the
[union reading](../language.md#what-does-one-nature-mean), the same
minus sign on turn 5 commits B to denying `united`. Here the very
words “without confusion” help establish what B denies. The conclusion [follows](../../casaubon/corpus.py#L74-L75)
from the council’s affirmation of union together with its denials of
fusion and division. After B’s commitment the verdict for `united`
would be `BOTH`, while the watch on `fusion` would still read
`OPPOSED`. After discharge B’s final question would ask about
`united` and receive `SUPPORTED`.

Both trials illustrate the [law for a conversation](../laws/Conversation.md).
In the two-voice calculus, reports leave premises untouched, commitments
add premises for one speaker, and completed suppositions restore the
starting premises. Hence the council’s proof survives both trials.
This [preservation for each speaker](../../agda/Conversation.agda#L29-L52)
concerns proofs at the endpoints for a fixed claim. We still have to
choose the reading and interpret the transcript.

## What else can a verdict hide?

In [case 07](../../sources/07-wills/dialogue.txt), “one will” gets
four replies on lines 3, 5, 11 and 14. At first the phrase is
`AMBIGUOUS`. A and B deliberately share Constantinople III (`681`)
to hold the evidence fixed. A counts natural faculties and gets
`OPPOSED` because the council counts two. B counts the will of the
acting subject and gets `OPEN`. Neither the claim nor its denial
follows from these clauses and rules on B’s reading.

Follow the personal count alone and the first change comes **on
line 13**, before B asks again at 14. B adds the [Cairo agreement](../../sources/07-wills/case.json)
(`2014`), whose §8 grants one personal will. B and the pool go from
`OPEN` to `SUPPORTED` while A keeps only the council. All three still
have grounds for two natural wills.

In [case 13](../../sources/13-procession/dialogue.txt), the timing helps
us decide whom to credit with a count. Q’s creed, the Quicumque,
names two relations of the Spirit to Father and Son without counting
principles of procession. Even a [collective reading of the creed](../../sources/13-procession/README.md)
would leave that count open. A’s source, Augustine
(`Augustine5`, *De Trinitate* V.14.15), counts one principle and so
excludes two. Only Q’s trial claim at line 20 gives the pool grounds
for two as well. When the trial ends at 22, Augustine’s objection
survives and the pool returns from `BOTH` to `OPPOSED`. If the creed
itself supplied two principles, the clash would survive too.

In [case 10](../../sources/10-premises/dialogue.txt) the decisive move
connects two earlier premises. Neither speaker adopts a document.
At line 3 A grants that Mary bore the child in his humanity. B grants
the Word’s divinity at 4. When B identifies the child with the Word
at 8, the pool can attribute that human birth to the Word (`birth`)
and conclude that Mary is *Theotokos*, Mother of God (`title`). Comparing individual
answers would miss this proof, since each speaker still gets `OPEN`.
With the whole [reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15),
A could derive the title alone.

If we follow the **denial** `!theotokos(mary)`, the proof of the title
counts against it. The pooled answer goes from `OPEN` to `OPPOSED`
at 8, then to `BOTH` when A denies the title at 12. Discharge at 15 removes the
denial and B’s identification. A’s birth premise and B’s divinity
premise survive, but without the link between child and Word the title
is `OPEN` again. The [study of the pooled proof](../studies/10-premises.md)
explains why the remaining premises still matter.

## Replaying the exchanges

From the repository root, `python3 -m casaubon.timeline CASE WHO QUESTION [--json]`
follows one explicit formula through a case. In the first command,
`05` selects Chalcedon, `B` selects the speaker and `fusion` fixes the
question. A case slug also works. Names are case sensitive. Quote pools
and formulas to protect `&`, `!` and parentheses from the shell.

```sh
python3.12 -B -m casaubon.timeline 05 B fusion
python3 -B -m casaubon.timeline 07 B 'count(personalwills,one)'
python3 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)'
python3 -B -m casaubon.timeline 13 'Q&A' 'count(principles,two)' --json
```

Each replay starts empty. In the first example, look at line 17.
A asks about fusion and gets `OPPOSED`, yet B’s watch stays at `BOTH`.
The reply shows the first line returned by the [actual turn](../../casaubon/dialogue.py),
whoever spoke. The watch follows B through the whole turn, including
any restoration on `pop`. The text also shows how many suppositions
are open, what changed for the selected speakers and which branches
of the proof changed. Blank lines and comments count toward line
numbers but have no rows.

Watching B does not declare B as a speaker. Even if B never appears,
shared documents apply and B contributes nothing else. Pooled
questions in the transcript require declared speakers.
The pool uses shared documents first, then supplements in pool order,
crediting duplicate commitments to the first member holding the claim.
Each speaker keeps their own commitments and readings.

### Inspecting JSON or a custom transcript

Suppose Cairo replaces Constantinople III as the shared source.
Both `681` and `2014` count two natural wills. The same rule excludes
one, but the proof now cites a different source for its premise.
In Python, `trace` takes one string per physical
line, a speaker or pool, a typed question and an optional source label.

```python
from casaubon.timeline import render, trace

session, record = trace(["use 681", "use 2014"], "A", "!count(naturalwills,one)")
print(render(record))
assert record["turns"][1]["evidence_changes"] == {"!count(naturalwills,one)": "replaced"}
assert not record["turns"][1]["verdict_changed"]
assert not session.samples
```

In the JSON record, `source`, `perspective` and the canonical `question`
identify the replay. Compare the `initial` snapshot with the `before`
and `after` snapshots in `turns`. Each row includes the physical `line`,
stripped `text` and full `reply`. Here `verdict_changed` is false on
the second turn, while `evidence_changes` records a replacement.
Only signs whose selected proof was gained, lost or replaced appear there.

A snapshot gives the scope `depth`, `shared` sources and each member’s
documents, claims and readings under `speakers`. The effective `documents`
and `local` premises determine the `verdict`. Under `proofs`, each sign
(affirmation or denial) has indented lines tracing document grants,
local turns and rules, or null if no proof exists in this fragment.

Forward closure draws all available conclusions and selects one proof
per sign. Backward certificate search uses the same grants and rules.
[Agda](../../agda/README.md#what-the-check-establishes) checks verdicts
in emitted contexts. A speaker’s denial can coexist with an affirmation,
whereas a constructive proof of non-derivability rules out a derivation
in that context. The timeline lies outside this check and adds no
questions or certificates.

Invalid moves raise `ValueError` with the source label and line.
An unmatched `push` points to the innermost unclosed opening.
The command exits on error without printing a partial trace.
AMBIGUOUS, ILL-TYPED and BLOCKED remain ordinary [dialogue](../dialogues/README.md)
replies.

### Find first grounds and later changes

To find a second ground that the selected proof leaves out, use
`--evidence`. It follows both signs for each member and the ordered
pool, dating changes to the move that supplies or removes evidence.
Turn order says nothing about historical influence.

```sh
python3.12 -B -m casaubon.timeline 04 'C&N&R' 'theotokos(mary)' --evidence --first
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --evidence --speaker B --kind direct
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --evidence --speaker 'A&B' --json
```

To recover the middle column of the table about B’s denial, we
need the full history. With `fusion` as the question, `side="opposite"`
follows `!fusion`, and `kind="direct"` picks out the premises supplied
by the document and by B. Restricting the history to the first
occurrence with `--first` would show only Chalcedon’s grant.

```python
from casaubon.timeline import evidence_history, trace

lines = ["use 451", "B read nature fusion", "push", "B ~ !one incarnate nature",
         "B - one incarnate nature", "pop", "B ? one incarnate nature"]
_, record = trace(lines, "B", "fusion")
events = evidence_history(record, kind="direct", side="opposite")
assert [(e["line"], e["change"]) for e in events] == [
    (1, "gained"), (5, "gained"), (6, "retracted")]
```

The two `gained` entries record Chalcedon’s grant on turn 1 and B’s
commitment on turn 5. The `proof` on the `retracted` entry names
`B, turn 5` again. That is how we know which ground turn 6 removes.

In [case 04](../../sources/04-ephesus/dialogue.txt), two grounds arrive
on a single turn. C can already deduce Mary’s title at line 2 because
the [mapping](../../sources/04-ephesus/case.json) for
[431](https://www.papalencyclicals.net/councils/ecum03.htm), “Cyril II, union
and birth”, supplies the premises for `birth` and `title`. Treating
the title itself as a grant would add a direct ground. R gets exactly
that combination at line 20 from
[1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
“Union and Marian titles”. Both routes support the title, so R gets
`SUPPORTED`. Only evidence on opposite sides yields `BOTH`.
These readings use local mappings. We did not consult the linked editions.

To isolate one route, combine `--speaker` (a listed member or the
whole ordered pool), `--kind` (`direct` or `deduction`) and `--side`
(`query` or `opposite`, relative to the signed question). Filters can
hide every event without changing verdicts or line numbers. Omit them
for all changes. Across the replay, `--first` keeps all ties on the
earliest line for each perspective, sign and kind.

```python
from casaubon.timeline import evidence_history, trace

lines = ["A uses 1994", "push", "A uses none", "pop", "A - theotokos(mary)"]
_, record = trace(lines, "A", "theotokos(mary)")
rows = evidence_history(record, speaker="A", kind="direct", side="query")
assert [(r["line"], r["change"]) for r in rows] == [
    (1, "gained"), (3, "retracted"), (4, "restored")]
assert [r["line"] for r in evidence_history(record, first_only=True)] == [1, 1, 5]
```

With the default `first_only=False`, we see A set aside the document
at line 3 and recover it on `pop` at 4. With `first_only=True`, line 1
appears twice because A gains a direct grant and a deduction together.
Line 5 supplies the first denial. Only Python Booleans are valid for
`first_only`. A string such as `"false"`, an integer or `None` raises
`ValueError` before any scan, even on an empty trace.

`evidence_history` scans the complete trace without truncation and
returns the list under `events` in evidence JSON. The file also records
`source`, `perspective` and `question`. Each event gives `line`,
`text`, post-turn `depth` and `verdict`, observing `speaker` (member or
pool), `sign`, `side`, `kind`, `first`, `change` and indented `proof` lines.

Each direct origin gets a row, so one document can disappear while
another still supports the claim. Direct origins include document
grants and local commitments identified by turn, with the pool’s first
attribution for duplicates. For deductions the [provenance graph](../provenance/README.md)
supplies every available final step for either sign, with one forward
proof per premise. It leaves alternative internal proofs unexplored.

A retraction shows the withdrawn proof. Other changes show the incoming
one. A different proof of a premise for the same rule gives `replaced`,
or `restored` if `pop` brings the old proof back. In either case
`previous_proof` shows the outgoing proof. Otherwise it is null.
A ground regained on `pop` is also `restored`. The history adds no
judgment or Agda certificate.

### Compare each speaker with the pool

In case 10 the title is **distributed** because the pool can prove
it and neither speaker can. In case 07 the pool’s support for one
personal will is never distributed because B can supply it alone.

After every move, even a question or report, `--compare` tests each
sign separately. Each member uses shared documents plus their own
supplements and commitments. The pool combines premises before drawing
conclusions. If two members take opposite sides, the pool can reach
`BOTH` without either sign being distributed.

```sh
python3.12 -B -m casaubon.timeline 10 'A&B' '!theotokos(mary)' --compare
python3.12 -B -m casaubon.timeline 07 'A&B' 'count(personalwills,one)' --compare --json
```

Here we keep just the three commitments needed for the title in
case 10, outside the original supposition. Removing any one breaks
the proof. On turn 3 only the identity is new to the pool, yet A
would still need both identity and divinity to make the argument alone.
B lacks only the birth premise.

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

Filtering by speaker keeps the recorded pool. To change its membership,
replay with `trace`. Suppose the only move is `C + theotokos(mary)`.
C’s commitment supports the title for `A&B&C`. Merely changing the saved
`perspective` to `A&B` would leave C’s proof in the snapshot. A fresh
trace shows that neither A, B nor their pool gained any evidence.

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

Sorting JSON keys leaves the result intact because `compare` and
`evidence_history` take pool order from `perspective`. After checking
the search budget or filters, both functions check the `speakers` keys
and reconstruct `local` from individual `claims` in that order. This
covers `initial` and every `before` and `after` snapshot, even for a
single selected member. Relabeling `A&B` as `B&A` above would wrongly
credit A on turn 2. A mismatch or a missing or non-string perspective
raises `ValueError` before computation. The check cannot distinguish
orders that select the same origins or authenticate saved proofs.

`compare(record)` returns the comparison JSON's `turns` list. The envelope
keeps `source`, `perspective` and `question`. Each row has `line`, `text`,
post-turn `depth`, `verdicts` by name and pool, and `distributed` keyed by
signed formula. A single speaker has no distributed signs. Use the default
trace for replies and readings or `--evidence` separately for changes of ground.

* `first_line` remembers the first distributed occurrence across scopes.
  `gained` means the preceding pool lacked the sign. A withdrawal can remove
  an individual route while the pooled proof survives.
* `proof` shows the selected pooled argument. Its distinct direct
  `grants` each name a signed `claim` and its selected `origin`.
  `providers` lists everyone holding the claim directly, including
  through shared sources. `origin_providers` lists those who have
  that particular source or commitment. A claim is `new` only if
  the pool lacked it as a direct grant before this move.
* `additions` gives each member one set of hypothetical extra premises
  from that proof. The search tries deleting each distinct starting
  premise once in sorted formula order, keeping the deletion if the
  member can still derive the sign. This costs one closure check per
  premise per member. Removing more premises cannot rescue a failed
  deletion, so none of the remaining additions can be spared.
  A different proof might need fewer. The dialogue gains no grants,
  samples or certificates.

### Must A accept the premise used in the pooled proof?

No. In the [local reading of Cyril’s second letter](../../sources/04-ephesus/case.json#L8-L15)
(`431`, “Cyril II, union and birth”), identifying the child with the
Word lets us attribute the child’s human birth to the Word. Suppose
B also grants the Word’s human birth outright. The pool can skip
the identification, but A can still use it.

This variation on case 10 starts empty. A grants the child’s birth
and, on turn 4, supplies the one new premise that completes the pooled
proof, `god(word)`. For A alone there are now two ways to finish.
A could borrow B’s statement about the Word’s birth, as the displayed
proof does, or borrow the identification and infer that birth.
Both additions are hypothetical.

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

Why does it matter whether B states the Word’s birth outright?
Suppose B also grants the child’s birth. B can now infer the Word’s
birth from the identification. Omitting the direct statement leaves
each speaker’s conclusions intact, so [pooling preserves every conclusion](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
too. Yet A loses one option because the search offers only direct
grants. A must now borrow the identification to recover the argument
from Cyril’s letter.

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
