<a id="explore-alternative-proofs"></a>

# What does the first proof leave out?

Why read past the first clause of Cyril of Alexandria’s twelfth
anathema if it already tells us that the Word of God suffered in
the flesh? The next clause says that the Word was crucified in the
flesh. If crucifixion entails suffering, we have a second proof
of the same claim.

That proof gives us a reason to read Cyril alongside Leo I. In Leo’s
Letter 28 to Flavian the Son of God *is said* to have been crucified
and buried. Can we cite both writers for the argument from the cross?

By tracing each proof back to its witnesses, we can see why even
a complete list of the minimal requirements for establishing
suffering can leave out the argument the two writers may share.
With Mary’s title *Theotokos*, Mother of God, we turn to Cyril’s
second letter to Nestorius and a declaration from 1994. Drawing
one premise from each, we can construct a proof that neither
document supplies alone.

## Two verbs in Cyril, one inference in Leo

**Cyril12** · [cyril-cross](../../sources/catalog.json#L125-L140) ·
[Early Church Texts](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
Anathema 12, object of the required confession

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

Local gloss · The Word of God having suffered in flesh and been crucified in flesh.

Cyril repeats σαρκὶ after each verb. The [case notes](../../sources/04-ephesus/README.md#god-suffered)
take the content of the required confession as given and read “in
flesh” the same way both times. The Word suffered and was crucified
in his humanity. A narrower reading of flesh as bodily tissue alone
would require a distinction the vocabulary lacks.

The editor thus assigns two premises, or *grants*, to this passage.
In `suffered(word,human)` and `crucified(word,human)` the first place
names the person and the second says in what respect the event is
attributed to him. The [dialogue interpreter](../../casaubon/dialogue.py#L112-L134)
records grants before applying rules and keeps the first proof it
finds for each affirmation or denial. Asked about suffering, it
stops at the first verb, παθόντα. Even without that grant we could
argue from the second, ἐσταυρωμένον, by the
[rule `cross`](../../casaubon/corpus.py#L72-L73), which takes crucifixion
in the flesh to entail suffering in the flesh.

**Leo28** · [leo-cross](../../sources/catalog.json#L141-L155) ·
[Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum),
Letter 28 to Flavian, V, opening paragraph

> Et rursum Filius Dei crucifixus dicitur ac sepultus

Local gloss · And again the Son of God is said to have been crucified and buried.

Does *dicitur*, “is said”, commit Leo to the attribution? The case
notes take it to do so and identify the Son with the Word (`word`).
Even on that reading, the quoted Latin leaves unstated what Cyril
specifies twice. In what respect was the Son crucified?

The catalog excerpt ends with burial. The case notes describe Leo’s
next contrast with divinity, where he speaks of suffering in the
Son’s weak human nature. The editor uses the phrase about suffering
only to locate the crucifixion in Christ’s humanity.
Since burial has no predicate here, Leo’s sole grant is crucifixion.
Without `cross` we can still cite Cyril for suffering, but we can
no longer infer it from Leo’s grant.

Leo’s later letter serves as a comparison, separate from the proceedings
at Ephesus. The local catalog supplies the transcriptions and glosses,
while the mappings rely on the supplied English excerpts and description
of Leo’s contrast. The inference belongs to the model. Neither glosses
nor rule explanations add grants. External editions were not consulted.

## Four proofs of one affirmation

In Cyril’s second letter to Nestorius we can establish that the Word
suffered in the flesh without appealing to crucifixion. On the reading
in the [Ephesus study](../studies/04-ephesus.md), the one said to
suffer in the flesh is Mary’s child. Since Cyril
identifies the child with the Word, the rule [`passion`](../../casaubon/corpus.py#L70-L71)
lets us change the name of the sufferer while keeping the respect
human. In `!suffered(word,divine)` the prefix `!` marks the letter’s
denial of suffering in the divine nature, a different question.

On these readings, Cyril’s anathema (`Cyril12`), Leo’s letter
(`Leo28`), and Cyril’s second letter (`431`) each support
`suffered(word,human)` on their own. To see where the arguments
coincide, we pool their grants in that order.
The [proof explorer](../../casaubon/provenance.py#L17-L91)
records every available last step. A complete *proof tree* traces
the argument back from that step to the witness for each premise.

| Proof | Last step | Grounds in the [local mapping](../../sources/04-ephesus/case.json) |
| --- | --- | --- |
| 0 | Direct | [Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12, grants human suffering. |
| 1 | `passion` | [431](https://www.papalencyclicals.net/councils/ecum03.htm), Cyril II, union and birth, supplies personal identity. Cyril II, suffering, supplies the child's human suffering. |
| 2 | `cross` | Cyril12, Twelve Anathemas, 12, grants human crucifixion. |
| 3 | `cross` | [Leo28](https://www.newadvent.org/fathers/3604028.htm), Letter 28 to Flavian, V, opening paragraph, also grants human crucifixion. |

Proof 0 lets us cite Cyril for suffering. To cite him alongside Leo
for the argument from the cross, we need proof 2. It draws on the
second clause of the very passage cited in proof 0. We can substitute
Leo for Cyril in proof 2 without changing either the premise,
`crucified(word,human)`, or the inference. The result is proof 3.

The explorer’s graph records the crucifixion claim once and lists
both sources under it. That is how **three last steps give four
complete proofs**. All four affirm human suffering. Since the pool
yields no denial `!suffered(word,human)`, the verdict is **SUPPORTED**.

How much of this agreement survives if *dicitur* merely reports what
others say? Withholding Leo’s only grant removes proof 3. The pool
still supports suffering with three proofs, although Leo alone goes
from **SUPPORTED** to **OPEN**. Neither sign follows in that reduced
fragment.

Suppose instead that we take Leo’s phrase about suffering as a
direct assertion as well as a clue to the respect. That hypothetical
extra grant gives Leo two proofs and the pool five. The pooled
verdict alone would conceal both changes.

## Which of the four proofs can decide the verdict?

On the editor’s reading, both Cyril of Alexandria and Leo I give us
grounds to infer the Word’s suffering in the flesh from his crucifixion.
When would we need that inference to establish that he suffered?
Suppose we choose whole passages and decide independently
which rules to allow. A selection is *minimal* if it establishes the
claim and removing any one item would cost us that claim.

To argue from the cross in Cyril (proof 2), we need the second
clause of his twelfth anathema and permission to infer suffering
from crucifixion (`cross`). We can drop that permission and still
cite the first clause for suffering directly (proof 0). If we drop
the anathema, we lose both clauses together. So proof 2 can never
be the only proof left.

The argument from Leo’s letter (proof 3) can stand alone. Suppose
we set aside the anathema. Two passages in Cyril’s second letter
still offer another proof. One identifies Mary’s child with the
Word, and the other says that the child suffered in the flesh.
The rule `passion` then attributes that suffering to the Word (proof 1).

If either passage is missing and we allow `cross`, the verdict
turns on Leo’s *dicitur*. The Son *is said* to have been crucified.
Taking Leo to endorse the attribution gives **SUPPORTED** by proof 3
alone. Taking him merely to report it leaves the question **OPEN**.
In this selection we can neither affirm nor deny that the Word
suffered in the flesh.

On the registered reading the four proofs thus give us **three
minimal sets**. The anathema suffices alone. Leo’s opening paragraph
in section V of Letter 28 needs `cross`, and the identification and
suffering passages in Cyril’s second letter together need `passion`.

The distinction between the two passages in the letter matters
when we turn to divine suffering. Only the suffering passage
denies it. Withdrawing the identification therefore breaks the
letter’s argument for human suffering but leaves that denial
intact. No selection in this pool establishes the opposite of either
signed conclusion.

We can see what the three sets leave out by allowing an editor to
keep just one of the two premises, or grants, from the anathema.
If the editor keeps only the direct affirmation, every selection
of passages and rules still gives the same verdict on human
suffering. Yet the abridged account gives us no way to tell that **Cyril and Leo
both supply the premise of `cross`**.

If the editor keeps only crucifixion, the choice of rule begins to
matter even for Cyril. In a pool limited to the anathema and Leo’s
letter, both witnesses now depend on `cross`. If we also read *dicitur*
as mere report, Cyril’s second clause carries the whole argument.
Accepting `cross` yields **SUPPORTED** and declining it leaves the
question **OPEN** in this fragment. Withdrawing the anathema as a
whole would leave no premise for the rule.

To recover the [passage requirements](#find-minimal-passage-and-rule-requirements)
from a complete family of minimal grant requirements in this example,
we replace each grant by its document and locator, keeping rule
permissions fixed. A reader who selects whole passages meets a
mapped requirement exactly when those passages supply the original
grants and the reader permits the required rules. We then discard
any set that properly contains another.
Both of Cyril’s grants point to the same passage, so the set that
also requires `cross` drops out.

The [antichain argument](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains exactly what these minimal sets preserve. For each sign
(affirmation or denial), a selection succeeds if it contains a
minimal set, since adding evidence cannot undo a proof. Conversely,
any successful selection
can be pared down until nothing more can be removed. Thus the two
families of minimal sets determine every verdict. If we can choose
each input independently, the verdicts also determine both families.
We need only keep the minimal successful selections for each sign.
If passages must travel together, we may be unable to try the
selection that would distinguish two accounts.

## Can a new proof belong to neither witness alone?

Each of our four proofs of suffering draws on one document. For Mary’s title
*Theotokos*, Mother of God, we can build a proof that crosses from
one document to another. The [reading of Cyril’s second letter](../../sources/README.md#where-the-interpretation-enters)
deliberately leaves the title to be inferred, although Cyril discusses
it. The Catholic–Assyrian [1994 declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
grants it directly at “Union and Marian titles”.

The [rule `title`](../../casaubon/corpus.py#L76-L77) asks whom Mary bore
in the flesh and whether that person is God. The declaration attributes
the human birth directly to the Word. Cyril identifies the child
Mary bore in the flesh with the Word, so we can attribute that birth
to the Word by the rule `birth`. Both documents grant `god(word)`.

Pooling Cyril’s letter and the declaration (`431 1994`) gives us two
choices for each premise, hence four inferences alongside the direct
grant. In this new pool the numbering starts again at zero.
Proof 3 draws entirely on 431. Proof 4 keeps Cyril’s argument for
birth but takes divinity from 1994. Neither witness alone supplies
that combination.

Comparing the witnesses separately tells us that each supports the
title. Pooling adds a mixed proof without adding a conclusion. The
[theorem on pooling whole documents](../research/theory.md#one-theorem-about-all-selections)
explains why every signed conclusion of a pool already follows from
one member here. For each registered rule we can find a premise such
that every document supplying it already establishes the conclusion.
For `title` that premise is the Word’s human birth.

We can ask which [documents suffice](../supports/README.md) when
we withdraw other witnesses, or which [rules we need](../sensitivity/README.md)
when we keep all the witnesses. Proof 4 depends both on the rule
`birth` and on the declaration’s grant of divinity. How many proofs
of the title would we lose if we withdrew both?

## Where do the losses overlap?

Of the five proofs that Mary is *Theotokos*, three survive if we
withhold `birth`, the rule that lets us attribute the birth of
Mary’s child to the Word in Cyril’s letter. Alongside the 1994
declaration’s direct grant of the title we have two inferences,
both starting from its account of human birth. If we withhold
the declaration’s grant of divinity instead, we again have three
proofs, but now both inferences rely on Cyril for divinity.

Each withdrawal costs two proofs. They overlap in proof 4 alone,
which takes the birth from Cyril and divinity from the declaration.
Together the withdrawals cost three proofs. The **two surviving
proofs** are the declaration’s direct grant and an inference
combining its birth claim with Cyril’s grant of divinity.

What can we still cite a witness for if we question just one of the
premises attributed to him? In [Vincent of Lérins, *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html)
the question turns on two phrases about how the Word became human.
In the [catalog excerpt](../../sources/catalog.json#L285-L301) on soul
and flesh, *uniendo se homini* supports union even if we hesitate to
give *non confundendo* the technical force of `!fusion` assigned in
[Vincent14](../../sources/05-chalcedon/case.json).

To see what depends on the second phrase, we pair Vincent with the
Second Council of Constantinople. The rule `united` requires union
and explicit denials of fusion and division. The [mapping of 553](../../sources/06-one-nature/case.json) supplies
union and the denial of division from Anathemas 4–5 and a denial of
fusion from 7–8. Thus we have two sources for union, two for the
denial of fusion, and just one for the denial of division. With
Vincent’s denial withheld, either witness can still supply union,
but only the council supplies both denials. Two of the four proofs
of `united` survive, one still citing Vincent. Withholding
the rule `united` itself leaves neither sign derivable in this pool.

The council alone suffices in either reading of Vincent. That is why
a list of minimal document supports misses his contribution, as the
[study of surviving verdicts](../research/shadowed-proofs.md) explains.
Here, as with Cyril’s second clause, a proof we could do without tells
us whose words can sustain the argument. This reading uses the local
excerpt and mappings. The linked edition was unconsulted.

## Reproduction

To see both proofs of the Word’s human suffering in Cyril’s twelfth
anathema, compare the interpreter’s answer with the proof explorer’s
two displays. Run these examples offline from the repository root
with Python 3.10 or newer. Give the document keys followed by the
quoted formula. A leading `!` inside the quotes asks about a denial.

```sh
python3.12 -B -m casaubon source Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)' --limit 1
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)' --limit 2 --compare 0 1
```

The interpreter cites the anathema. At limit 1 the explorer
shows the same direct proof, but `TRUNCATED` warns that the list is
incomplete. The graph above it already shows `cross`. At limit 2 the
comparison puts the direct grant and `cross` side by side at the
conclusion. Only the second proof has a premise. Its source is again
“Twelve Anathemas, 12”. Neither search finds a proof of
`!suffered(word,human)`.

### Separate witnesses and hypothetical readings

Which witnesses support the claim that the Word suffered in the
flesh? The first query pools Cyril’s anathema (`Cyril12`), Leo’s
letter (`Leo28`), and Cyril’s second letter (`431`). The next three
let us check which of the four proofs each document supplies on its own.
The anathema supplies two and each letter supplies one. The last two
queries treat Leo’s *dicitur* as reporting the crucifixion without
endorsing it. We can model that reading by omitting `Leo28`, since
crucifixion is its only grant. For Leo alone this leaves `none`, the empty
selection. The key `seven` selects the council set.

```sh
python3 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)'
python3.12 -B -m casaubon.provenance 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 431 'suffered(word,human)'
python3.12 -B -m casaubon.provenance none 'suffered(word,human)'
```

To count Leo’s phrase about suffering as a direct assertion too,
use the repeatable option `--local`. It adds a hypothetical grant
labelled `local · command line`. Omit it to return to the registered
reading.

```sh
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)' --local 'suffered(word,human)'
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --local 'suffered(word,human)'
```

### Dialogue and certificate

In the [original exchange](../../sources/04-ephesus/dialogue.txt), C reads
Cyril’s second letter (`431`) and asks whether God suffered. Choosing
`flesh` makes this a question about the Word’s human suffering.
Run the exchange with `python3.12 -B -m casaubon run 04`. Lines 2, 15,
and 16 suffice for C’s judgment in a fresh [dialogue](../dialogues/README.md) with no initial
documents, commitments, or readings.

```text
C uses 431
C read suffering flesh
C ? God suffered
```

[Answer 32](../../agda/Sessions.agda#L427-L438) pairs the `passion` proof
with a constructive exclusion of a derivation of the opposite. Forward
closure and backward certificate search share grants and rules. Agda
checks the emitted context for C. What proof will the dialogue keep
if we add Cyril’s anathema and Leo’s letter? In the following trial
A asks the same question explicitly in another fresh session. This
pool lies outside that answer.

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

To display fewer proofs without changing the verdict, set `--limit`.
This positive integer controls how many complete trees appear
for each sign (default **10**). The explorer looks one tree ahead on
each side and marks omissions with `TRUNCATED` or a JSON `truncated`
flag. The graph for both signs and the verdict stay complete.

```sh
python3 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --limit 2 --json
python3 -B -m casaubon.provenance 325 Arius 'priorabsence(word)' --limit 1
python3 -B -m casaubon.provenance none '!union' --local union
```

For Mary’s title *Theotokos*, limit 2 shows two of five trees and
limit 5 shows all five.

The `325 Arius` query asks whether the Word once did not exist.
It gives **BOTH** even at limit 1. In the
[Nicene mapping](../../sources/01-nicaea/case.json),
[Arius](https://www.newadvent.org/fathers/27021.htm), Church History I.4,
close of letter, grants prior absence. [325](https://www.papalencyclicals.net/councils/ecum01.htm),
Closing anathemas §2, denies it. The [local reading](../../sources/01-nicaea/README.md)
keeps existence before the ages separate from prior absence. Equating them
would change the question. Neither sign settles an unrelated query like
`fusion`, which remains **OPEN** in this fragment.

In the last command the local affirmation of `union` makes the
negative query `!union` **OPPOSED**. A denial is a signed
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

To find where two proofs part company, use `--compare`. For a fixed
document order, complete trees under each sign are numbered
from zero. `--compare` takes two distinct tree indices for the signed
query. The numbers in square brackets still select steps within a single
literal.

```sh
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 2 3
python3.12 -B -m casaubon.provenance Cyril12 Leo28 431 'suffered(word,human)' --compare 1 2
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --compare 3 4
python3.12 -B -m casaubon.provenance 431 Nestorius '!suffered(word,divine)' --compare 0 1 --json
```

In the first comparison the `root` row reads `same rule`. Both
proofs end in `cross`. The row marked `first difference` tells us
what changed. At path `0`, the sole premise `crucified(word,human)`
has `[0] Cyril12` on the left and `[1] Leo28` on the right.

In the third comparison the witness changes at path `1`, the second
premise of `title`, `god(word)`. The last command
compares two direct denials in the [case mapping](../../sources/04-ephesus/case.json),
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

In the second comparison of proofs of human suffering, `passion`
and `cross` split at the conclusion.
At path `0`, `passion` requires personal identity and `cross` requires
crucifixion. After a split the table therefore gives descendants
separate rows. A dash marks an unpaired cell and says nothing about
derivability.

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
two tree indices, that sign's `truncated` flag, and ordered `rows`.
Each row gives a path list (empty at the root), claim, relation, and
`left` and `right` choice indices into `report["graph"][claim]`, or
`null` for an unpaired cell.

The comparison uses only visible trees. Adding `--limit 1` to the
first command reports `TRUNCATED` and rejects the pair, which needs
a limit of at least 4. Even in a complete list, a premise common to
one pair may be absent from other proofs.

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
`str.splitlines()` appear as hexadecimal escapes, including `\x85`, `\u2028`,
and `\u2029`. Literal backslashes stay visible unchanged, so a typed `\n`
looks like an escaped newline. The graph and decoded JSON preserve the
original string when that distinction matters.

#### Recover a comparison

When a comparison fails, the explorer checks document keys before
proof numbers. With `Cyril12 Leo82` and `--compare 1 1`, correcting
`Leo82` to the inventory’s `Leo28` reveals that both indices select
the same proof.

```sh
python3.12 -B dialogue.py --sources
python3.12 -B -m casaubon.provenance Cyril12 Leo28 'suffered(word,human)' --compare 1 2
```

Omitting Cyril’s second letter (`431`) from the three witnesses
to human suffering removes `passion`. Cyril’s direct affirmation stays at
0, while the two uses of `cross` move from 2 and 3 to 1 and 2, still
differing at the crucifixion premise.

In Python, invalid selections raise `ValueError`. The function checks
the sign string (query or opposite) before either index. After a sign
error, retry on the same report with `report["query"]` and two distinct
visible indices.

### Count without expanding trees

Use `--count-cap` to count proofs up to a chosen bound without
listing any trees. Cyril’s second letter and the 1994 declaration
together supply five proofs of Mary’s title *Theotokos*. How does
the explorer distinguish an exact count from a lower bound?

```sh
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --count-cap 4
python3.12 -B -m casaubon.provenance 431 1994 'theotokos(mary)' --count-cap 5 --json
```

At cap 4 the output reads `theotokos(mary) · 4 · TRUNCATED` and
`!theotokos(mary) · 0`. At cap 5 both counts fit. JSON and
`capped_proof_counts` map each sign to its `count` and `truncated`
flag. The function takes the inputs of `explore` (signed query,
documents, and local origins) plus a positive integer `cap`. Since
`--count-cap` displays no trees, it excludes `--limit` and `--compare`.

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

A true `truncated` flag means **strictly more** proofs than the cap
for that sign. The counter builds the full acyclic graph, multiplying
the choices at successive premise positions and adding alternative
steps. Each occurrence of a shared premise chooses independently
but reuses the same subtotal. Storing at most `cap + 1` per reachable
literal suffices to detect overflow. The graph itself can still grow.
Invalid caps raise `ValueError` in Python and a command line usage error.

For exact counts, `proof_counts(report)` uses the graph from `explore`,
where premises come before conclusions. It expands no further trees,
though its integers can grow large regardless of the display limit.
Neither counter emits Agda certificates.

#### Recover a count

When counting proofs from Leo’s letter, the explorer checks the
document key before the cap. With `Leo` and `--count-cap 0`,
correcting the unknown key to `Leo28`
reveals the second error, a nonpositive cap. The explorer suggests
the case list for unknown keys and, when expanding or comparing,
also the dialogue inventory with source anchors.

For an unknown predicate in the query or a `--local` assumption, check
the language listing for spelling and argument sorts, here
`suffered(Person,Nature)`. Each error exits with status 2 and leaves
standard output empty.

```sh
python3.12 -B -m casaubon list
python3.12 -B dialogue.py --language
python3.12 -B -m casaubon.provenance Leo28 'suffered(word,human)' --count-cap 1 --json
```

At cap 1 Leo’s single proof by `cross` fits exactly. The opposite
has count zero, and both `truncated` flags are false.

### Count proofs after hypothetical withdrawals

Use `surviving_proof_counts` to see how many proofs remain when
we set aside particular grants or rules. For Mary’s title we
withdraw the 1994 declaration’s affirmation of the Word’s divinity and
the rule `birth`, separately and together. For union without fusion
or division (`united`), we withdraw only Vincent’s denial of fusion.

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
matches a document key. The trial leaves the registry, report, and its
original verdict unchanged.

Withdrawal can only discard trees, so the complete acyclic graph for
both signs from `explore` contains every surviving step. In premises-first
order, count one for a retained leaf and zero for a withdrawn step.
For a retained rule, multiplying premise counts gives every surviving
ordered choice, even when one count is zero. Different last steps give
disjoint trees, so their sum counts each tree once.

The helper expands no trees. Exact Python integers and arithmetic costs
can grow regardless of the display limit. These hypothetical counts
have no Agda certificate.

### Find minimal passage and rule requirements

Which passages and rules suffice to establish that the Word suffered
in the flesh? `minimal_requirements` lists the selections from which
we can remove nothing without losing the conclusion.

We choose whole passages from Cyril’s twelfth anathema (`Cyril12`),
Leo’s Letter 28 (`Leo28`), and Cyril’s second letter (`431`). Two
rules are optional. The rule `cross` infers suffering from crucifixion.
The rule `passion` attributes the suffering of Mary’s child to the
Word once we have identified the two as the same person. The result
gives separate lists for the affirmation and its denial (marked `!`).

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

Even with just one proof tree on display, `proof_counts` counts all
four proofs. The loop prints three minimal selections, each pairing
passages with rule permissions. The empty permissions tuple `()`
beside the anathema tells us that the passage suffices even if we
decline both rules. The last call limits the work to 10 checks,
too few to return the families of minimal selections.

With `unit="passage"` (the default), a document key and exact mapping
locator select all the premises (grants) attributed to that passage
together. With `unit="grant"` the key pairs with a signed claim, as
in `surviving_proof_counts`. Other units
raise `ValueError`. Only rules listed in `rules` are optional. Unmatched
labels have no effect and local grants stay fixed.

The pairs of sorted tuples appear by total size, then lexicographically.
An empty family `()` means the sign is unreachable. The family
`(((), ()),)` contains one empty requirement, so the sign survives
withdrawal of every optional input.

Omit Cyril’s second letter to compare just the two crucifixion
witnesses. Keep `cross` optional in both trials. Change only whether
the editor can withdraw one of the anathema’s grants while keeping
the other.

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

At either scale Leo needs `cross`. Cyril’s anathema affirms both
suffering and crucifixion. Only when we can select those grants
separately does the list include the inference from Cyril’s second
clause alongside his direct affirmation. Keeping the document key
distinguishes the two witnesses even though each supplies
the same formula, `crucified(word,human)`.

The function `minimal_requirements` visits the complete graph from
`explore` in premises-first order without expanding trees. A document
step requires its passage or grant. An optional rule requires its
permission. A fixed rule or local assumption starts with the empty
set. For a rule, we take the union of its initial set with one
alternative from each premise. After each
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

To explore proofs from a dialogue, pass the speakers’ combined
context to `build_graph` or `explore`. Here Arius’s letter affirms
that the Word once did not exist, and the council of Nicaea
(`325`) denies it. The example checks that the graph and
forward closure reach the same claims, then asks for proofs on
both sides of that dispute.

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
Omitting `local`, passing `None`, or supplying an empty mapping adds no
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
Each value lists alternative steps with `document`, `locator`, and `url`,
or `local`, or `rule`, `reason`, and an ordered list of `premises` keys.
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
