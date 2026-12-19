# Which direct grants would have to be withdrawn?

Start at the repository root. Find Leo's Latin phrase, then ask which
hypothetical withdrawals change the verdict on human suffering.

```sh
python3.12 -B -m casaubon catalog crucifixus
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 31
```

The [catalog](../../sources/catalog.json) transcribes “Et rursum Filius
Dei crucifixus dicitur ac sepultus” at [leo-cross, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum).
The local gloss reads “And again the Son of God is said to have been
crucified and buried.” The editorial reading identifies the Son with the
Word and takes the human respect from the surrounding contrast. The
[case mapping](../../sources/04-ephesus/case.json) grants crucifixion.
The [rule](../../casaubon/corpus.py) `cross` infers suffering. Reading
“is said” as mere report would remove Leo's grant from both withdrawal
sets below while leaving the full verdict SUPPORTED. Only local excerpts
and mappings were consulted. External links identify the cited sources.

## Replay the baseline

In a fresh `python3.12 -B dialogue.py` session with no initial documents,
local grants or readings, enter

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

The first question is AMBIGUOUS. For a reduced replay delete that question
and keep the other three lines. Both runs give SUPPORTED on the flesh
reading. The dialogue shows Cyril's direct proof. The search also follows
the two rules and keeps every attribution, numbered here as in the report.

| Grant numbers | Document and locator | Route |
| --- | --- | --- |
| 1, 2 | [431](https://www.papalencyclicals.net/councils/ecum03.htm), Cyril II, union and birth / Cyril II, suffering | `sameperson(child,word)` and `suffered(child,human)` together enable `passion`. |
| 3, 4 | [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12 | `crucified(word,human)` enables `cross`. The separate grant `suffered(word,human)` answers directly. |
| 5 | [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph | A second attribution of crucifixion also enables `cross`. |

Removing 3 alone leaves 5 intact. To reach OPEN, withdraw **1, 3, 4, 5**
or **2, 3, 4, 5**. Restoring any one member restores support. All other
mapped grants stay in the pool. The trials leave documents and sessions
unchanged. Pooling allows premises from different documents to combine.
[Comparison](../dialogues/README.md#choosing-the-documents) intersects
the consequences derived separately.

## A signed question with BOTH

```sh
python3.12 -B -m casaubon.retractions '!priorabsence(word)' \
  --doc Arius --doc 325 --max-checks 3 --json
```

The [mapping](../../sources/01-nicaea/case.json) gives the denial to
[325, Closing anathemas §2](https://www.papalencyclicals.net/councils/ecum01.htm)
and the affirmation to [Arius, Church History I.4, close of letter](https://www.newadvent.org/fathers/27021.htm).
Both signs follow initially. Withdrawing the denial leaves the signed query
OPPOSED. Withdrawing the affirmation leaves it SUPPORTED. Removing both
gives OPEN, but either singleton already changes the verdict. Inferring a
denial from `beforeages(word)` would make the first withdrawal ineffective.
The current fragment keeps those claims separate.

The Python function returns the same data as JSON. Try a smaller budget.

```python
from casaubon.retractions import analyze

r = analyze("!priorabsence(word)", docs=["Arius", "325"], max_checks=1)
assert r["baseline"] == "both" and r["checked"] == 1 and r["truncated"]
first = r["solutions"][0]
assert first["status"] == "opposed"
assert first["remove"][0]["locator"] == "Closing anathemas §2"
```

## Scope and limits

* Supply a typed signed query and repeat `--doc` for case-sensitive keys.
  Repeated keys count once. The API also accepts an empty document list.
  There are no implicit grants, readings or aliases. Invalid CLI input
  exits with code 2. Both complete and truncated reports exit successfully.
* Each `eligible` row identifies a document, signed claim, locator and URL.
  The registry permits a claim only once per document. Different claims
  at one locator remain separate. A [provenance graph](../provenance/README.md)
  supplies every enabled route to either sign. Removing grants can only
  disable routes, so a grant outside these routes cannot be necessary.
* Try nonempty withdrawals by size, then by document key and claim.
  Filter attributions before pooling identical surviving claims. Compute
  fresh forward closure for every trial. A lost sign stays lost under
  further withdrawals. Hence any smaller successful subset would make
  some one-member restoration successful too. Each restoration was checked
  earlier, including the free baseline. Every reported set is inclusion-minimal
  even at cutoff. Sets may have different sizes.
* For n eligible grants, completion costs 2^n − 1 trials. Time, memory and
  output can grow exponentially. `max_checks` defaults to 4096 and accepts
  nonnegative integers. TRUNCATED (`truncated: true` in JSON) means trials
  remain. Increase the limit before treating an empty list as conclusive.
  An OPEN baseline has no eligible grants and completes even at zero.
* OPEN concerns this fragment alone. A signed denial differs from a
  constructive proof of non-derivability. [Agda](../../agda/README.md)
  checks emitted contexts. These hypothetical trials emit no certificates.

Run `python3.12 -B -m unittest tests.test_retractions` for the examples and cutoffs.
