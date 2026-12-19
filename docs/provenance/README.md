# Explore alternative proofs

**Who says that the Word suffered in the flesh?** Of the three texts
compared here from the [Ephesus study](../studies/04-ephesus.md), only
Cyril’s twelfth anathema grants `suffered(word,human)` directly. All three
support it independently. The pool yields four proofs because Cyril’s
confession supplies grounds for an inference as well as a direct grant.

## Two verbs in Cyril, one inference in Leo

**Cyril12** · [cyril-cross](../../sources/catalog.json#L125-L140) ·
Anathema 12, object of the required confession

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

Local gloss · The Word of God having suffered in flesh and been crucified in flesh.

The repetition of σαρκὶ matters. The [excerpt reading](../../sources/04-ephesus/README.md#god-suffered)
takes the content of the required confession as given and reads “in flesh”
as the human respect in each clause. Thus παθόντα supplies suffering even
if the argument from crucifixion is set aside. Conversely, **if the direct
suffering grant were withheld**, ἐσταυρωμένον would still supply
`crucified(word,human)`. The [rule `cross`](../../casaubon/corpus.py#L70-L73)
would recover suffering. A narrower reading of flesh as bodily tissue
alone would require a distinction the vocabulary lacks.

**Leo28** · [leo-cross](../../sources/catalog.json#L141-L155) ·
Letter 28 to Flavian, V, opening paragraph

> Et rursum Filius Dei crucifixus dicitur ac sepultus

Local gloss · And again the Son of God is said to have been crucified and buried.

Here the second event is burial, for which the model has no predicate.
The [case notes](../../sources/04-ephesus/README.md#god-suffered) identify
the Son with `word` and take the human respect from the following contrast.
The quoted Latin alone leaves that respect unspecified. On the reading
that “is said” (*dicitur*) licenses attribution, Leo contributes just
crucifixion. The inference to suffering belongs to the model. Leo’s letter
is a later comparison, separate from the proceedings at Ephesus.

The transcriptions and English glosses above come from the local catalog.
The mappings use the supplied English excerpts and description of Leo’s
contrast. Neither transcriptions nor glosses add grants. Rule reasons are
editorial explanations. The linked editions were not consulted.

## Four proofs of one affirmation

With `Cyril12 Leo28 431` in that order, the explorer finds four trees for
`suffered(word,human)` and none for `!suffered(word,human)`. The verdict
is **SUPPORTED**. The default limit of ten complete trees per sign omits
nothing here.

| Proof | Last step | Grounds in the [local mapping](../../sources/04-ephesus/case.json) |
| --- | --- | --- |
| 0 | Direct | [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12, grants human suffering. |
| 1 | `passion` | [431](https://www.papalencyclicals.net/councils/ecum03.htm), Cyril II, union and birth, supplies personal identity. Cyril II, suffering, supplies the child's human suffering. |
| 2 | `cross` | Cyril12, Twelve Anathemas, 12, grants human crucifixion. |
| 3 | `cross` | [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph, also grants human crucifixion. |

Proof 1 reconstructs Cyril’s second letter. From `sameperson(child,word)`
and `suffered(child,human)`, `passion` changes the name of the sufferer
while keeping the respect human. The letter’s denial
`!suffered(word,divine)` concerns a different question.

Proofs 2 and 3 share one crucifixion node in the graph. The first
difference lies one step below the conclusion, at premise path `0`.
Changing the witness there changes whose words warrant the premise.
Comparing proofs 0 and 2 does the reverse. The passage stays fixed
while the grounds change from a direct grant to an inference.

**Counterfactual readings of Leo.** If *dicitur* merely reports what others
say, withholding Leo’s sole grant removes proof 3. Proof 2 survives because
Cyril still supplies crucifixion. The pool remains **SUPPORTED** with three
trees, while Leo alone goes from **SUPPORTED** to **OPEN**. Neither sign
then follows in that fragment. Withholding a premise adds no denial.
Alternatively, a reader might count the following suffering phrase as
a direct assertion as well as a clue to the human respect. The trial
below adds that assertion as a local assumption.

## Reproduction

The commands run offline from the repository root with Python 3.10 or
newer. Give one or more document keys followed by a quoted signed formula.
Use `seven` for the council set or `none` for an empty document list.
Repeat `--local` to add assumptions.

```sh
python3 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)'
python3 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --limit 2 --json
python3 -B -m casaubon.provenance 325 Arius 'priorabsence(word)' --limit 1
python3 -B -m casaubon.provenance none '!union' --local union
```

The first command above pools the documents. Below, the three individual
queries yield two, one and one affirmative trees respectively. The last
two reproduce the hypothetical withdrawal from the pool and from Leo
alone. Omitting `Leo28` suffices because it has
only one grant.

```sh
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)'
python3.12 -B -m casaubon.provenance 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance none 'suffered(word,human)'
```

To try the **hypothetical stronger reading**, keep Leo’s crucifixion
grant and supply the suffering claim yourself.

```sh
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)' --local 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --local 'suffered(word,human)'
```

Both answers stay **SUPPORTED**. Look under `suffered(word,human)` for
`local · command line`. With Leo28 alone, this direct step and the
inference by `cross` give **two** affirmative trees. In the pool, the
local step appears alongside Cyril12’s direct grant, bringing the total
to **five**. Leo28 still grants only `crucified(word,human)`. Omit
`--local` and its argument to recover **one** and **four** trees respectively.

The [original exchange](../../sources/04-ephesus/dialogue.txt) runs with
`python3.12 -B -m casaubon run 04`. Lines 2, 15 and 16 suffice for C’s
judgment in a fresh [dialogue](../dialogues/README.md) with no initial
documents, commitments or readings.

```text
C uses 431
C read suffering flesh
C ? God suffered
```

[Answer 32](../../agda/Sessions.agda#L427-L438) pairs the `passion` proof
with a constructive exclusion of a derivation of the opposite. Forward
closure and backward certificate search share grants and rules. Agda
checks the emitted context for C. The following pooled trial starts in
another fresh session and lies outside that answer.

```text
use Cyril12 Leo28 431
A ? suffered(word,human)
```

The dialogue keeps one proof per available sign, here the direct grant
from Cyril12. In the explorer each bracketed number selects a last step
for the preceding formula. Braces contain premise proofs. For example,
`suffered(word,human)[2] {crucified(word,human)[1]}` applies `cross` to
Leo’s grant in proof 3.

## Count without expanding trees

`capped_proof_counts` counts alternatives before any trees are displayed.
It accepts the same signed query, documents and local origins as `explore`
plus a positive integer `cap`.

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

For a fixed document order, complete trees under each sign are numbered
from zero. `--compare` takes two distinct tree indices for the signed
query. The numbers in square brackets still select steps within a single
literal.

```sh
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 2 3
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 1 2
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --compare 3 4
python3.12 -B -m casaubon.provenance 431 Nestorius '!suffered(word,divine)' --compare 0 1 --json
```

The first pair uses `cross` on both sides. Path `0` shows the
**first difference**. Both need `crucified(word,human)`, but Cyril12
and Leo28 supply distinct grants. The second pair splits at the root
between `passion` and `cross`. The third pair shares the whole `birth`
argument from 431 and differs only in the witness for `god(word)`.
Proof 3 draws both premises of `title` from 431, one by inference.
Proof 4 takes divinity from 1994. Although each document independently
supports the title, that mixed argument belongs to neither document alone.
The last command compares two direct denials in the
[case 04 mapping](../../sources/04-ephesus/case.json), from 431 at
“Cyril II, suffering” and Nestorius at “Reply on impassibility and the Marian title”.

Each pair compares proofs within a single pool. Separate queries establish
which conclusions the documents support independently.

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

In the limit-2 example under [Reproduction](#reproduction), [1994](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html),
“Union and Marian titles”, grants the title directly. The rule `title`
also combines two ways of establishing birth (1994 directly or `birth`
from 431) with two witnesses for `god(word)` (431 and 1994). Limit 2 shows
two of five trees. Limit 5 shows all five.

The `325 Arius` query gives **BOTH** even at limit 1. In the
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
