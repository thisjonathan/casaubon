# Compare readings of a phrase

From the repository root, put the phrase in quotes and supply one or more
case-sensitive document keys. Each key gets a separate comparison. Repeating a
key keeps its first position. No documents are pooled.

```sh
python3 -m casaubon.readings 'one will' 681 2014
python3 -m casaubon.readings 'one nature' 553 --reading union
python3 -m casaubon.readings '!God suffered' 431 Nestorius Cyril12 Leo28 --json
python3 -m casaubon.readings 'one hypostasis' 362 Tert25
```

Use `python3 dialogue.py --language` for registered phrases and senses and
`python3 -m casaubon list` for keys. Case and extra whitespace in a phrase
are ignored. Use a single leading `!` to ask about the denial. Unknown phrases
(including raw formulas), unavailable readings and unknown keys give an error
on stderr and exit 2. Use `python3 -m casaubon source` for a raw formula.

## Read the results

The first command returns **AMBIGUOUS** and shows both alternatives.

| Reading | Signed question | 681 | 2014 |
| --- | --- | --- | --- |
| natural | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| personal | `count(personalwills,one)` | OPEN | SUPPORTED |

The [case 07 mapping](../../sources/07-wills/case.json) grants two natural
wills under both the Exposition on natural volitions and Cairo §8. The exact
count rule excludes one on that same axis. Only Cairo §8 supplies the personal
count. In the [dialogue](../../sources/07-wills/dialogue.txt), B adds Cairo
to the shared council. The table instead shows what Cairo supplies alone.

Without a choice, even a single supported alternative leaves the phrase
ambiguous. Passing `--reading union` marks that row as selected and changes
the header to **RESOLVED**. All rows remain visible. Under
[553](../../sources/06-one-nature/README.md), the weak union reading follows
from union without fusion or division. The fusion reading meets a direct
denial and the numerical reading meets a denial inferred from two natures.

Each verdict concerns the signed question in its own fragment. **SUPPORTED**
has a proof of the question, **OPPOSED** a proof of the opposite, **BOTH**
has both and **OPEN** has neither. The display follows each available sign
through rules to document grants. A signed denial differs from a constructive
proof of nonderivability. The table computes forward closure and emits no new
[Agda certificates](../../agda/README.md).

## Trace a grant to an excerpt

Run these comparisons offline from the repository root.

```sh
python3 -m casaubon.readings '!God suffered' Cyril12 Leo28 --reading flesh --with-passages
python3 -m casaubon.readings 'one will' 681 --with-passages
```

Both documents in the first comparison oppose the denial
`!suffered(word,human)`. Follow the positive proof under each document key.

| Document and passage | Words in the [catalog](../../sources/catalog.json) | Where the proof uses them |
| --- | --- | --- |
| `Cyril12`, Anathema 12, `cyril-cross` | παθόντα σαρκὶ | The direct grant is `suffered(word,human)`. Cyril also grants crucifixion, so another route exists. The table keeps one proof per sign. |
| `Leo28`, Letter 28, V, opening paragraph, `leo-cross` | crucifixus dicitur | The only grant is `crucified(word,human)`. The rule `cross` derives suffering from it. |

The [local readings](../../sources/04-ephesus/README.md#god-suffered) take
flesh as the human respect and Leo's “is said” as an attribution. Treating
it as a report alone would leave the flesh question open for Leo. The excerpt
mappings do not establish the [inference rule](../../casaubon/corpus.py).
The command prints edition links without fetching them. The linked editions
were not consulted here.

In the second comparison, **No linked transcription** means the grant of
two natural wills still counts against one natural will. The personal
reading is **OPEN** because neither sign follows in the 681 fragment.

## Python and JSON

```python
from casaubon.readings import reading_table

table = reading_table("one will", ["681", "2014"], reading="personal")
for row in table["rows"]:
    for cell in row["cells"]:
        print(row["sense"], row["claim"], cell["document"], cell["verdict"])
```

The function takes a single key or an iterable of keys and raises `ValueError`
for invalid choices. The UTF-8 `--json` object has the same structure as its
return value. It includes the normalized `phrase`, reading `key`, ordered
`documents`, lexical `status` (`ambiguous` or `resolved`), `reading` (null
when omitted) and `rows` in registry order. Each cell also contains `proofs`,
one tree per available sign, question first. A tree has `claim`, `origin`
and nested `premises`. An open cell has an empty proof list.

```python
from casaubon.readings import reading_table

table = reading_table("!God suffered", ["Cyril12", "Leo28"],
                      reading="flesh", with_passages=True)
flesh = next(row for row in table["rows"] if row["sense"] == "flesh")
cyril, leo = (cell["proofs"][0] for cell in flesh["cells"])
print(cyril["passages"][0]["id"])                 # cyril-cross
print(leo["premises"][0]["passages"][0]["id"])    # leo-cross
```

With `with_passages=True` or `--with-passages --json`, only direct proof
leaves gain a `passages` list. It includes every match in catalog order
for the cell's document and the leaf's exact signed grant. Each entry gives
`id`, `language`, `locator`, `url`, the original `excerpt`, a local `gloss`
and the editorial `reading`. An empty list means no linked transcription.
By default the table skips the catalog and omits this field.

## Which questions change when the readings change?

Use `reading_delta` from Python to hold one document fixed and vary the
readings. Pass the original question bodies, without speaker names or `?`.

```python
from casaubon.readings import reading_delta

questions = ["one will", "count(naturalwills,two)", "one nature"]
for row in reading_delta(questions, "681", {"will": "natural"}, {"will": "personal"}):
    print(row["position"], row["question"], row["left"], row["right"])

print(reading_delta(["one will"], "681", {}, {"will": "personal"}))
print(reading_delta(["one nature"], "553", {"nature": "fusion"}, {"nature": "number"}))
```

Only position 1 changes in the first comparison. Under the
[681 Exposition](../../sources/07-wills/case.json), `count(naturalwills,one)`
is **OPPOSED** and `count(personalwills,one)` is **OPEN**. The explicit
formula stays fixed and both sides leave “one nature” ambiguous. In the
second comparison the left side has `ambiguous=True` and both `claim` and
`verdict` are `None`. The right side has a resolved claim and verdict
`open`. Adding Cairo §8 as in case 07 would change the evidence. To inspect
Cairo alone, repeat the call with document `"2014"`.

The last comparison keeps **two different claims with the same verdict**.
[553, anathemas 7–8](../../sources/06-one-nature/case.json) grants
`!fusion` directly. The count of two rules out `count(natures,one)` by
inference. Both questions are **OPPOSED**. Use `reading_table` above to
trace the two derivations.

The result is a JSON-ready list in input order. Each changed occurrence
keeps its original `question` spelling and one-based `position`, including
repetitions. Each side has `claim`, `verdict` and `ambiguous`. Identical
answers disappear, so an empty list means no changes among the questions
asked. Both sides use the same document closure without local commitments
or pooling. This comparison produces no certificates.

Supply a list or tuple of signed phrases or typed formulas. Each environment
maps case-sensitive reading axes to senses as in `A read will natural`.
Omit an axis to leave it unresolved. Invalid axes or senses on either side
raise `ValueError` even when unused, as do unknown document keys and invalid
questions. An ill-typed question stops the comparison.

## How many documents separate the readings?

Use `reading_cost` to find the smallest set of columns that keeps every
distinction visible in the full table. Each document costs one. The search
compares verdicts alone, so different formulas or proofs can still tie.

Run the search offline from the repository root with `--cost`. Omit the
document keys in this mode to search the full registry.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 --cost
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --json
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --max-checks 2
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost
```

The first report shows the fusion and number tie. The second returns the
same JSON object as the Python result below. It checks the empty set, each
singleton and then the pair, which is the minimum. The third stops after
two checks. It still shows every verdict, with minimum size bounds
`[1, 2]` and no confirmed minimum (`null` in JSON). In the last report
`2014` alone separates the three senses.

`--max-checks N` requires `--cost` and accepts a nonnegative integer
(default 10,000). Zero shows the full vectors and ties without testing
any subset. To mark a reading or inspect proof sources, rerun the ordinary
table with document keys. Combining `--cost` with `--reading`,
`--with-passages` or `--credits` exits with status 2 and no stdout.

```python
from casaubon.readings import reading_cost, reading_table

result = reading_cost("one nature", ["553", "681"])
for row in result["rows"]:
    print(row["sense"], row["claim"], row["vector"])
print(result["minimum"])                                  # ['553', '681']
print(reading_cost("one nature", "553")["indistinguishable"])  # [['fusion', 'number']]
print(reading_cost("one nature", ["553", "681", "2014"])["minimum"])  # ['2014']
print(reading_cost("one nature", ["553", "681"], max_checks=2)["truncated"])  # True
print(reading_table(result["phrase"], result["minimum"])["rows"][0]["cells"])
```

| Sense | 553 | 681 |
| --- | --- | --- |
| union | supported | open |
| fusion | opposed | open |
| number | opposed | opposed |

[553, anathemas 4–5 and 7–8](../../sources/06-one-nature/case.json)
supports the weak union reading but leaves fusion and number tied.
[681, Exposition following the five synods](../../sources/07-wills/case.json)
grants two natures. That excludes one, while neither sign follows for
`fusion` or `united` in this fragment. Together the columns separate all
three rows. If Cairo is available, its §§4–5 supply the premises for
`united` and deny fusion, while the numerical reading stays open.
Each column uses its own grants. The search neither pools them nor chooses
a preferred sense.

Omit `documents` for all keys in registry order. Otherwise use the same
signed phrase and nonempty key input as `reading_table`. The JSON-ready
result gives the normalized `phrase`, axis `key` and each typed row's
`vector` in `documents` order. Groups in `indistinguishable` have identical
full vectors. No subset can separate their members. In that case `minimum`
separates the groups, and is `[]` if all readings tie. For a nonempty
minimum, use `reading_table` as above to inspect the proofs.

The search tries the empty set first, then larger subsets in input order
within each size. By default it stops at the first success. With *n* distinct keys
there are at most 2ⁿ subsets. `max_checks` defaults to 10,000 and must be
a nonnegative integer. It limits only subset checks, after the full table
is built. If the next required check exceeds the budget, `truncated` is true.
Until a subset succeeds, `minimum` is `None`. The full vectors and ties remain available.
`checked` counts attempted subsets. The inclusive `lower_bound` and
`upper_bound` give the current size and full document count before success
(1 and 2 in the limited example). Both equal the minimum size on success.

### Which other sets are equally small?

Use `--all-minima` with `--cost` to finish checking the first size that
works. The search never checks larger sets once it finds a minimum.

```sh
python3.12 -B -m casaubon.readings 'one will' 681 2014 --cost --all-minima --max-checks 3 --json
python3.12 -B -m casaubon.readings 'one will' 681 2014 --cost --all-minima --max-checks 2
```

```python
from casaubon.readings import reading_cost

result = reading_cost("one will", ["681", "2014"], all_minima=True, max_checks=3)
print(result["minimum"], result["minima"])  # ['681'] [['681'], ['2014']]
print(result["checked"], result["truncated"])  # 3 False
```

The empty set fails. Each singleton separates natural from personal,
even though the personal verdict is **OPEN** under 681 and **SUPPORTED**
under 2014. Reversing the keys reverses the list and changes which set
appears first in `minimum`. By default only that first set is reported
after two checks.

With enumeration enabled, two checks give `minima=[["681"]]` and size
bounds `[1, 1]`. The size is settled, but `truncated=true` means the list
is incomplete. Zero checks give `minimum=null` and `minima=[]` in JSON.
When all readings tie, as for “one will” under 553 alone, one check
completes the search with `minima=[[]]`, the single empty set.
The same 10,000-check default and exponential 2ⁿ limit apply. The opt-in
report stores every minimum found within the budget.
