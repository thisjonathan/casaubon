# Which direct grants would have to be withdrawn?

Cyril of Alexandria’s twelfth anathema requires readers to confess
that the Word, God’s Son, suffered in the flesh and was crucified in
the flesh. Suppose an editor quotes only the clause about crucifixion.
We can still infer that the Word suffered. Set aside the whole passage
and we lose the very words that let us recover the omitted claim.

How much evidence would we have to give up to lose the conclusion
itself? We begin with what a reader can still infer from a single
clause. Leo’s letter lets us try the same inference on another text,
while Cyril’s second letter gives us an argument that makes no appeal
to the cross. Once we know which premises we would have to
withdraw, we can ask what else we would lose by setting aside the
passages that supply them.

## What survives the loss of one grant?

In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
Cyril repeats σαρκὶ with both παθόντα and ἐσταυρωμένον. The local
gloss of [cyril-cross](../../sources/catalog.json#L125-L140) reads
“The Word of God having suffered in flesh and been crucified in
flesh.” The editor takes the content of the confession as given and
understands “in flesh” in both places to mean in his humanity.
That gives us two *direct grants*, claims we can take straight from
one passage ([Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm),
Twelve Anathemas, 12).

In [Leo’s Latin](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
the difficulty lies in *dicitur*. The catalog transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” and glosses
[leo-cross](../../sources/catalog.json#L141-L155) as “And again the Son of
God is said to have been crucified and buried.” The
[case notes](../../sources/04-ephesus/README.md#god-suffered) take
“is said” to license the attribution to the Son, identify him with the
Word, and draw the human qualification from the surrounding contrast
with divinity. On this reading [Leo28](https://www.newadvent.org/fathers/3604028.htm),
*Letter 28 to Flavian*, V, opening paragraph, supplies crucifixion alone.

Each fragment alone supports the claim that the Word suffered in the
flesh, `suffered(word,human)`. Each row starts afresh with just the
named fragment and withholds one grant from the
[case mapping](../../sources/04-ephesus/case.json). The rules stay fixed.

| Fragment | Grant withheld | Verdict | Surviving ground |
| --- | --- | --- | --- |
| `Cyril12` | `crucified(word,human)` | SUPPORTED | Cyril names suffering directly. |
| `Cyril12` | `suffered(word,human)` | SUPPORTED | Crucifixion entails suffering by `cross`. |
| `Leo28` | `crucified(word,human)` | OPEN | Neither sign follows. |

Although both withdrawals from Cyril leave suffering SUPPORTED, only
the second answer depends on the [inference from crucifixion](../../casaubon/corpus.py#L70-L73).
With both clauses in place, the [dialogue trace](../../casaubon/dialogue.py#L112-L134)
keeps the direct proof it finds first. Withholding the suffering clause
reveals how Cyril’s reader can reason from exactly what Leo supplies.

The [Agda argument](../../agda/KnowledgeOrder.agda#L1228-L1254) shows
that every derivation from the intact anathema carries over to Leo’s
fragment. Where Cyril grants suffering directly, `Letters.changed-proof`
shows how Leo’s crucifixion premise and `cross` replace that step.

Cyril’s repeated σαρκὶ gives us little textual reason to separate his
clauses. Leo’s *dicitur* gives us a reason to try the last withdrawal.
If Leo merely reports what others say, we lose his only premise.
OPEN means that neither suffering nor its denial follows from this
fragment under these rules.

## How much would the three witnesses have to lose?

Cyril’s [second letter](https://www.papalencyclicals.net/councils/ecum03.htm)
offers an argument independent of either crucifixion grant. In `431`,
“Cyril II, union and birth” identifies Mary’s child with the Word
(`sameperson(child,word)`), while “Cyril II, suffering” attributes
suffering in the flesh to the child (`suffered(child,human)`). The rule
`passion` lets us change the name of the sufferer without changing the
respect in which he suffered.

We now have four proofs that the Word suffered in the flesh. The
anathema gives us two, and each letter gives us one. If we can set
aside only [whole documents](../supports/README.md#which-documents-suffice-for-each-sign),
**all three must go**. Each would suffice on its own. Cyril counts
twice here because we can keep one of his texts without the other.

How much of the second letter can we keep if we pool the evidence
and withdraw individual grants? In the pooled report, grant **1**
identifies the child with the Word and grant **2** attributes
suffering to the child. The grants in the table above follow as
**3**, **4**, and **5** in row order.

We must withdraw the direct assertion of suffering in the anathema
(**4**). We must also withdraw crucifixion from both Cyril (**3**)
and Leo (**5**), since either attribution alone lets us infer
suffering by `cross`. That leaves the proof from the second letter.
Here `passion` needs **both** premises, so we can keep either one
as long as we give up the other.

The report gives the two ways to make that choice. If we withdraw
**1, 3, 4, 5**, we can still say that Mary’s child suffered, but we
can no longer identify him with the Word. If we withdraw **2, 3, 4, 5**,
we retain the identification but lose the premise that the child
suffered. All other grants stay in the pool. These are the only
*minimal* withdrawals that leave the Word’s suffering in the flesh
OPEN. Restoring any one of the four grants brings back a proof.

If *dicitur* merely reports another’s words, **5** drops out of both
lists from the outset. The pool still answers SUPPORTED on Cyril’s
authority. A [comparison](../dialogues/README.md#choosing-the-documents)
loses the shared conclusion because it asks what each witness can
establish separately, and Leo can no longer establish it.

## What else goes with the passage?

The repetition of “in flesh” suggests keeping Cyril’s two clauses
together. Casaubon treats as one passage all the grants the editor
groups under the same document key and exact locator. For `Cyril12`
alone, one passage trial takes SUPPORTED to OPEN. The three grant
trials test each clause separately and then both together.

On the editor’s reading of *dicitur*, Leo still supplies crucifixion
even after we set aside the anathema. So we must also withdraw Leo’s
opening paragraph in V. That leaves the two passages in Cyril’s
second letter on which `passion` depends. We can withdraw either
passage if we ask only about suffering in
the flesh. Suppose we also want to keep Cyril’s grounds for denying
that the Word suffered **in his divinity**.

The [case mapping](../../sources/04-ephesus/case.json) places the pool’s
only explicit denial of divine suffering, `!suffered(word,divine)`,
alongside the child’s suffering in the flesh. If we set aside
**Cyril II, suffering** along with the anathema and Leo’s paragraph,
both questions become OPEN. To preserve the denial we can set aside
**Cyril II, union and birth** instead. We lose all six grants there,
including the identity needed by `passion`. The question about
suffering in the flesh becomes OPEN, but the denial keeps the
question about divine suffering OPPOSED.

The [partition argument](../research/fragile-readings.md#what-changes-when-a-whole-passage-is-withheld)
explains all three ways of counting losses. For each proof, mark the
grants it uses, the passages they come from, or the witnesses that
supply them. A proof survives exactly when all its marked sources
remain. To lose the conclusion we must therefore withdraw at least
one marked source from **every proof**.

## What connects the passion to Mary’s title?

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity took its beginning from Mary.
How then can he call her Mother of God?

The [editor’s reading of the letter](../../sources/README.md#where-the-interpretation-enters)
reconstructs the title from the identity of the person Mary bore.
Just as `passion` attributes the child’s suffering to the Word,
`birth` attributes the child’s human birth from Mary to him. Since
the Word is God, `title` gives Mary the title *Theotokos*.

In `431` alone both conclusions are SUPPORTED. Withholding their shared
premise, `sameperson(child,word)`, leaves both OPEN. If we keep it,
we must break each argument separately by withholding the child’s
suffering and either his human birth from Mary or the Word’s divinity.
Each pair is minimal because restoring one premise restores the
attribution of suffering and restoring the other restores the title.
Recording the title directly as an additional grant would leave the
initial answers unchanged but preserve the title through all three
withdrawals.

The same reasoning gives all minimal withdrawals for any two verdicts.
Combine one minimal withdrawal for each. Both changes persist because
further deletions cannot restore a lost affirmation or denial. Conversely,
any withdrawal changing both contains a minimal withdrawal for each,
found by restoring premises separately for each question. So we keep
exactly the unions that contain no smaller successful union.

At passage scale, withdrawing “Cyril II, union and birth” alone removes
the identity and both other premises for the title. Adding “Cyril II,
suffering” would be redundant.

## A signed question with BOTH

If the witnesses disagree, a verdict can change while one side still
has a proof. At Nicaea the [closing anathemas, §2](https://www.papalencyclicals.net/councils/ecum01.htm)
deny that the Son once lacked existence. The [Nicene mapping](../../sources/01-nicaea/case.json)
records under `325` the denial `!priorabsence(word)`. Near the close of
[his letter to Eusebius](https://www.newadvent.org/fathers/27021.htm)
(Theodoret, *Church History* I.4), `Arius` affirms the proposition.

Asked about the **denial**, the pool answers BOTH because it has
grounds for each side. Withdrawing the council’s denial leaves only
Arius’s affirmation, so the answer to this question is OPPOSED.
Withdrawing the affirmation instead leaves the denial SUPPORTED.
Removing both yields OPEN, but losing every proof of **either** side
already changes the verdict.

This depends on keeping existence before the ages (`beforeages(word)`)
separate from the denial of prior absence. If the former implied the
latter, Arius himself would supply the denial even after we withdrew
the council’s grant.

## Replay the baseline

Only local catalog records, mappings, and notes were consulted. The
external links identify editions and translations. Leo’s later letter
serves as a comparison with Cyril, separate from the proceedings at
Ephesus.

The examples run offline from the repository root. A fresh
`python3.12 -B dialogue.py` session has no documents, local grants, or
readings.

```text
use 431 Cyril12 Leo28
A ? God suffered
A read suffering flesh
A ? God suffered
```

The first question is AMBIGUOUS. The reduced exchange omits it.

```text
use 431 Cyril12 Leo28
A read suffering flesh
A ? God suffered
```

Both sessions end with SUPPORTED from `Cyril12`. A’s choice of
`flesh` resolves “God suffered” to `suffered(word,human)`. Without a
speaker’s readings, the retraction command and `analyze` require the
typed formula itself. A leading `!` asks about a denial.

With Leo alone, withdrawing crucifixion takes the `flesh` answer from
SUPPORTED by `cross` to OPEN. The `divinity` reading keeps the same
subject but asks `suffered(word,divine)`. This starts OPEN, with no
evidence on either side to withdraw. Reading Leo’s contrast as an
explicit denial would give OPPOSED. The [local reading](../../sources/04-ephesus/README.md#god-suffered)
uses it only to locate the crucifixion in the flesh.

The searches below recover the excerpts and test the fragments
separately before pooling them. Neither single withdrawal from
`Cyril12` appears among the solutions because neither changes the verdict.

```sh
python3.12 -B -m casaubon catalog cyril-cross
python3.12 -B -m casaubon catalog crucifixus
python3.12 -B -m casaubon.retractions 'suffered(word,human)' --doc Cyril12 --max-checks 3
python3.12 -B -m casaubon.retractions 'suffered(word,human)' --doc Leo28 --max-checks 1
python3.12 -B -m casaubon.retractions 'suffered(word,divine)' --doc Leo28 --max-checks 1
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --max-checks 31
python3.12 -B -m casaubon.retractions '!priorabsence(word)' \
  --doc Arius --doc 325 --max-checks 3 --json
```

## Which passage would the withdrawal affect?

For Leo, `--excerpts` prints `leo-cross (la)` beside the numbered
grant of crucifixion. The catalog link identifies the premise.
The step to suffering comes from `cross`.

```sh
python3.12 -B -m casaubon.retractions 'suffered(word,human)' --doc Leo28 --max-checks 1 --excerpts
python3.12 -B -m casaubon catalog leo-cross
```

Matching by document key and exact signed grant keeps Cyril’s
`cyril-cross (grc)` distinct from Leo’s excerpt even in the pool.
Both eligible grants from `431` show `[]` (“no linked excerpt”).
They still supply `passion`. Excerpt links affect neither trials nor
budget.

With `--excerpts --json` or `analyze(..., excerpts=True)`, grants in
`eligible` and `remove` gain an `excerpts` list, omitted by default.
Each reference gives the catalog ID, language, work, and locator
(“V, opening paragraph” for Leo’s Latin). The grant keeps its own
document locator and URL.

## Withdrawing whole passages

```sh
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --passages --max-checks 15 --excerpts
```

The report numbers passages afresh. In the grant report **1** was
the identity of the child with the Word. Here **1** is “Cyril II,
suffering” and **2** is “Cyril II, union and birth”. The anathema
and Leo’s paragraph are **3** and **4**. So the line
`Hypothetically withdraw [1, 3, 4] → OPEN` describes the withdrawal
that also removes the denial of divine suffering. The other solution,
`[2, 3, 4]`, preserves it. Both lines end in OPEN because the
command asks only about suffering in the flesh.

A single grant used in a proof on either side brings its whole
passage into the search. In “Cyril II, union and birth” the identity
does that work, though only `!originates(mary,divine)` carries the
`cyril-birth` link. With `--passages` or `analyze(..., passages=True)`,
`passages` is true and each entry in `eligible` and `remove` lists
`document`, `locator`, and all its `grants` in claim order.

The four eligible passages give 15 trials. A limit of 10 covers the
four singles and six pairs, stopping before either solution of three
passages.

## Testing two verdicts together

```sh
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --second-query 'theotokos(mary)' --doc 431 --max-checks 15
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --second-query 'theotokos(mary)' --doc 431 --passages --max-checks 3 --json
```

The first search checks all 15 nonempty subsets of four grants.
The second checks three subsets of two passages. With a limit of one,
the passage search tries “Cyril II, suffering” first. The title still
follows, so the truncated report contains no solution.

```python
from casaubon.retractions import analyze

r = analyze("suffered(word,human)", second_query="theotokos(mary)", docs=["431"])
assert r["baseline"] == r["second_baseline"] == "supported"
assert len(r["solutions"]) == 3
```

Both questions contribute to one list of eligible grants or passages.
Each trial costs one check and answers both from the same surviving
premises and their consequences. Text gives verdicts in query order.
Only a joint search adds `second_query` and `second_baseline` to JSON
and Python reports and `second_status` to each solution.

## Reading a partial report

The Python function returns the same data as JSON. With just one
check the Nicene example reaches the withdrawal of the denial
before it can try the affirmation.

```python
from casaubon.retractions import analyze

r = analyze("!priorabsence(word)", docs=["Arius", "325"], max_checks=1)
assert r["baseline"] == "both" and r["checked"] == 1 and r["truncated"]
first = r["solutions"][0]
assert first["status"] == "opposed"
assert first["remove"][0]["locator"] == "Closing anathemas §2"
```

## Scope and limits

The [search](../../casaubon/retractions.py) follows every enabled proof
of the claim or its denial for either question in the
[provenance graph](../provenance/README.md). Grants outside these proofs
can go without affecting the answer, though they may share a passage
with one that matters. By default each `eligible` row gives a document,
signed claim, locator, and URL. A claim counts once per document.
Each trial removes the selected attributions before pooling identical
claims, so Leo can still supply what we withdraw from Cyril. The rules
then yield all consequences afresh. Documents and sessions stay unchanged.

Each eligible grant or passage can stay or go. The unchanged baseline
is free, so a complete search takes 2^n − 1 checks for n eligible units.
Time, memory, and output can grow exponentially. Of the **31 nonempty
withdrawals** from the five pooled grants, the first 25 cover all
singles, pairs and triples. An empty report then misses both solutions.

The search proceeds by size, then by document key and claim or, for
passages, document key and locator. Even at cutoff, every reported
withdrawal is inclusion-minimal, though sizes can differ. By the
[law of preservation under inclusion](../../agda/README.md#when-can-a-verdict-change),
deleting more premises under fixed rules cannot restore a lost sign.
If a smaller subset already sufficed, restoring any one item outside
it would still leave the verdict changed. The search has already
checked every such restoration.

The command requires one or more case-sensitive `--doc` keys. Duplicates
count once and Python also accepts an empty list. Neither interface
supplies implicit grants, readings or aliases.

The nonnegative integer `max_checks` defaults to 4096. TRUNCATED
(`truncated: true` in JSON) means trials remain. Both complete and
truncated reports exit successfully. Invalid command-line input exits
with code 2. A single OPEN question finishes even at zero because it
has no eligible grants. A second question can supply trials, though
withdrawal cannot change the OPEN answer.

A signed denial differs from a constructive proof that no derivation
exists. Forward closure and backward certificate search share premises
and rules. [Agda](../../agda/README.md#what-the-check-establishes)
checks emitted contexts. These hypothetical trials emit no certificates.

```sh
python3.12 -B -m unittest tests.test_retractions
python3.12 -B -m unittest tests.test_guide_retractions
```
