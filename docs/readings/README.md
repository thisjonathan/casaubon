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

For example, on the flesh reading of `!God suffered`, both `Cyril12` and
`Leo28` give **OPPOSED**. The [local mappings](../../sources/04-ephesus/README.md#god-suffered)
grant human suffering directly for Cyril and derive it by `cross` for Leo.
Taking Leo's attribution as a report alone would leave that question open.
These are local interpretations. The linked editions were not consulted here.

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
