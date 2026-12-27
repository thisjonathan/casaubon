# Trace a session answer

Run this from the repository root to follow [case 04, line 10](../../sources/04-ephesus/dialogue.txt#L10)
into [Sessions.agda](../../agda/Sessions.agda).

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
Search within that scope for `answer-29 = proof-8 , absent-9`. Follow
`proof-8` through `rule-title` to `proof-5` and `proof-7`. The former
uses `rule-birth` and already serves the preceding question. Look up
`from-431-1`, `from-431-3` and `from-431-2` in [Councils.agda](../../agda/Councils.agda)
and compare [431, Cyril II, union and birth](../../sources/04-ephesus/case.json).
The editors leave the title out of the direct grants to expose the argument.
Granting it directly would bypass both rules for this answer.

## Check one answer on its own

From the repository root, use a fresh directory for the slice and Agda
cache. This example copies the checked-in kernel and needs Agda on PATH.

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

Expect `Scope-9.answer-29` and six lemmas, including the reused `proof-5`.
The earlier `answer-28` and its `absent-6` are unnecessary. The module imports
`Councils` and can be checked without `Sessions`.

`session_slice(samples, number, module="Slice")` returns source text. Use
the one-based `AnswerTrace.number` from the same ordered input, counting
judgments across all scopes. A transcript line can yield zero or several
judgments. Use a fresh iterator if a trace already consumed the rows.
The [module naming and input rules](../certificates/README.md) apply.
An invalid index (including a boolean or a missing answer) raises
`ValueError`. The generator validates the entire finite input once, so
even a later verdict mismatch fails the call.

By default, slicing reduces the output only. It keeps the complete grant context,
the selected comment and answer, and exactly the lemmas reachable from
either sign in declaration order. Gaps in numbering preserve references
to the full session. This does not minimize grants or search for a shorter
proof. For example, answer 66 keeps both absence proofs and their rule
blockers for [B's OPEN question](../../sources/07-wills/dialogue.txt#L11)
under 681 alone. Answer 67 also grants 2014 and supports the same question.

## Which argument establishes Mary’s title?

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity took its beginning from Mary.
How, then, can Mary be called Mother of God? The [reading of the second
letter](../../sources/04-ephesus/README.md) identifies her child with the
Word. That identity lets `birth` attribute the child’s **human** birth to
the Word. Together with the Word’s divinity, this gives `title` its two
premises. A reader who also accepts [681, Exposition, following the five
synods](../../sources/07-wills/case.json#L8-L15) can bypass the whole
argument because that fragment grants the title directly.

This constructed exchange starts with no books, assumptions or readings.
The first move gives C both fragments. The second asks for the inference.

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

Both answers are supported. `Direct` keeps only 681 because its proof
uses `from-681-6`. In `Argument`, following `rule-title` back through
`rule-birth` leads to three clauses of 431, so only that book remains.
With 681 alone the ordinary question still succeeds, but requesting `title`
raises `ValueError` for the missing `born(word,mary,human)`. The
[transport theorem](../../agda/KnowledgeOrder.agda#L824-L829) explains
why adding 681 to 431 preserves Cyril’s reconstructed argument. It leaves
the choice between available proofs to the generator.

`require_rule` takes a registered rule key whose conclusion matches the
signed query exactly. A misspelling such as `require_rule="titel"` raises
`ValueError` with `sample 1: unknown rule 'titel'` in this example.
The number identifies the requested answer. The generator checks the key
before consuming any rows, so the caller can correct it and reuse the
iterator. Checking the conclusion and premises requires the selected row.

Only the last step is fixed. Premises and the opposite sign use ordinary
search in a fresh scope, so lemma numbers can change. For example, a direct
grant of the Word’s human birth would let `title` proceed without `birth`.
`reduce_grants=True` follows the leaves of both obligations, while
`minimize_grants=True` tries deleting locals and then books in sorted
order, preserving both the verdict and the requested application. These
options are mutually exclusive. Inclusion minimality allows other, smaller
solutions.

Replacing the second move with `C ? theotokos(mary)` produces the same
five fields, down to the speaker and line number. The caller therefore
chooses which argument to exhibit. Agda checks that argument in the emitted
context. Establishing which move the speaker made requires the transcript,
and attributing the argument to Cyril requires a reading of the letter.

## Reading the records

`session_trace(samples, module="Sessions")` consumes the same finite
[rows and validation rules](../certificates/README.md) as `sessions` once.
It returns the identical source string and a tuple of immutable `AnswerTrace`
records in input order. Invalid verdicts still raise a numbered `ValueError`.

`dialogue.emit(samples, path)` accepts the same finite iterables, including
one-shot iterators. It validates the whole session before opening a fresh
Agda file. If a later verdict fails, the destination remains absent.
An existing file is never overwritten. After the file closes, the notice
reports the number of validated answers, including zero for an empty session.

* `number` is the one-based sample index. `scope` and `name` locate the
  declaration inside the chosen module. `documents` and `assumptions` are
  sorted and deduplicated. Equal grants share a scope even across speakers
  or intervening samples. Repeated questions retain separate answers.
  `query`, `verdict` and `note` preserve the row text before comment formatting.
* `left` names the obligation for the signed query and `right` for its opposite.
  A proof of a denial derives a signed claim. An absence lemma maps any
  derivation of its literal to the empty type. OPEN (`unsettled` in Agda)
  requires two absence lemmas within this fragment.
* `lemmas` contains each reachable `LemmaTrace` once in declaration order.
  Resolve its `name` within the scope. Its `literal` includes the sign.
  A direct `constructor` uses a `grant` such as `read-431` or `input-1`
  (first sorted local assumption). Applied `rule-*` constructors use
  `premises` in argument order. For absence, `constructor` is `None`.
  `excluded` lists impossible local and book constructors. Each `blocked`
  pair names a rule and the absence lemma for its first impossible premise.

The trace covers explicit proof dependencies, including reused declarations.
It omits unused search branches, alternative proofs and general type definitions.
Keep the whole Grants context when inspecting absence. A list of used grants
alone cannot reconstruct it. Names can change with sample or registry order.
Local assumptions are hypothetical unless independently established.
Forward closure and backward search share mappings and acyclic rules and can
select different witnesses. Agda checks the emitted contexts. It does not
validate the trace, transcript attribution, translations or historical readings.
See the [proof guide](../../agda/README.md) for verification.
