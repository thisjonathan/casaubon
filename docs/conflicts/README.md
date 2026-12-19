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
