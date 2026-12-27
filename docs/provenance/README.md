<a id="explore-alternative-proofs"></a>

# What does the first proof leave out?

Cyril’s twelfth anathema asks for a confession that the Word suffered
in the flesh **and** was crucified in the flesh. If we cite the first
clause for the Word’s suffering, what work is the second doing?
The question matters when we turn to Leo. In the passage from his
letter the Son is said to have been crucified and buried. Can Leo
and Cyril agree even on the grounds for attributing suffering to him?

The first proof for Cyril cites suffering directly, while Leo’s
depends on an inference from crucifixion. Yet **the same inference
is available from Cyril’s text**. On the readings adopted here, the
anathema alone supplies two proofs. Stopping at the first would hide
the ground Cyril and Leo share.

## Two verbs in Cyril, one inference in Leo

**Cyril12** · [cyril-cross](../../sources/catalog.json#L125-L140) ·
[Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
Anathema 12, object of the required confession

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

Local gloss · The Word of God having suffered in flesh and been crucified in flesh.

The repetition of σαρκὶ gives us a reason to carry the same
qualification across both events. The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take the content of the required confession as given and read “in
flesh” as specifying the human respect. On that reading the editor
records two premises, or *grants*. In `suffered(word,human)` and
`crucified(word,human)` the first place names the person, the second
the respect in which each event is attributed to him. A narrower
reading of flesh as bodily tissue alone would require a distinction
the vocabulary lacks.

Even if we withheld the grant corresponding to παθόντα, we could
still argue from ἐσταυρωμένον. The [rule `cross`](../../casaubon/corpus.py#L72-L73)
takes crucifixion in the flesh to entail suffering in the flesh.
The [dialogue interpreter](../../casaubon/dialogue.py#L112-L134)
records grants before applying rules and keeps the first proof it
finds for each signed claim. Since it already has the conclusion,
we never see this use of the second verb in Cyril’s answer.

**Leo28** · [leo-cross](../../sources/catalog.json#L141-L155) ·
[Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
Letter 28 to Flavian, V, opening paragraph

> Et rursum Filius Dei crucifixus dicitur ac sepultus

Local gloss · And again the Son of God is said to have been crucified and buried.

Where Cyril repeats the qualification, the quoted Latin leaves the
respect unspecified. The case notes identify the Son with `word` and
take the following contrast with divinity to locate the crucifixion in
his humanity. If *dicitur* licenses the attribution, Leo supplies the
very premise that Cyril’s first proof leaves unused. Burial has no
predicate here, so crucifixion is Leo’s only grant. His entire case
for suffering in this fragment depends on `cross`.

Leo’s letter is a later comparison, separate from the proceedings at
Ephesus. The transcriptions and glosses come from the local catalog.
The mappings rely on the supplied English excerpts and description of
Leo’s contrast. The inference belongs to the model. Neither the glosses
nor the rule explanations add grants. External editions were not consulted.

## Four proofs of one affirmation

Cyril’s second letter offers a third way to reach the conclusion.
In the [Ephesus study](../studies/04-ephesus.md), the one said to
suffer in the flesh is Mary’s child. Cyril’s identification of the child
with the Word allows the rule [`passion`](../../casaubon/corpus.py#L70-L71)
to change the name of the sufferer while keeping the respect human.
The letter’s denial `!suffered(word,divine)` addresses a different question.

Each of the three fragments therefore supports `suffered(word,human)`
on its own. When we pool `Cyril12 Leo28 431` in that order, the
[proof explorer](../../casaubon/provenance.py#L17-L91) retains every
available last step and follows each premise back to its grants.
Choosing a step at every branch gives one complete proof tree.

| Proof | Last step | Grounds in the [local mapping](../../sources/04-ephesus/case.json) |
| --- | --- | --- |
| 0 | Direct | [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12, grants human suffering. |
| 1 | `passion` | [431](https://www.papalencyclicals.net/councils/ecum03.htm), Cyril II, union and birth, supplies personal identity. Cyril II, suffering, supplies the child's human suffering. |
| 2 | `cross` | Cyril12, Twelve Anathemas, 12, grants human crucifixion. |
| 3 | `cross` | [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph, also grants human crucifixion. |

Proofs 0 and 2 cite the same passage for different reasons. Proofs 2
and 3 have the opposite relation. They use the same rule, but when
we follow its one premise, `crucified(word,human)`, the witnesses
differ. The graph records that premise once with two possible sources.
This is how three last steps give **four complete proofs**. Since the
pool yields no proof of `!suffered(word,human)`, the verdict is **SUPPORTED**.

How much of this agreement survives if *dicitur* merely reports what
others say? Withholding Leo’s only grant removes proof 3. The pool
still supports suffering with three proofs, although Leo alone goes
from **SUPPORTED** to **OPEN**. Neither sign follows in that reduced
fragment. Conversely, if we count the following suffering phrase as
a direct assertion as well as a clue to the respect, a hypothetical
extra grant gives Leo two proofs and the pool five. The verdict alone
would conceal both changes to the pooled argument.

## Which of the four proofs can decide the verdict?

Suppose a reader can set aside a passage or decline an inference,
but keeps the two clauses of the anathema together. Whenever proof 2
is available, proof 0 already settles the question. The converse fails
as soon as the reader declines `cross`. Leo’s use of the very same
rule can be decisive. With the anathema absent and the argument from
the second letter incomplete, accepting `cross` makes the reading of
*dicitur* the difference between **SUPPORTED** and **OPEN**.

There are therefore **three minimal alternatives** for human suffering.
The anathema suffices alone, whereas the opening of section V of Leo’s
letter needs `cross`. In Cyril’s second letter, `passion` requires both
the passage identifying the child with the Word and the passage on
suffering. Only the latter supplies the explicit denial of divine suffering.
Withholding the identification thus breaks the letter’s argument for
human suffering while leaving its denial intact. No selection in this
pool establishes the opposite of either of these two signed conclusions.

This is an instance of the [antichain argument](../research/theory.md#constructing-the-classes-without-a-table-of-partners).
Here the inputs are attributed passages and permissions to use rules.
For each sign, a selection succeeds exactly when it contains one of
the minimal alternatives. If two accounts agree on the verdict under
every independent selection of the same inputs, they agree on which
selections establish each sign. Taking the minimal successful selections
recovers the two families, so equality of those families is both necessary
and sufficient. If passages must travel together, some distinguishing
selections may be inadmissible.

Even complete agreement under passage withdrawals leaves the number
of proofs undetermined. Omitting Cyril’s crucifixion grant while retaining
his direct affirmation would remove proof 2 without changing either
passage family for human suffering. It would also erase the argument
he shares with Leo.

What if the editor keeps the crucifixion and omits the direct affirmation
instead? In a pool limited to the anathema and Leo’s letter, both witnesses
now depend on `cross`. If we take *dicitur* as a report and withhold Leo’s
grant, Cyril’s second clause carries the whole argument. Accepting
`cross` yields **SUPPORTED**.
Declining it leaves the question **OPEN** in this fragment. Withdrawing
the anathema as a passage would remove both clauses, leaving no premise
on which `cross` could act.

We can recover the [passage requirements](#find-minimal-passage-and-rule-requirements)
from any complete family of grant requirements. Each grant maps to its
document and locator, while each rule permission stays fixed. A reader
who selects whole passages meets a mapped requirement exactly when the
grants in those passages and the accepted rules meet the original one.
Keeping only the minimal mapped requirements therefore gives the passage
family for each sign. This last step matters even here. Cyril’s
two grants map to the same passage, but the route through crucifixion
also asks for `cross`. The direct route makes that extra demand unnecessary
whenever the two clauses travel together.

## Can a new proof belong to neither witness alone?

Each proof of suffering draws on one document. For the title
*Theotokos*, pooling can bring two witnesses into a single proof. The
[reading of Cyril’s second letter](../../sources/README.md#where-the-interpretation-enters)
deliberately leaves the title to be inferred, although Cyril discusses
it. The [1994 declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
grants it directly at “Union and Marian titles”.

In the pool `431 1994`, the [rule `title`](../../casaubon/corpus.py#L76-L77)
can combine either account of the Word’s human birth (direct in 1994,
derived by `birth` in 431) with either document’s grant of `god(word)`.
Alongside the direct grant of the title we therefore have four
inferences. Proof 3 takes both premises from 431. Proof 4 keeps the
whole argument for birth but takes divinity from 1994. Neither document
alone supplies that particular combination.

Why does the new argument leave the answer unchanged? The
[theorem on pooling whole documents](../research/theory.md#one-theorem-about-all-selections)
explains when every signed conclusion of a pool already follows from
one member. In this collection each rule has at least one premise
whose individual suppliers all establish the conclusion. For `title`
that premise is the Word’s human birth. A second witness to divinity
can therefore supply a new proof without contributing a new conclusion.
Comparing 431 and 1994 separately tells us that each supports the title.
Pooling lets us see the mixed argument as well.

The [study of minimal supports](../supports/README.md) asks which
documents suffice if others are withdrawn. The [study of rules](../sensitivity/README.md)
asks what happens if we keep the witnesses but withhold an inference.
In the comparison that opened this inquiry, removing `cross` would
leave Cyril’s direct testimony intact while depriving Leo of his
only proof of suffering.

## Where do the losses overlap?

Proof 4 of the title depends on two choices a reader might question
independently. It uses `birth` to attribute the child’s human birth to
the Word on the strength of Cyril’s identification of the two, and
cites 1994 for the Word’s divinity. Withholding
either removes two of the five proofs. Yet the two resulting sets of
three differ. Without `birth`, both inferences start from the declaration’s
account of human birth. Without its grant of divinity, both rely on
Cyril for that premise. Since proof 4 belongs to both losses, withholding
both leaves **two** proofs, the declaration’s direct grant of the title
and an inference combining its birth claim with Cyril’s grant of divinity.

The same distinction between a witness and a particular use of that
witness matters for [Vincent of Lérins, *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html).
In the [catalog excerpt](../../sources/catalog.json#L285-L301) on soul
and flesh, a reader might accept *uniendo se homini* as evidence for
union while hesitating to give *non confundendo* the technical force
of `!fusion` assigned in [Vincent14](../../sources/05-chalcedon/case.json).
The rule `united` requires union and explicit denials of fusion and
division. The [mapping of 553](../../sources/06-one-nature/case.json) supplies
both union and the denial of division from Anathemas 4–5 and a denial
of fusion from 7–8. With Vincent’s denial withheld, either witness can
still supply union, but only the council supplies both denials. Two of
the four proofs of `united` survive, one still citing Vincent. Withholding
the rule `united` itself leaves neither sign derivable in this pool.
The [study of surviving verdicts](../research/shadowed-proofs.md)
explains why a list of minimal document supports misses this difference.
The reading here uses the local excerpt and mappings. The linked
edition was unconsulted.

## Reproduction

The commands run offline from the repository root with Python 3.10 or
newer. Each query takes document keys followed by a quoted signed
formula. The first command shows the interpreter’s proof for Cyril.
The next two explore the same evidence at successive limits.

```sh
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)' --limit 1
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)' --limit 2 --compare 0 1
```

At limit 1 the explorer shows the direct proof and marks the list
`TRUNCATED`. The graph above it already includes `cross`. Limit 2
shows both trees without truncation. They differ at the root, and
only the second has a premise. Both end at “Twelve Anathemas, 12”.
Neither search finds a proof of `!suffered(word,human)`.

### Separate witnesses and hypothetical readings

The pool gives four affirmative trees. In isolation the documents give
two, one and one respectively. The last two commands model the weaker
reading of *dicitur* in the pool and for Leo alone. Omitting `Leo28`
suffices because it has only one grant. The key `none` selects no
documents and `seven` selects the council set.

```sh
python3 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)'
python3.12 -B -m casaubon.provenance 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance none 'suffered(word,human)'
```

For the stronger reading, `--local` adds a hypothetical assumption
and can be repeated. The additional step labelled `local · command line`
brings the totals to two and five. Omitting the option and its argument
restores one and four. Leo’s registered grant remains crucifixion alone.

```sh
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)' --local 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --local 'suffered(word,human)'
```

### Dialogue and certificate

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

The dialogue retains the direct grant from Cyril12. In the explorer’s
pooled output, `suffered(word,human)[2] {crucified(word,human)[1]}`
is proof 3. Brackets select a step for the preceding formula and braces
enclose premise proofs. Here the third step is `cross` and the second
source for its premise is Leo.

### Limits and order

`--limit` accepts a positive integer and defaults to **10 complete trees per
sign**. Each side has its own budget. The explorer looks ahead one tree to
distinguish an exact fit from truncation. Text marks omitted trees with
`TRUNCATED`. JSON gives each side a `truncated` boolean. The complete graph
for both roots and the verdict are independent of this limit.

```sh
python3 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --limit 2 --json
python3 -B -m casaubon.provenance 325 Arius 'priorabsence(word)' --limit 1
python3 -B -m casaubon.provenance none '!union' --local union
```

For the title, limit 2 shows two of five trees. Limit 5 shows all five.
In the last command the local affirmation of `union` makes the negative
query `!union` **OPPOSED**.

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

### Compare two proofs of one sign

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

In the first pair both applications of `cross` require crucifixion.
The witnesses differ at premise path `0`. The second pair splits at
the root between `passion` and `cross`. For the title, path `1` marks
the change of witness for `god(word)`. The last command compares two
direct denials in the [case mapping](../../sources/04-ephesus/case.json),
from 431 at “Cyril II, suffering” and Nestorius at “Reply on
impassibility and the Marian title”.

#### Read the table or JSON

Paths count premise positions from zero, starting at the conclusion.
For example, `0.1` selects the second premise of the first premise.
The table follows rule order. Each row shows the claim and the selected
step on each side. The graph above the table gives each rule’s reason.

| Relation | Meaning |
| --- | --- |
| common | The same grant or the same rule with identical ordered subproofs. |
| same rule | The rule agrees and some premise proof differs. The child rows locate the difference. |
| first difference | The first unequal step on this branch, including a grant versus a rule. Several branches can split. |
| left only / right only | Below a split, this subproof occurs on just one side. |
| shared elsewhere | Below a split, the same complete subproof also occurs in the other tree. Each occurrence keeps its own path. |

After a split the rules can require unrelated premises. The table shows
their descendants on separate rows even if the paths happen to match.
A dash marks an unpaired cell. It says nothing about derivability.

The shared rule in the first comparison therefore occupies one paired
row. In the second, identical path numbers below the split would give
no reason to identify the premises of `passion` with those of `cross`.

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
reports `TRUNCATED` and rejects the selection. That pair requires a limit
of at least 4. A common premise in one pair need not appear in every
proof, even when the list is complete.

When a local assumption carries a multiline note, `format_text` keeps
each graph choice and comparison row on one line. For example, a reader
can grant `union` hypothetically alongside Cyril’s [direct grant](../../sources/04-ephesus/case.json#L8-L15).

```python
from casaubon.provenance import compare_proofs, explore, format_text

report = explore("union", ("431",), {"union": "reader\ntrial"})
report["comparison"] = compare_proofs(report, "union", 0, 1)
print(format_text(report))
```

Both displays show `[1] local · reader\ntrial`. A carriage return appears
as `\r`, so CRLF gives `\r\n`. Other line boundaries recognized by Python’s
`str.splitlines()` appear as hexadecimal escapes, including `\x85`, `\u2028`
and `\u2029`. Literal backslashes stay visible unchanged, so a typed `\n`
looks like an escaped newline. The graph and decoded JSON preserve the
original string when that distinction matters.

#### Recover a comparison

Which two proofs use `cross` when we read Cyril and Leo without 431?
The explorer checks document keys before it checks proof indices.
With `Cyril12 Leo82` and `--compare 1 1`, the first error concerns
`Leo82`. The source inventory lists Leo’s letter under `Leo28`.
Correcting the key reveals that both indices select the same proof.

```sh
python3.12 -B dialogue.py --sources
python3.12 -B -m casaubon.provenance Cyril12 Leo28 'suffered(word,human)' --compare 1 2
```

Without 431 the proof by `passion` drops out, so the two proofs by
`cross` move from positions 2 and 3 to 1 and 2. They still differ at
the premise of crucifixion. Proof 0 remains Cyril’s direct affirmation.

In Python, invalid selections raise `ValueError`. The sign must be a
string matching the query or its signed opposite. The function checks
it before either index, so after a sign error the same report can be
used to retry with `report["query"]` and two distinct visible indices.

### Count without expanding trees

Do the four inferences from birth and divinity exhaust the proofs of
the title? The direct grant in 1994 gives a fifth. We can see where
the count becomes exact without asking the explorer to list the trees.

```sh
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --count-cap 4
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --count-cap 5 --json
```

The first command prints `theotokos(mary) · 4 · TRUNCATED` and
`!theotokos(mary) · 0`. At five the affirmation fits exactly, so
neither sign is truncated. The JSON object maps each signed formula
to its `count` and `truncated` flag, just as the Python function below
does. Since `--count-cap` displays no trees, it cannot be combined
with the display options `--limit` or `--compare`.

`capped_proof_counts` accepts the same signed query, documents and local
origins as `explore` plus a positive integer `cap`.

```python
from casaubon.provenance import capped_proof_counts, explore, proof_counts

title = "theotokos(mary)"
docs = ("431", "1994")
counts = capped_proof_counts(title, docs, cap=4)
assert counts[title] == {"count": 4, "truncated": True}
assert counts["!" + title] == {"count": 0, "truncated": False}
assert capped_proof_counts(title, docs, cap=5)[title] == {"count": 5, "truncated": False}

# Exact counts include the trees omitted from the display.
report = explore(title, docs, limit=1)
assert proof_counts(report) == {title: 5, "!" + title: 0}
```

Adding the title as a hypothetical direct grant alongside the
[case 04 mapping](../../sources/04-ephesus/case.json) would raise the
total to six without changing support.

Each sign has its own cap. A true `truncated` flag means **strictly more**
than the displayed count. The counter builds the full acyclic graph and
stores one subtotal per reachable literal, keeping at most `cap + 1` to
detect overflow. It adds alternative steps and multiplies the choices at
each premise position. Shared premises reuse the subtotal while each
occurrence chooses its proof independently. The cap bounds stored counts
while the graph can still grow with the evidence. Invalid caps raise
`ValueError` in Python and produce a usage error on the command line.

`proof_counts(report)` needs the premises-first graph returned by
`explore`. It expands no further trees, but its exact integers can grow
large regardless of the report's display limit. Neither counter emits
Agda certificates.

#### Recover a count

With `Leo` and `--count-cap 0`, the explorer reports the unknown
document first. The case list gives the key `Leo28`. Correcting the
key reveals that the cap must be positive. When expanding or comparing
proofs, the explorer suggests both the case list and the dialogue
inventory with its source anchors.

For an unknown predicate
in the query or a `--local` assumption, the language listing gives
the spelling and argument sorts, here `suffered(Person,Nature)`.
Each error exits with status 2 and leaves standard output empty.

```sh
python3.12 -B -m casaubon list
python3.12 -B dialogue.py --language
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)' --count-cap 1 --json
```

At cap 1 Leo’s single proof by `cross` fits exactly. The opposite
has count zero, and both `truncated` flags are false.

### Count proofs after hypothetical withdrawals

```python
from casaubon.provenance import explore, surviving_proof_counts

title = "theotokos(mary)"
report = explore(title, ("431", "1994"), limit=1)
divinity = {("1994", "god(word)")}
for grants, rules, expected in [
    ((), (), 5), (divinity, (), 3), ((), {"birth"}, 3), (divinity, {"birth"}, 2)
]:
    assert surviving_proof_counts(report, grants=grants, rules=rules) == {
        title: expected, "!" + title: 0
    }

union = explore("united", ("Vincent14", "553"), limit=1)
assert surviving_proof_counts(union, grants={("Vincent14", "!fusion")}) == {
    "united": 2, "!united": 0
}
```

`grants` selects exact (document key, signed claim) tuples and `rules`
selects rule labels. Both are collections. Unmatched entries have no
effect. Local assumptions remain available even if their origin text
matches a document key. The trial leaves the registry, report and its
original verdict unchanged.

The complete acyclic graph for both signs must retain the premises-first
order from `explore`. Withdrawal can only discard trees, so every surviving
last step already occurs there. A retained leaf contributes one and a
withdrawn step contributes zero. Once the premise counts are known,
their product counts every surviving ordered choice for a retained rule.
Different last steps give disjoint trees, so adding these contributions
counts each tree once. This argument applies in graph order even when a
premise loses every proof. The helper expands no trees and returns exact
Python integers whose size and arithmetic cost can grow regardless of
the display limit. These hypothetical counts have no Agda certificate.

### Find minimal passage and rule requirements

```python
from casaubon.provenance import explore, minimal_requirements, proof_counts

human = "suffered(word,human)"
report = explore(human, ("Cyril12", "Leo28", "431"), limit=1)
optional = ("cross", "passion")
result = minimal_requirements(report, rules=optional)
assert not result["truncated"]
assert result["families"]["!" + human] == ()
assert len(result["families"][human]) == 3
for passages, permissions in result["families"][human]:
    print(passages, permissions)
assert proof_counts(report)[human] == 4
short = minimal_requirements(report, rules=optional, max_checks=10)
assert short["truncated"] and short["families"] is None
```

By default (`unit="passage"`) each passage is a document key paired with
its exact mapping locator. All grants at that pair stand or fall together.
With `unit="grant"` the key pairs the document with a signed claim, as in
`surviving_proof_counts`. Other units raise `ValueError`. Only labels listed in
`rules` are optional. Unmatched labels have no effect, and local grants
remain fixed. The pairs of sorted tuples appear in order of total size,
then lexicographically. An empty family `()` means the sign is unreachable.
The single empty requirement `(((), ()),)` means even withdrawing every
optional input leaves the sign established.

The following comparison leaves out the second letter so that only the
two witnesses to crucifixion can supply grounds for human suffering.

```python
from casaubon.provenance import explore, minimal_requirements

human = "suffered(word,human)"
report = explore(human, ("Cyril12", "Leo28"), limit=1)
for unit, expected in [("passage", 2), ("grant", 3)]:
    result = minimal_requirements(report, unit=unit, rules=("cross",))
    assert not result["truncated"]
    assert result["families"]["!" + human] == ()
    assert len(result["families"][human]) == expected
    for evidence, permissions in result["families"][human]:
        print(unit, evidence, permissions)
```

At either scale Leo needs `cross`. Only the grant calculation lists
Cyril’s own use of `cross` alongside his direct affirmation. Keeping the
document key distinguishes the two witnesses even though each supplies
the same formula, `crucified(word,human)`.

The helper visits the complete graph from `explore` in premises-first
order without expanding trees. Each step starts with its passage or grant, its
optional permission or the empty set. A rule combines these requirements
with one alternative from each premise by taking unions. After each
premise and again across alternative steps, a smaller set can replace
any superset because further unions preserve inclusion. This gives the
minimal successful selections by induction on the graph.

With $n$ independent inputs there are $2^n$ subsets and even the minimal
family can have exponential size. The nonnegative integer `max_checks`
defaults to 4096 and covers both signs together. The helper charges one
check per initial step and one per pair of sets combined at each premise.
It stops before a step or a whole premise product that would exceed the
budget. Then `checked` records work completed and neither family is
returned. The budget limits candidate generation. Comparing candidates
for inclusion can take quadratic time in their number.

The [regressions](../../tests/test_pathways.py) compare both signs with
fresh closure and surviving proof counts. With the second letter included,
human suffering follows in 43 of the 64 selections of four passages and
two permissions, the denial of divine suffering in 32. For the anathema
and Leo alone, the tests cover all 16 selections of three attributed
grants and `cross`. These hypothetical withdrawals leave the registered
calculus and its certificates unchanged.

### Python API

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

The document keys form an ordered sequence, and queries use explicit
formulas after readings have been resolved. As in `Session.context`,
`local` maps canonical signed literals to origin strings, one per literal.
Omitting `local`, passing `None` or supplying an empty mapping adds no
assumptions. Any other non-mapping value, even an empty list, raises
`ValueError`.

For example, a reader can try a single affirmation without attributing
it to any document.

```python
from casaubon.provenance import capped_proof_counts

trial = capped_proof_counts("fusion", local={"fusion": "trial"}, cap=1)
assert trial["fusion"] == {"count": 1, "truncated": False}
assert trial["!fusion"] == {"count": 0, "truncated": False}
```

`build_graph` returns every reachable signed literal in dependency order.
Each value lists alternative steps with `document`, `locator` and `url`,
or `local`, or `rule`, `reason` and an ordered list of `premises` keys.
A rule is available exactly when every premise is reachable, including
when its conclusion already has a grant. Cyclic dependencies raise
`ValueError`.

`explore` returns the same data as `--json` without `--count-cap` or
`--compare`. Its `graph` includes only
reachable nodes needed for either sign. For each tree in
`result["signs"][literal]["proofs"]`, the selected step is
`result["graph"][tree["claim"]][tree["choice"]]` and its children are
`tree["premises"]`. Missing signs have empty
proof lists. The graph stores the alternatives once per literal. Expanding
all combinations can cost exponentially more space.
