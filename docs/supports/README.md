# Which documents suffice for each sign?

Start in the repository root. Find the Latin phrase, then ask which sets
of documents suffice for human suffering under the checked-in readings.

```sh
python3.12 -B -m casaubon catalog 'crucifixus'
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8
```

The [catalog](../../sources/catalog.json) entry
[leo-cross](https://la.wikisource.org/wiki/Epistola_ad_Flavianum), V, opening
paragraph, transcribes “Et rursum Filius Dei crucifixus dicitur ac sepultus”.
Its local gloss reads “And again the Son of God is said to have been crucified
and buried.” The [mapping](../../sources/04-ephesus/case.json) identifies
the Son with the Word and uses the surrounding contrast to select the human
respect. Neither the transcription nor the gloss supplies a grant on its own.

Eight subsets give three minimal sets for the query and none for its denial.
Each singleton works even after removing both other documents.

| Set | How to replay the result |
| --- | --- |
| [431](https://www.papalencyclicals.net/councils/ecum03.htm) | Cyril II, union and birth, grants identity. Cyril II, suffering, grants the child's human suffering. Apply `passion` to both. |
| [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm) | Twelve Anathemas, 12, grants both human suffering and crucifixion. Use the first directly or apply `cross` to the second. |
| [Leo28](https://www.newadvent.org/fathers/3604028.htm) | Letter 28 to Flavian, V, opening paragraph, grants only `crucified(word,human)`. Apply `cross`. |

Reading “is said” as mere report would remove Leo's singleton. Granting
suffering directly as well would add a route to the same set. Both changes
would leave the full pool SUPPORTED. See the [competing readings](../../sources/04-ephesus/README.md#god-suffered).
Only local entries and mappings were consulted. All external links are references.

## Follow direct grants to excerpts

Add `--excerpts` to see catalog IDs and languages under each document step.
Look up an ID offline to read the transcription, local gloss and editorial reading.

```sh
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 8 --excerpts
python3.12 -B -m casaubon catalog leo-cross
python3.12 -B -m casaubon catalog cyril-cross
```

* **Leo28** links `leo-cross` (la) to `crucified(word,human)` alone.
  Follow the premise of `cross` to reach that excerpt. The rule infers suffering.
* **Cyril12** links [cyril-cross](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
  (grc), Anathema 12, to both direct grants. The separate inference by
  `cross` carries no excerpt even though its conclusion also has a direct grant.
* **431** shows `no linked excerpt` for both `sameperson(child,word)` and
  `suffered(child,human)`. The mapping still grants both, so `passion` still
  succeeds. [Coverage](../coverage/README.md) measures explicit catalog links.
  Document support depends on the grants and rules.

Combine `--excerpts` with `--json` or use the equivalent Python option.

```python
from casaubon.supports import analyze

q = "suffered(word,human)"
r = analyze(q, docs=["431", "Cyril12", "Leo28"], max_checks=8, excerpts=True)
leo = r["supports"][q][2]["graph"]
assert leo["crucified(word,human)"][0]["excerpts"][0]["id"] == "leo-cross"
assert "excerpts" not in leo[q][0]
```

Each document step gains an `excerpts` list in catalog order, matched by
document key and exact signed grant. Each reference gives `id`, `language`,
`work` and the catalog `locator`. The step keeps its own document locator and
URL. An empty list means no link. Rule steps omit the field. The option
validates the full local catalog once and leaves the subset budget unchanged.
Omit it for the original report without catalog lookup.

## Check the reading in a dialogue

In a fresh `python3.12 -B dialogue.py` session with no grants or readings,
try this transcript.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

The first question is AMBIGUOUS. The second is SUPPORTED directly by
Cyril12. To replay the reduced Leo context, start fresh and enter

```text
use Leo28
A read suffering flesh
A ? God suffered
```

The answer stays SUPPORTED through `cross`. Removing the document leaves
the resolved question OPEN within this fragment. The search pools all
direct grants of each selected subset before inference. To intersect
separately derived claims use [comparison](../dialogues/README.md#choosing-the-documents).

## Opposing evidence and JSON

```sh
python3.12 -B -m casaubon.supports '!priorabsence(word)' \
  --doc Arius --doc 325 --max-checks 4 --json
```

The full pool yields BOTH. [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2, suffices for the denial.
[Arius](https://www.newadvent.org/fathers/27021.htm), Church History I.4,
close of letter, suffices for the affirmation. The [Nicene mapping](../../sources/01-nicaea/case.json)
keeps existence before the ages separate from prior absence. Hypothetically
inferring a denial from the former would make Arius alone yield BOTH.
A signed denial differs from a constructive proof ruling out derivations.
[Agda](../../agda/README.md) checks emitted contexts. These searches emit no certificates.

The Python API returns the same report as JSON.

```python
from casaubon.supports import analyze

q = "!priorabsence(word)"
r = analyze(q, docs=["Arius", "325"], max_checks=4)
assert r["full_status"] == "both"
assert [s["documents"] for s in r["supports"][q]] == [["325"]]
assert r["supports"][q][0]["graph"][q][0]["locator"] == "Closing anathemas §2"
```

Each key under `supports` is a signed formula, query first. Each row gives
one minimal document set and its [provenance graph](../provenance/README.md).
Start at the sign and choose any listed step. Check a document step against
its locator and URL in the mapping, or look up the named [rule](../../casaubon/corpus.py)
and recursively prove every listed premise in order. Shared premise keys
store alternatives once. The text prints premises first. Graphs retain all
routes within each minimal set without expanding combinations into trees.

## Bounds and completeness

* Supply a typed formula, at least one repeated `--doc` option and a positive
  integer `--max-checks`. Each key selects one entire document. Keys are
  case-sensitive, deduplicated and sorted. The API also accepts `docs=[]`
  to check just the empty baseline. No aliases, local grants or implicit
  readings apply. Invalid CLI input exits with code 2.
* Each subset costs one check, including the empty set. Visit subsets by
  size, then lexicographically. In each sign's list reject a set containing
  an earlier result. Every proper subset came earlier, and every successful
  proper subset contains a minimal one. Thus reported sets remain minimal
  even at cutoff. Different sizes can coexist.
* A complete search takes 2^n checks for n distinct keys. Time and output
  can grow exponentially. With limit 2 in the Nicene example, only the empty
  set and 325 are checked. `truncated` is true, `full_status` is null and
  Arius remains untested. Increase the limit to finish. An empty list then
  means no support for that sign in this pool. The current rules require
  premises, so the empty baseline alone proves neither sign.

Run `python3.12 -B -m unittest tests.test_supports` to compare the results
with independent forward closure, including a hypothetical split of the
two premises of `passion` across documents.
