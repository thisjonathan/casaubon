# Explore alternative proofs

Run these commands from the repository root with Python 3.10 or newer.
Give one or more document keys followed by a signed formula. Use `seven`
for the council set or `none` for an empty document list. Repeat `--local`
to add assumptions. Quote formulas to protect punctuation from the shell.

```sh
python3 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)'
python3 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --limit 2 --json
python3 -B -m casaubon.provenance 325 Arius 'priorabsence(word)' --limit 1
python3 -B -m casaubon.provenance none '!union' --local union
```

The first command pools the three documents. To compare their independent
support, run the query once per document. The ordinary [dialogue](../dialogues/README.md)
continues to show one proof per available sign. In a fresh session try

```text
use Cyril12 Leo28 431
A ? suffered(word,human)
```

The dialogue shows the direct grant from Cyril12. The explorer finds four
proofs of the same sign and none of its opposite. Each number in brackets
selects a last step for the preceding formula. Braces contain premise proofs.
For example, `suffered(word,human)[2] {crucified(word,human)[1]}` applies
`cross` to Leo's grant. Both applications of `cross` refer to the same
crucifixion node, which has two alternative witnesses.

| Last step | Grounds in the [local mapping](../../sources/04-ephesus/case.json) |
| --- | --- |
| Direct | [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12, grants human suffering. |
| `passion` | [431](https://www.papalencyclicals.net/councils/ecum03.htm), Cyril II, union and birth, supplies personal identity. Cyril II, suffering, supplies the child's human suffering. |
| `cross` | Cyril12, Twelve Anathemas, 12, grants human crucifixion. |
| `cross` | [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph, also grants human crucifixion. |

These are the repository's [excerpt readings](../../sources/04-ephesus/README.md#god-suffered).
The linked editions were not consulted for this guide. Reading Leo's “is said”
as mere report would remove his route. Counting his suffering phrase as an
additional direct grant would add a route. Neither change would alter the
pooled verdict. Rule reasons are editorial explanations. Catalog transcriptions
and glosses never add grants here.

## Count without expanding trees

Use `capped_proof_counts` to check how many alternatives a pooled context
offers before choosing a display limit. It accepts the same signed query,
documents and local origins as `explore`. Give a positive integer `cap`.

```python
from casaubon.provenance import capped_proof_counts, explore, proof_counts

title = "theotokos(mary)"
docs = ("431", "1994")
counts = capped_proof_counts(title, docs, cap=4)
assert counts[title] == {"count": 4, "truncated": True}
assert counts["!" + title] == {"count": 0, "truncated": False}
assert capped_proof_counts(title, docs, cap=5)[title] == {"count": 5, "truncated": False}

# If you already have a report, count exactly across its full graph.
report = explore(title, docs, limit=1)
assert proof_counts(report) == {title: 5, "!" + title: 0}
```

In the [case 04 mapping](../../sources/04-ephesus/case.json), 1994 grants
the title directly. The other four trees pair two proofs of birth with
two grants of divinity. The mapping treats the title in 431 as a conclusion.
Adding it as a hypothetical direct grant would raise the total to six
without changing support. These counts measure proof trees, so several
trees can rely on the same passage.

Each sign has its own cap. A true `truncated` flag means **strictly more**
than the displayed count. The counter builds the full acyclic graph and
stores one subtotal per reachable literal, keeping at most `cap + 1` to
detect overflow. It adds alternative steps and multiplies the choices at
each premise position. Shared premises reuse the subtotal while each
occurrence chooses its proof independently. The cap bounds stored counts,
not graph size. Invalid caps raise `ValueError`.

`proof_counts(report)` needs the premises-first graph returned by
`explore`. It expands no further trees, but its exact integers can grow
large regardless of the report's display limit. Neither counter emits
Agda certificates.

## Compare two proofs of one sign

Run the explorer first and count complete trees from zero under the sign
you want. Keep the documents in the same order. Give that signed formula
as the query and pass two distinct tree indices to `--compare`. The numbers
in square brackets still select steps within a single literal.

```sh
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 2 3
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 1 2
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --compare 3 4
python3.12 -B -m casaubon.provenance 431 Nestorius '!suffered(word,divine)' --compare 0 1 --json
```

The first pair uses `cross` on both sides. Read across path `0` to see
the **first difference**. Both need `crucified(word,human)`, but Cyril12
and Leo28 supply distinct grants. The second pair splits at the root
between `passion` and `cross`. The third pair shares the whole `birth`
argument from 431 and differs only in the witness for `god(word)`.
The last command compares two direct denials in the
[case 04 mapping](../../sources/04-ephesus/case.json), from 431 at
“Cyril II, suffering” and Nestorius at “Reply on impassibility and the Marian title”.

These are pairs within one pooled context. A proof can draw on more than
one document. To compare what the documents establish independently,
explore each separately.

### Read the table or JSON

Paths count premise positions from zero, starting at the conclusion.
For example, `0.1` selects the second premise of the first premise.
The table follows rule order. Each row shows the claim and the selected
step on each side. Look up a rule's reason in the graph above the table.

| Relation | Meaning |
| --- | --- |
| common | The same grant or the same rule with identical ordered subproofs. |
| same rule | The rule agrees and some premise proof differs. Follow the children. |
| first difference | The first unequal step on this branch, including a grant versus a rule. Several branches can split. |
| left only / right only | Below a split, this subproof occurs on just one side. |
| shared elsewhere | Below a split, the same complete subproof also occurs in the other tree. Each occurrence keeps its own path. |

After a split the rules can require unrelated premises. The table shows
their descendants on separate rows even if the paths happen to match.
A dash marks an unpaired cell. It says nothing about derivability.

```python
from casaubon.provenance import compare_proofs, explore, format_text

report = explore("theotokos(mary)", ("431", "1994"), limit=5)
pair = compare_proofs(report, report["query"], 3, 4)
assert [r["path"] for r in pair["rows"] if r["relation"] == "first difference"] == [[1]]
print(format_text({**report, "comparison": pair}))
```

`compare_proofs(report, sign, left, right)` accepts either signed key in
`report["signs"]` and leaves the report unchanged. Its result is the
`comparison` object added by `--compare … --json`. It records the sign,
two tree indices, that sign's `truncated` flag and ordered `rows`.
Each row gives a path list (empty at the root), claim, relation and
`left` and `right` choice indices into `report["graph"][claim]`, or
`null` for an unpaired cell.

Only the selected trees are compared. The comparison never expands
omitted trees. For example, adding `--limit 1` to the first command above
reports `TRUNCATED` and rejects the selection. Use at least 4 for that
pair. Invalid selections raise `ValueError` in Python. A common premise
in one pair need not appear in every proof, even when the list is complete.

## Limits and order

`--limit` accepts a positive integer and defaults to **10 complete trees per
sign**. Each side has its own budget. The explorer looks ahead one tree to
distinguish an exact fit from truncation. Text marks omitted trees with
`TRUNCATED`. JSON gives each side a `truncated` boolean. The complete graph
for both roots and the verdict are independent of this limit.

For the second command, [1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
“Union and Marian titles”, grants the title directly. The rule `title`
also combines two ways of establishing birth (1994 directly or `birth`
from 431) with two witnesses for `god(word)` (431 and 1994). Limit 2 shows
two of five trees. Limit 5 shows all five.

The third command gives **BOTH** even at limit 1. In the
[Nicene mapping](../../sources/01-nicaea/case.json),
[Arius](https://www.newadvent.org/fathers/27021.htm), Church History I.4,
close of letter, grants prior absence. [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2, denies it. The [local reading](../../sources/01-nicaea/README.md)
keeps existence before the ages separate from prior absence. Equating them
would change the question. Neither sign settles an unrelated query like
`fusion`, which remains **OPEN** in this fragment. A denial is a signed
claim. Constructive exclusion of every derivation is a separate obligation
in the [Agda certificates](../../agda/README.md#what-the-check-establishes).
This explorer emits no certificates.

Document alternatives come first in selection order, then a local grant,
then enabled rules in declaration order. Premises follow rule order with
the rightmost choice varying fastest. Repeated document keys count once.
Swapping 325 and Arius changes which witness appears first for
`begotten(word,father)`. It leaves support unchanged. The dialogue keeps
the first proof found by forward closure. Explorer indices are local to
the displayed graph and express no priority among witnesses.

## Python API

```python
from casaubon.dialogue import Session, close
from casaubon.provenance import build_graph, explore, format_text

session = Session()
session.turn("Reader uses Arius")
session.turn("Defender uses 325")
docs, local = session.context(["Reader", "Defender"])
graph = build_graph(docs, local)
assert graph.keys() == close(docs, local).keys()
result = explore("priorabsence(word)", docs, local, limit=1)
assert result["status"] == "both"
print(format_text(result))
```

Pass an ordered sequence of document keys and a mapping from canonical
signed literals to origin strings. As in `Session.context`, there is one
local origin per literal. Use explicit formulas after resolving readings.
`build_graph` returns every reachable signed literal in dependency order.
Each value lists alternative steps with `document`, `locator` and `url`,
or `local`, or `rule`, `reason` and an ordered list of `premises` keys.
A rule is available exactly when every premise is reachable, including
when its conclusion already has a grant. Cyclic dependencies raise
`ValueError`.

`explore` returns the same data as `--json`. Its `graph` includes only
reachable nodes needed for either sign. For each tree in
`result["signs"][literal]["proofs"]`, look up
`result["graph"][tree["claim"]][tree["choice"]]` for the selected step
and follow `tree["premises"]` for its children. Missing signs have empty
proof lists. The graph stores the alternatives once per literal. Expanding
all combinations can cost exponentially more space, so increase the limit
only when you need more individual trees.
