# Which extra grants would suffice?

Run from the repository root with Python 3.10 or newer. Start with the
[Nestorius mapping](../../sources/04-ephesus/case.json) and offer three
possible local grants.

```sh
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(word,mary,human)' --candidate 'born(child,mary,human)' \
  --candidate 'sameperson(child,word)'
```

The baseline is **OPEN**. The reply already supplies `god(word)`. There are
two inclusion-minimal ways to get the title.

* Add `born(word,mary,human)` and apply `title`.
* Add both `born(child,mary,human)` and `sameperson(child,word)`. Apply
  `birth` and then `title`. Removing either addition leaves the query open.

The longer answer matters even though a smaller one exists. Neither set
contains the other. These are **hypotheses**. No grant is written back to a
document or session.

## Inputs and results

The positional argument is the requested signed formula. Repeat `--doc` for
individual document keys, `--local` for fixed initial grants and
`--candidate` for possible additions. Each list defaults to empty. Use typed
formulas throughout, including `!` for a denial. Resolve phrases such as
“God suffered” to a subject and respect before searching. All inputs are
checked even when the target already follows. The search pools the selected
grants before closing them. To compare witnesses separately, run once per
document.

```sh
# Two routes through cross and passion. Add --max-checks 1 to see a partial answer.
python3 -B -m casaubon.completions 'suffered(word,human)' --doc Nestorius \
  --candidate 'crucified(word,human)' --candidate 'sameperson(child,word)' \
  --candidate 'suffered(child,human)' --json

# Already supported through birth and title. The only solution adds nothing.
python3 -B -m casaubon.completions 'theotokos(mary)' --doc 431

# No solution. The child's birth alone lacks identity. The target is excluded.
python3 -B -m casaubon.completions 'theotokos(mary)' --doc Nestorius \
  --candidate 'born(child,mary,human)' --candidate 'theotokos(mary)'

# A denial starts OPPOSED. Either alternative natural count yields BOTH.
python3 -B -m casaubon.completions '!count(naturalwills,one)' \
  --local 'count(naturalwills,one)' --candidate 'count(naturalwills,two)' \
  --candidate 'count(naturalwills,three)' --candidate 'count(personalwills,two)'
```

The first command starts OPEN. Either crucifixion alone or identity plus
the child's suffering suffices. In the last command the personal count has
no effect on natural counts. A new proof of the requested sign can coexist
with a proof of its opposite. The analyzer retains both, reports all clashes
by unsigned atom and never infers unrelated claims from a clash.

The Python entry point returns the same data as `--json`.

```python
from casaubon.completions import analyze

report = analyze("theotokos(mary)", ["sameperson(child,word)"],
                 local=["born(child,mary,human)", "god(word)"], docs=(), max_checks=1)
assert report["baseline"]["status"] == "open"
assert report["solutions"][0]["without"] == {"sameperson(child,word)": "open"}
assert not report["truncated"]
```

This pools the initial commitments in [case 10](../../sources/10-premises/dialogue.txt).
Each branch starts from those same commitments. The report records the
`target`, `documents`, `local`, normalized `candidates`, and `eligible`
search pool. Both `baseline` and each solution give a lowercase `status`,
`clashes` and `proof` lines keyed by available sign. Each solution also gives
the sorted `add` list and `without` verdicts for individual deletions. A
solution with `add: []` means the baseline already proves the sign, including
when both signs hold. An empty `solutions` list establishes absence of a
solution only when `truncated` is false.

## Search and limits

1. Compute [closure](../../casaubon/dialogue.py) on the documents and fixed
   locals. Follow every [rule](../../casaubon/corpus.py) backwards from the
   requested sign, stopping at already established signs. Visit each shared
   subgoal once. Only missing premises on these paths can be necessary in a
   new proof. Intersect them with the caller's candidates, removing duplicates
   and the requested sign itself after parsing. Existing grants stay in force.
2. Try nonempty subsets by increasing size, then lexicographically. Each
   trial calls `close()` with just those additions and the original context.
   The proof trace shows one derivation per available sign. The search finds
   sets of grants, so multiple derivations using the same set share an answer.
3. Keep a successful set exactly when every one-grant deletion failed to
   prove the sign. Each deletion already has a closure verdict from a smaller
   trial or the baseline. Adding grants never removes a derivation. If any
   proper subset worked, some one-grant deletion containing it would work too.
   This makes each reported set minimal even at a cutoff.

For *n* eligible grants there are at most 2^*n* − 1 nonempty trials.
`--max-checks` defaults to 4096 and accepts nonnegative integers. The baseline
is free. `checked` counts nonempty trials, including supersets. If the next
trial would exceed `max_checks`, the report marks `truncated` true. With zero
budget an empty pool is still complete. Increase the limit to finish an
incomplete search. OPEN and exhausted searches concern only the chosen
fragment. A signed denial is a claim. Constructive impossibility would
require a separate proof. These Python trials emit no Agda certificates.

## Reading the example

The [local account of Ephesus](../../sources/04-ephesus/README.md) identifies
[the two letters](https://www.papalencyclicals.net/councils/ecum03.htm).
Under `Nestorius`, “Reply on impassibility and the Marian title” grants
`god(word)`, `christotokos(mary)`, `!suffered(word,divine)` and
`!born(word,mary,divine)`. Treating preference for Christotokos as an
explicit denial of Theotokos would change OPEN to OPPOSED and both
successful trials to BOTH. The mapping leaves that denial out. Under
`431`, “Cyril II, union and birth” supplies identity, deity and the child's
human birth. Granting the title directly would hide those steps in the trace.
These readings use local mappings only. The linked edition was not consulted.
