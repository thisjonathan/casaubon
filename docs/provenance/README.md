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
