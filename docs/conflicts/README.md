# Which grants suffice for a clash?

From the repository root, ask for both signs of one [typed formula](../dialogues/README.md).
Select at least one document or hypothetical assumption and give a positive work limit.

```sh
python3 -m casaubon.conflicts 'priorabsence(word)' --doc 325 --doc Arius --doc 381 --max-checks 8
python3 -m casaubon.conflicts 'count(naturalwills,two)' --doc 681 --assume 'One=count(naturalwills,one)' --max-checks 4
```

Each document contributes all its mapped grants as one unit. Repeat `--doc` for
individual case-sensitive registry keys. Repeating the same key counts once.
Repeat `--assume NAME=FORMULA` for separate hypothetical signed grants.
Use unique ASCII alphanumeric names beginning with a letter. Two names for the
same formula remain alternatives. Names label trials, never historical speakers.
There are no background books, local commitments or phrase readings. Quote
formulas containing parentheses or `!` in the shell.

## Reading the results

* The first command checks eight subsets. The sole minimal conflict is
  `doc:325, doc:Arius`. Both proofs are direct. The [local mapping](../../sources/01-nicaea/case.json)
  gives `priorabsence(word)` to [Arius, Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm)
  and its denial to [325, Closing anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm).
  Dropping 325 leaves SUPPORTED, dropping Arius leaves OPPOSED.
  [381](../../sources/03-constantinople/case.json) adds no necessary premise.
  Existence before the ages could be read as excluding prior absence, but the
  fragment keeps the two claims separate. No such rule is applied.
* The second checks four subsets. [681, Exposition, natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
  [supplies two natural wills](../../sources/07-wills/case.json). The hypothetical
  one and the rule `naturalwillsOneExcludesTwo` supply the denial. Removing
  the trial leaves SUPPORTED. Changing its axis to `personalwills` also
  removes the clash. The [counterposition](../../sources/11-counterpositions/README.md)
  tests an exact count. It supplies no quotation. Links identify the registry's
  sources. The examples use local mappings only.

These are pooled contexts. Intersecting separate closures would answer a
different question. For a control, use the first domain with query
`count(naturalwills,two)`. The full result is OPEN within this fragment even
though prior absence clashes. A signed denial is a grant or deduction.
Failure to derive a sign supplies neither its denial nor a constructive
proof of impossibility.

## Limits and verification

Subsets run in increasing size, with document keys sorted first and trial
names sorted second. Each costs one graph construction, including the empty
set. A complete search of n units takes 2^n checks. Memory can also grow
exponentially. A limit of 3 on the second command stops before the pair.
INCOMPLETE leaves the full verdict unknown. An empty partial list cannot
rule out a conflict. Both complete and partial reports exit successfully.
Invalid input exits with code 2.

Each result gives one proof per sign, query first, preferring grants to rules.
A rule at either root makes the clash rule-mediated. Use `--json` for nested
proofs, deletion verdicts under `without`, and the search fields `checked`,
`max_checks`, `truncated` and `full_status` (null when incomplete).
The proof leaves carry registry locators and URLs or a separate assumption name.

Every one-member deletion was checked in the preceding size layer. Adding
grants preserves existing proofs under these rules. If a proper subset proved
both signs, a one-member deletion containing it would also prove both.
Thus every reported set is inclusion-minimal even at cutoff. Different minimal
sets can have different sizes.

Run `python3 -B -m unittest tests.test_conflicts` to compare the
[provenance graph](../../casaubon/provenance.py) search against independent
[dialogue closure](../../casaubon/dialogue.py) over every subset of the test
domains. The tests check every proof step against the shared registry and rules.
The search adds no Agda certificates. [Agda checks emitted contexts](../../agda/README.md),
and the historical readings remain open to review.

## Which grounds support each side?

Look up the Greek phrase and ask for up to one pair per minimal conflict.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon.conflicts 'priorabsence(word)' \
  --doc 325 --doc Arius --doc 381 --max-checks 8 --max-pairs 1
```

The [catalog](../../sources/catalog.json) gives “πρὶν γεννηθῆναι οὐκ ἦν”
and the gloss “Before he was begotten he was not.” The surrounding
condemnation supplies the sign in the [325 mapping](../../sources/01-nicaea/case.json).
Reading the excerpt as a mention alone would leave only Arius's support.
See the passage links and dialogue replay below. The eight checks give one
pair, with no shared documents, URLs or direct grants.

```python
from casaubon.conflicts import analyze

r = analyze("priorabsence(word)", docs=["325", "Arius", "381"],
            max_checks=8, max_pairs=1)
row, = r["conflicts"]
pair, = row["pairs"]
assert pair["query"]["members"] == ["doc:Arius"]
assert pair["opposite"]["members"] == ["doc:325"]
assert pair["shared_urls"] == [] and not row["pairs_truncated"]
```

Each side gives an inclusion-minimal set of whole documents and hypothetical
trials, plus one `proof` built from that set alone. A signed negative query
comes first when requested. The original `proofs` still describe the pooled
conflict and may select different routes. Compare the paired trees at three
levels, also available with `--json`:

* `shared_urls` intersects exact registry URLs. For instance,
  [431 and Cyril12](../../sources/04-ephesus/case.json) link to the same
  page even though their keys and locators differ.
* `shared_documents` intersects document keys, even when different premises
  come from the same document.
* `shared_grants` lists the common direct leaves by key and signed claim,
  including locator and URL. Repeated leaves count once. Rules and
  hypothetical assumptions supply no document links. These comparisons
  concern the displayed proofs only. Catalog excerpt URLs are separate.

Every smaller subset has already been checked. A ground qualifies when it
derives its sign and every single deletion loses that sign. Any two opposing
grounds inside a minimal conflict must cover it together, since their union
already derives both signs. Pairs follow subset order, query side first,
then opposite side within each query ground.

Use a positive integer for `--max-pairs` in query mode only. Omit it for
the original output. It works with `--explain-pooling`. The search caches
one tree per minimal ground per sign without additional graph checks.
Memory can grow exponentially. Each conflict filters these grounds and
emits at most the requested number of pairs. `pairs_truncated` flags further
pairs for that conflict independently of the subset limit. At six checks
in this example the conflict and its only pair are already known, while
the full context remains unchecked. Run
`python3.12 -B -m unittest tests.test_conflict_paths` for independent closure
checks and synthetic overlap examples.

## Which whole documents could we drop?

Start with the two Greek occurrences of οὐκ ἦν. Then search for ways to
clear **all** clashes in the pool while retaining 381.

```sh
python3.12 -B -m casaubon catalog 'ουκ ην'
python3.12 -B -m casaubon.conflicts --repairs --doc 325 --doc Arius --doc 381 --protect 381 --max-checks 3
```

In the [local catalog](../../sources/catalog.json),
[Arius, §4 opening clause](https://www.fourthcentury.com/urkunde-1/)
ends a list of alternatives with “οὐκ ἦν”. The local gloss ends “he was
not.” The mapping selects the first alternative, before generation.
[325, closing anathemas, second reported proposition](https://www.fourthcentury.com/urkunde-24/)
has “πρὶν γεννηθῆναι οὐκ ἦν”, glossed “Before he was begotten he was not.”
The editorial denial depends on the condemnation surrounding that quotation.
Treating the excerpt alone as a mention without a grant would remove the
clash. The search uses the direct signed grants and registry locators above.
External editions were not consulted.

Check the initial pool in a fresh `python3.12 -B dialogue.py` session with
no readings, commitments or documents. These are separate legal trials.

```text
use 325 Arius 381
A ? priorabsence(word)
use Arius 381
A ? priorabsence(word)
use 325 381
A ? priorabsence(word)
```

Expect BOTH, SUPPORTED and OPPOSED in order. For a reduced replay keep
only the first two lines and omit 381 from the first line. BOTH remains.
The search keeps 381 throughout. It finds two hypothetical repairs,
dropping 325 or dropping Arius. Dropping both would give OPEN on this
question but already contains a repair. These choices convey no ranking
of sources. For withdrawals of individual grants on one question see
[retractions](../retractions/README.md).

Omit the positional query in repair mode. Repeat `--protect` for selected
`--doc` keys that must stay. All `--assume` trials stay fixed too. For
example, the hypothetical one-will count below clashes with both documents
through the exact-count rules. Only dropping both clears every clash.

```sh
python3.12 -B -m casaubon.conflicts --repairs --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3 --json
```

The Python API returns the same fields as JSON. Change the protection
to keep 325 and try the first two candidates.

```python
from casaubon.conflicts import repairs

r = repairs(docs=["325", "Arius", "381"], protected=["325"], max_checks=2)
assert r["baseline"] == ["priorabsence(word)"] and r["truncated"]
assert r["repairs"] == [{"drop": ["Arius"], "keep": ["325", "381"]}]
```

### Why does each document have to go?

Add `--explain` to a repair search to restore each dropped key separately
to that row's `keep` list. Protected documents and hypothetical grants stay
in place. Each trial starts again from the same survivors.

```sh
python3.12 -B -m casaubon.conflicts --repairs --explain --doc 681 --doc 2014 --assume 'One=count(naturalwills,one)' --max-checks 3
```

The only repair drops both documents. Restoring either alone gives BOTH
for `count(naturalwills,one)` and `count(naturalwills,two)`. Each document
directly grants two natural wills in the [local mapping](../../sources/07-wills/case.json).
The hypothetical trial supplies one. Each exact count implies the denial
of the other. The one **personal** will in
[2014, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
is on a separate axis. Changing the trial to that reading clears both
clashes without dropping anything.

With `--json` or Python's `repairs(..., explain=True)`, each repair gains
a `restored` mapping from dropped keys to sorted lists of all claims with
both signs. An empty drop gives `{}`. A restoration undoes one deletion,
so a clash must return by inclusion minimality, even in a truncated report.
This explains necessity within that repair. Other repairs may keep the key.

### Repair search limits

* Explanations cost one additional closure per dropped key per reported
  repair, at most `n * checked` for n unprotected keys. The example adds
  two closures. They leave `checked`, `max_checks` and truncation unchanged.
  Without the option there is no extra closure or `restored` field.
* Two initial closures are outside the positive budget. A clash-free
  `baseline` gives one empty drop, even for an empty pool. If the protected
  documents and fixed assumptions alone clash, `unavoidable` lists those
  claims. Every allowed survivor pool contains their proofs. No repair
  exists, even if other clashes could be removed.
* Otherwise count nonempty drop sets by size and then key. At limit 1
  in the Python example only dropping 381 was tried. An empty list with
  `truncated` true leaves the search unresolved. Limit 3 finishes it.
  The bound is 2^n − 1 candidates for n distinct unprotected keys.
  Time and output can grow exponentially.
* Supersets of a known repair count toward `checked` but need no closure.
  For each other candidate, recompute pooled [closure](../../casaubon/dialogue.py)
  from the kept documents and fixed trials. Every smaller subset has
  already been considered, so no reported drop contains a successful
  proper subset. This is inclusion minimality. Search continues past
  the minimum size, even when a singleton succeeds.

Run `python3.12 -B -m unittest tests.test_local_conflicts` for fresh survivor
checks, including a synthetic duplicate attribution that produces repairs
of different sizes. These simulations change no grants or certificates.
