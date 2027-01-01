# Trace a session answer

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity began with Mary. How then can
he call her Mother of God? On the editors’ reading, the title tells
us who was born of Mary. If we trace the argument back from the
title to the premises the editors draw from Cyril’s letter, we can
see where they identify Mary’s child with the Word and why the
birth remains human.

In [case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10),
C has accepted the [reading of Cyril’s second letter](../../sources/04-ephesus/README.md)
labelled `431`. When C asks `C by title`, the dialogue replies
`APPLIES  title` and shows the argument. It then gives the verdict
`SUPPORTED` on the conclusion, `theotokos(mary)`. That verdict tells
us more than the fact that the rule applies. If C’s evidence also
supported a denial of the title, the verdict would be `BOTH`.

The certificate in [Sessions.agda](../../agda/Sessions.agda) records
both parts of the verdict. The comment for line 10 in `Scope-9`
identifies `answer-29 = proof-8 , absent-9`. To see why Mary can be
called Mother of God, we can read the left half backwards.
In `proof-8`, `rule-title` combines the Word’s human birth (`proof-5`)
with his divinity (`proof-7`). The crucial step is `proof-5`, which
we first encounter in the answer to C on line 9. Mary’s child is the Word
(`proof-3`), and Mary bore the child in his humanity (`proof-4`).
So `rule-birth` lets us name the Word as the one born of Mary
while keeping the birth human.

The three premises about the child’s identity, his human birth, and
the Word’s divinity appear as `from-431-1`, `from-431-3`, and `from-431-2` in
[Councils.agda](../../agda/Councils.agda). They come from the editors’
reading of [431, Cyril II, union and birth](../../sources/04-ephesus/case.json).
The editors withhold the title as a direct premise so that we can see
both rules at work. The indexed excerpt gives us only the denial
about the origin of divinity. It cannot by itself identify Mary’s
child with the Word.

The right half of the certificate concerns a different denial.
Can C derive a denial of **Mary’s title**?
One derivation sufficed to establish the title. To exclude a derivation
of its denial, `absent-9` must account for **every possible last step**.
No book or rule in the calculus supplies that denial. Only a local
assumption (`given`) could supply it, and the only grant in `Scope-9`
is the document `431`. In `absent-9 (given ())`, the empty pattern
`()` shows that no grant in this scope can fill the place of that
local assumption.

To print the trace, run this from the repository root.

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

A **slice** isolates `Scope-9.answer-29` and its six supporting steps
(lemmas). The argument for the title needs the proof of human birth
(`proof-5`) from line 9. It can use that proof without also ruling
out a denial of human birth. So the slice keeps `proof-5` while
dropping the verdict on line 9 (`answer-28`) and its `absent-6`.
The slice imports `Councils` and checks without `Sessions`.

With Agda on PATH, run this from the repository root. It copies the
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

By default `session_slice(samples, number, module="Slice")` retains
all `Grants`, the comment, the answer, and only the lemmas needed by
either half, in declaration order with original numbering. It minimizes
neither grants nor proof length.

For [B’s OPEN question](../../sources/07-wills/dialogue.txt#L11) about
one personal will, a list of grants used in successful proofs would
be empty. Only the full context shows that answer 66 excludes both
signs under `681` alone. Its slice keeps both absence proofs and the
reasons each relevant rule fails. In answer 67 B adds `2014`, which
grants one personal will directly.

Use the one-based `AnswerTrace.number` across scopes in input order.
A line can yield zero or several judgments. Replace any consumed
iterator. The [module naming and input rules](../certificates/README.md)
apply. An invalid index (including a boolean or missing answer) raises
`ValueError`. One pass validates all rows, so even a later verdict
mismatch fails the call.

## Which argument establishes Mary’s title?

[681, Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15)
grants the title directly. Would adding it hide the argument from birth?
Starting with no books, assumptions, or readings, C takes both `431`
and `681` and asks to apply `title`. We compare two certificates for
that same answer. In the second we require the proof to end with
the rule C named.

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

Both slices say `supported`. `Direct` keeps only `681` because it uses
`from-681-6`. In `Argument`, `rule-title` leads through `rule-birth` to
three claims from `431`, so only that book remains. The
[transport theorem](../../agda/KnowledgeOrder.agda#L824-L829) explains
why adding `681` preserves the argument from `431` while leaving proof
choice to the generator. With `681` alone the ordinary question succeeds,
but requiring `title` raises `ValueError` for the missing `born(word,mary,human)`.

Why specify the rule when C already did? Substituting `C ? theotokos(mary)`
for `C by title` produces identical five-field records, down to speaker
and line number. The record tells us which conclusion C put to the
test. We need the transcript to see whether C asked for a particular
argument, and the wider letter to judge whether Cyril made it.

`require_rule` fixes only the last step. Ordinary search in a fresh
scope supplies the premises and handles the opposite sign, so lemma
numbers can change. Granting the Word’s human birth directly would
let `title` bypass `birth`.

Checking premises and matching the rule conclusion exactly to the signed
query require the selected row. Registration is checked earlier.
Here `require_rule="titel"` raises `ValueError` with
`sample 1: unknown rule 'titel'`, identifying the requested answer
before consuming any rows. Correct the key and reuse the iterator.

Choose at most one reduction. `reduce_grants=True` keeps the grants
used by either half. `minimize_grants=True` tries deleting locals,
then books, each in sorted order, preserving the verdict and any
requested application. No remaining grant can be dropped individually,
though another selection may be smaller.

## Reading the records

`session_trace(samples, module="Sessions")` validates the same finite
[rows](../certificates/README.md) as `sessions` in one pass, returning
identical source text plus immutable `AnswerTrace` records in an ordered
tuple. Invalid verdicts raise a numbered `ValueError`.

* `number`, `scope`, and `name` locate the answer. Equal sets of
  `documents` and `assumptions` share a scope even across speakers
  or intervening samples. Both sets are sorted and deduplicated.
  Repeated questions retain separate answers. `query`, `verdict` and
  `note` preserve the row text before comment formatting.
* `left` concerns the signed query and `right` its opposite. A denial
  is itself a signed claim. An absence lemma takes any derivation of
  its claim to the empty type. This constructive negation is required
  for both signs in an OPEN verdict (`unsettled` in Agda), relative
  to the selected fragment and rules.
* `lemmas` lists each reachable `LemmaTrace` once in declaration order.
  Resolve `name` within the scope. The `literal` includes its sign.
  A direct `constructor` uses a `grant` such as `read-431` or `input-1`
  (first sorted local assumption). A `rule-*` lists `premises` in
  argument order. For absence, `constructor` is `None`, `excluded` lists
  impossible local and book constructors, and each `blocked` pair names
  a rule and the absence lemma for its first impossible premise.

The trace includes reused steps but omits unused branches, alternative
proofs, and general type definitions. Sample or registry order can
change names.

`dialogue.emit(samples, path)` validates all rows, even from one-shot
iterators, before creating a fresh Agda file. A late verdict error
creates no file, and existing files are never overwritten. After closing,
it reports the answer count, including zero for an empty session.

The dialogue works forward from premises and the certificate backward
from the question. They share mappings and acyclic rules but can choose
different proofs. As the [proof guide](../../agda/README.md) explains, Agda
checks the argument in the emitted context. To check the trace, compare
its steps with the Agda declarations. To check whether the context
represents the speaker’s commitments, compare the grants with the
speaker’s turns. The translation and the editors’ reading still need
to be checked against the passage. Local assumptions remain hypothetical
unless independently established.
