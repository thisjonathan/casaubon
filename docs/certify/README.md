# Trace a session answer

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity began with Mary. How then can
he call her Mother of God? On the editors’ reading, the title tells
us who was born of Mary. By following the argument for the title
back to its premises, we can see how the editors identify Mary’s
child with the Word while still describing the birth as human.

In [case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10),
the reader C has accepted the [reading of Cyril’s second letter](../../sources/04-ephesus/README.md)
labelled `431`. With `C by title`, C asks whether the rule for
Mary’s title applies. The dialogue replies `APPLIES  title`, shows
the argument, and gives the verdict `SUPPORTED` on the conclusion,
`theotokos(mary)`. Why do we need a verdict once we have the argument?

The argument would still work if C also had grounds to deny the
title. In that case the verdict would be `BOTH`. For `SUPPORTED`
we need to show both that the title follows from C’s premises
and that no one can derive its denial from those same premises
under the rules of this calculus.

The certificate in [Sessions.agda](../../agda/Sessions.agda) gives
a reason for each part of that verdict. In `Scope-9`, the comment
for line 10 leads us to `answer-29 = proof-8 , absent-9`. To find
where the editors identify the child with the Word, we can follow
the argument on the left backwards from `proof-8`.

In `proof-8`, `rule-title` combines the Word’s human birth (`proof-5`)
with his divinity (`proof-7`). The crucial step is `proof-5`, which
we first encounter in the answer to C on line 9.
Mary’s child is the Word (`proof-3`), and Mary bore the child in
his humanity (`proof-4`). So `rule-birth` lets us name the Word as
the one born of Mary while keeping the birth human.

The three premises about the child’s identity, his human birth, and
the Word’s divinity appear as `from-431-1`, `from-431-3`, and `from-431-2` in
[Councils.agda](../../agda/Councils.agda). They come from the editors’
reading of [431, Cyril II, union and birth](../../sources/04-ephesus/case.json).
The editors withhold the title as a direct premise so that we can see
both rules at work. The indexed excerpt gives us only Cyril’s
denial that Mary was the origin of the Word’s divinity. It cannot
establish the identity on which `proof-5` depends.

The right half of the certificate concerns a different denial.
Can C derive a denial of **Mary’s title**? One derivation sufficed
to establish the title. To exclude a derivation of its denial,
`absent-9` must account for **every possible last step**. No book
or rule in the calculus supplies that denial. Only a local assumption
(`given`) could supply it, and the only grant in `Scope-9` is the
document `431`. In `absent-9 (given ())`, the empty pattern `()`
marks the place where a local grant of the denial would have to go.
Agda checks that no such grant exists in this scope.

A trace brings together the steps of both arguments, including the
ones first used on line 9. To print the trace for line 10, run this
from the repository root.

```sh
python3.12 -B - <<'PY'
from casaubon.certify import session_trace
from casaubon.dialogue import examples

source, answers = session_trace(examples())
a = next(a for a in answers if a.note == "04-ephesus/dialogue.txt line 10, C")
print(a.scope, a.name, a.query, a.verdict, a.left, a.right)
for step in a.lemmas:
    print(step.name, step.literal, step.constructor, step.grant,
          step.premises, step.excluded, step.blocked)
PY
```

The first line is `Scope-9 answer-29 theotokos(mary) supported proof-8 absent-9`.
The last two names tell us which rows to look for below it.
The row for `proof-8` lists `proof-5` and `proof-7` as premises.
The row for `absent-9` names `!theotokos(mary)` as the claim it
excludes and lists `given` as the only possibility to rule out.

## Check one answer on its own

How much of the answer on line 9 do we need to check line 10?
The rule `title` requires a proof of the Word’s human birth
(`proof-5`). We can use that proof without also ruling out a
denial of the birth. A **slice** isolates `Scope-9.answer-29` and its six
supporting steps (lemmas). It keeps `proof-5` and drops the verdict
on line 9 (`answer-28`) along with its proof of absence (`absent-6`).

The slice imports `Councils`, so Agda can check the verdict on the
title without loading `Sessions`. With Agda on PATH, run this from
the repository root. The command prints the slice and copies the
checked-in kernel to a fresh directory for the slice and Agda cache.

```sh
python3.12 -B - <<'PY'
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory
from casaubon.certify import session_slice
from casaubon.dialogue import examples

source = session_slice(examples(), 29, module="Title")
print(source)
with TemporaryDirectory() as directory:
    root = Path(directory)
    for name in ("Base.agda", "Councils.agda"):
        copyfile(Path("agda") / name, root / name)
    (root / "Title.agda").write_text(source, encoding="utf-8")
    run(["agda", "--no-libraries", "Title.agda"], cwd=root, check=True)
PY
```

By default `session_slice(samples, number, module="Slice")` keeps
the full set of documents and local assumptions (`Grants`), the
comment, the answer, and only the lemmas needed by either half.
It preserves declaration order and original numbering. It minimizes
neither grants nor proof length.

Why keep grants that no successful derivation cites? In case 07,
[B’s OPEN question](../../sources/07-wills/dialogue.txt#L11) concerns
whether Christ has one personal will. A list of grants used in
successful derivations would be empty. We would lose the fact
that B had accepted the council document `681`.

The slice for answer 66 shows why neither the claim nor its denial
follows from `681` alone under these rules. It keeps both absence
proofs and the reasons each relevant rule fails. When B adds the
Cairo agreement (`2014`) and repeats the question, answer 67 cites
that agreement’s direct grant of one personal will.

To select a slice, use the one-based `AnswerTrace.number` across
scopes in input order. A transcript line can yield zero or several
judgments, so its line number can differ from the answer number.
An invalid index (including a boolean or a missing answer) raises
`ValueError`. The [module naming and input rules](../certificates/README.md)
apply. The function validates all rows in one pass, so even a later
verdict mismatch causes the call to fail. Supply a fresh iterator
if the previous call consumed it.

## Which argument establishes Mary’s title?

The same council document that left B’s question open gives C
another reason to call Mary Mother of God. The editors’ reading of
[681, Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15)
grants the title directly. If C adds `681` to `431`, will the
certificate still show how the title follows from the birth?

Starting with no books, assumptions, or readings, C takes both `431`
and `681` and asks to apply `title`. We compare two slices of that
same answer. In `Direct` we let the generator choose the proof.
In `Argument` we require the proof to end with the rule C named.
Both slices keep only the grants their proofs use.

```sh
python3.12 -B - <<'PY'
from casaubon.certify import session_slice
from casaubon.dialogue import run

rows = run(["C uses 431 681", "C by title"], quiet=True).samples
print(session_slice(rows, 1, module="Direct", reduce_grants=True))
print(session_slice(rows, 1, module="Argument", reduce_grants=True,
                    require_rule="title"))
PY
```

Both slices say `supported`. In `Direct`, `from-681-6` supplies the
title outright, so only `681` remains. In `Argument`, `rule-title`
leads through `rule-birth` to three claims from `431`, so only that
book remains. Adding `681` leaves every premise from `431` available.
The [transport theorem](../../agda/KnowledgeOrder.agda#L824-L829)
shows why the same argument still works in the larger context.
Without a specified last step, the generator remains free to choose
the direct proof.

What if C takes `681` alone? The ordinary question about the title
still succeeds, but requiring `title` raises `ValueError` because
`born(word,mary,human)` is missing.

Why specify the rule when C already did? Substituting `C ? theotokos(mary)`
for `C by title` in the two-document exchange produces identical
five-field records, down to speaker and line number. The record
tells us which conclusion C put to the test. We need the transcript
to see whether C asked for a particular argument, and the wider
letter to judge whether Cyril made it.

The option `require_rule` fixes only the last step. If C granted
the Word’s human birth directly, the proof could bypass `birth`.
The generator starts a fresh scope and uses ordinary search for the
premises and the opposite sign, so lemma numbers can change.

The generator needs the selected row to check that the rule concludes
exactly the signed query and that its premises follow from the grants.
It can check the rule name before reading any rows. Here
`require_rule="titel"` raises `ValueError` with
`sample 1: unknown rule 'titel'`. The number identifies the requested
answer. Since the iterator is still untouched, you can correct the
key and reuse it.

The two slices above keep the grants used by either half of the
chosen certificate (`reduce_grants=True`). To ask which grants
can be removed while preserving the verdict and any requested rule
application, use `minimize_grants=True` instead. The generator tries
deleting local assumptions first, then books, each in sorted order.
No remaining grant can be dropped individually, though another
selection may be smaller. Choose at most one reduction.

## Reading the records

How can we tell which steps two answers share? In the records for
lines 9 and 10, we recognize the same proof of human birth because
both records list `proof-5` in `Scope-9`. The name alone would be
ambiguous because each scope numbers its own lemmas.

`session_trace(samples, module="Sessions")`
validates the same finite [rows](../certificates/README.md) as
`sessions` in one pass. It returns identical Agda source text along
with an ordered tuple of immutable `AnswerTrace` records, one per
judgment. Invalid verdicts raise a numbered `ValueError`.

* `number`, `scope`, and `name` locate the answer. Equal sets of
  `documents` and `assumptions` share a scope even across speakers
  or intervening samples. Both sets are sorted and deduplicated.
  Repeated questions retain separate answers. `query`, `verdict`, and
  `note` preserve the row text before comment formatting.
* `left` names the lemma for the signed query and `right` the lemma
  for its opposite. Either sign can be the subject of an absence
  proof. A denial is itself a signed claim. An absence lemma takes
  any derivation of its claim to the empty type. An OPEN verdict
  (`unsettled` in Agda) requires this constructive negation for both
  signs, relative to the selected fragment and rules.
* `lemmas` lists each reachable `LemmaTrace` once in declaration order.
  Resolve `name` within the scope. The `literal` includes its sign.
  A direct `constructor` uses a `grant` such as `read-431` or `input-1`
  (the first sorted local assumption). A `rule-*` constructor lists
  its `premises` in argument order. For an absence proof, `constructor`
  is `None`, `excluded` lists impossible local and book constructors,
  and each `blocked` pair names a rule and the absence lemma for its
  first impossible premise.

The trace includes reused steps but omits unused branches, alternative
proofs, and general type definitions. Changing the order of samples
or registry entries can change the names.

To save the Agda source for the whole session, use
`dialogue.emit(samples, path)`. It validates all rows, even from
one-shot iterators, before creating a fresh Agda file. A late verdict
error creates no file, and existing files are never overwritten.
After closing the file, it reports the answer count, including zero
for an empty session.

What does a successful Agda check tell us about the reply to C? The
dialogue works forward from the premises and the certificate
generator works backward from the question. They share the same
passage mappings and acyclic rules but can choose different proofs.
As the [proof guide](../../agda/README.md) explains, Agda checks
the argument in the emitted context.

We can check the trace against the Agda declarations and the grants
against the speaker’s turns. Local assumptions remain hypothetical
unless independently established. To judge the translation and the
editors’ reading, we still need to compare them with the passage.
What in Cyril’s account of the union warrants the identification
of Mary’s child with the Word that we found in `proof-3`?
