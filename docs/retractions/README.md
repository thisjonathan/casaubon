# Which direct grants would have to be withdrawn?

Cyril’s twelfth anathema requires confession that the Word suffered
in the flesh and was crucified in the flesh. Suppose we hesitate to
grant the first claim. How much of the case for the Word’s suffering
have we lost?

**Even within the anathema, the second claim suffices.** We can see
what survives the withdrawal by turning to Leo’s letter to Flavian.
On the reading adopted here, Leo starts with just what we have left
in Cyril. Withholding the attribution of crucifixion to the Son
would therefore cost Leo his only ground for affirming suffering.

## What survives the loss of one grant?

In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
the Greek repeats σαρκὶ with both παθόντα and ἐσταυρωμένον. The
local gloss of [cyril-cross](../../sources/catalog.json#L125-L140)
reads “The Word of God having suffered in flesh and been crucified in
flesh.” Taking the content of the confession as given and “in flesh”
as specifying the human respect in both places, the editor records
two premises, or *direct grants*, at one locator
([Cyril12](https://www.papalencyclicals.net/councils/ecum03.htm), Twelve Anathemas, 12).

In [Leo’s Latin](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
the difficulty lies in *dicitur*. The catalog transcribes
“Et rursum Filius Dei crucifixus dicitur ac sepultus” and glosses
[leo-cross](../../sources/catalog.json#L141-L155) as “And again the Son of
God is said to have been crucified and buried.” The
[case notes](../../sources/04-ephesus/README.md#god-suffered) take
“is said” to license the attribution to the Son, identify him with the
Word and draw the human qualification from the surrounding contrast
with divinity. On this reading [Leo28](https://www.newadvent.org/fathers/3604028.htm),
*Letter 28 to Flavian*, V, opening paragraph, supplies crucifixion alone.

Each fragment initially answers SUPPORTED to the question whether the
Word suffered in the flesh, `suffered(word,human)`. Each row starts
afresh with just the named fragment and withholds one grant from the
[case mapping](../../sources/04-ephesus/case.json).

| Fragment | Grant withheld | Verdict | Surviving ground |
| --- | --- | --- | --- |
| `Cyril12` | `crucified(word,human)` | SUPPORTED | Cyril names suffering directly. |
| `Cyril12` | `suffered(word,human)` | SUPPORTED | Crucifixion entails suffering by `cross`. |
| `Leo28` | `crucified(word,human)` | OPEN | Neither sign follows. |

The first two verdicts coincide even though only the second depends
on the [inference from crucifixion](../../casaubon/corpus.py#L70-L73).
SUPPORTED alone cannot tell us whether the proof used `cross`. Even
the [dialogue trace](../../casaubon/dialogue.py#L112-L134) for the intact
anathema hides that possibility because it keeps the direct proof it
finds first. The [Agda argument](../../agda/KnowledgeOrder.agda#L1228-L1254)
goes further. Every derivation from the intact anathema can be
transported to Leo’s fragment. Where Cyril grants suffering directly,
`Letters.changed-proof` shows exactly how Leo’s crucifixion premise
and `cross` replace that step.

The last row gives the consequence of reading *dicitur* as mere report.
OPEN describes the limits of this fragment and its rules. In Cyril’s
case, the repetition of σαρκὶ gives us reason to read the two clauses
together. Withholding just one grant tests what the other can establish
even if we have little textual reason to separate them.

## How much would the three witnesses have to lose?

Cyril’s [second letter](https://www.papalencyclicals.net/councils/ecum03.htm)
offers an argument independent of either crucifixion grant. In `431`,
“Cyril II, union and birth” identifies Mary’s child with the Word
(`sameperson(child,word)`), while “Cyril II, suffering” attributes
suffering in the flesh to the child (`suffered(child,human)`). The rule
`passion` lets us change the name of the sufferer without changing the
respect in which he suffered.

Each [whole document](../supports/README.md#which-documents-suffice-for-each-sign)
therefore suffices alone. To undo the pooled conclusion we have to
break **every proof**. The report numbers the two premises of
`passion` **1** and **2** in the order just given. Grants **3**, **4**
and **5** are the three rows of the table in order. Losing **3** alone
leaves Leo’s attribution **5** available to `cross`, even if we also
withhold Cyril’s direct grant **4**.

Once we have withdrawn both crucifixion grants and the direct grant
of suffering, we still have to withhold either the identification of
the child or the attribution of suffering to him.
The only inclusion-minimal sets that leave the question OPEN are
**1, 3, 4, 5** and **2, 3, 4, 5**. Restoring any one member restores
support. All other grants stay in the pool.

On the rival reading of *dicitur*, **5** would already be absent from
both sets. The pool would still answer SUPPORTED, although Leo would
cease to be an independent witness. A
[comparison](../dialogues/README.md#choosing-the-documents) would lose
the shared conclusion because it retains only what each fragment
establishes separately. Pooling lets a proof draw on all surviving
premises together.

## What else goes with the passage?

The two ways of breaking Cyril’s argument look interchangeable until
we ask whether the Word suffered **in his divinity**. The
[case mapping](../../sources/04-ephesus/case.json) places the explicit
denial `!suffered(word,divine)` alongside the child’s suffering in the
flesh. If we withhold the whole passage, we lose both judgments.

A passage comprises every direct grant under one document key and
one exact locator in that editorial mapping. These boundaries reflect
the editor’s grouping. In `Cyril12`, for instance, the two clauses of
the confession now stand or fall together. With Cyril’s anathema alone,
one passage trial takes SUPPORTED to OPEN where the default search
takes three grant trials. The withdrawal is hypothetical. The registered
text, grants and rules stay fixed.

In the pool, both minimal withdrawals take away the anathema and
Leo’s opening paragraph in V. Withholding **Cyril II, suffering** as
the third passage leaves both the human and divine questions OPEN.
Withholding **Cyril II, union and birth** instead removes all six of
its grants, including the identification on which `passion` depends.
The human question again becomes OPEN, but the surviving denial
keeps the divine question OPPOSED. Requiring both verdicts to change
would therefore select only the withdrawal that includes the suffering
passage.

This is an instance of the [partition argument](../research/fragile-readings.md#what-changes-when-a-whole-passage-is-withheld).
A proof survives exactly when every passage supplying one of its
premises survives. A change therefore requires hitting every proof
of at least one initially derivable sign. When both signs have proofs,
losing just one already matters.

## What connects the passion to Mary’s title?

Returning to Cyril’s second letter alone changes the significance of
the other passage. In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109),
Cyril denies that the Word’s divinity took its beginning from Mary.
That denial leaves a question about the person she bore. The
[editor’s reading of the letter](../../sources/README.md#where-the-interpretation-enters)
uses the same identification twice. Just as `passion` attributes the
child’s suffering to the Word, `birth` attributes the child’s human
birth from Mary to him. Since the Word is God, `title` then gives
Mary the title *Theotokos*.

Both conclusions are SUPPORTED in `431`. Withholding
`sameperson(child,word)` alone leaves both OPEN. **Even if we retain
the identification, we can still break both arguments.** We must then
withhold the child’s suffering and either his human birth from Mary
or the Word’s divinity. Each pair is minimal because restoring the
suffering restores one conclusion and restoring the other premise
restores the title. Recording the title directly as an additional
grant would preserve the initial answers, yet all three withdrawals
would leave that direct ground intact.

The partition argument explains why these three possibilities exhaust
the choices. For any two verdicts, take one minimal withdrawal for each
and form their union. Both changes persist because further deletions
cannot restore a lost sign. Conversely, any withdrawal changing both
contains a minimal withdrawal for each, found by restoring premises
separately for each question. Thus the joint solutions are exactly
the inclusion-minimal unions. At passage scale, “Cyril II, union and
birth” already removes the identity along with both other premises
for the title. Adding “Cyril II, suffering” would be redundant.

## A signed question with BOTH

If the witnesses disagree, a verdict can change while one side still
has a proof. At Nicaea the [closing anathemas, §2](https://www.papalencyclicals.net/councils/ecum01.htm)
deny that the Son once lacked existence. The [Nicene mapping](../../sources/01-nicaea/case.json)
records under `325` the denial `!priorabsence(word)`. Near the close of
[his letter to Eusebius](https://www.newadvent.org/fathers/27021.htm)
(Theodoret, *Church History* I.4), `Arius` affirms the proposition.

Asked about the **denial**, the pool answers BOTH. Withdrawing the
council’s denial leaves the query OPPOSED, while withdrawing Arius’s
affirmation leaves it SUPPORTED. Removing both yields OPEN, but either
single withdrawal already changes the verdict. If existence before
the ages (`beforeages(word)`) implied the denial, Arius himself would
supply it and the first withdrawal would fail. The fragment keeps the
two claims separate.

## Replay the baseline

The examples run offline from the repository root. Only local catalog
records, mappings and notes were consulted. The external links identify
editions and translations. Leo’s later letter serves as a comparison
with Cyril, separate from the proceedings at Ephesus.

A fresh `python3.12 -B dialogue.py` session begins with no documents,
local grants or readings.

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

Both sessions end with SUPPORTED on the strength of `Cyril12`.
In dialogue, A’s choice of `flesh` tells us which question “God suffered”
expresses. Neither the retraction command nor `analyze` has a speaker’s
readings to consult, so both require a signed typed formula. A leading
`!` asks about an explicit denial.

With Leo alone, the two readings keep the Word as the subject but
change the respect in which he is said to suffer. On the `flesh` reading,
`cross` takes us from crucifixion to `suffered(word,human)`. Withdrawing
Leo’s one grant changes SUPPORTED to OPEN. On the `divinity` reading,
`suffered(word,divine)` is OPEN from the start. The fragment supplies
no ground for either sign, so there is no eligible grant to withdraw.
Reading Leo’s contrast as an explicit denial of divine suffering would
make this second answer OPPOSED. The [local reading](../../sources/04-ephesus/README.md#god-suffered)
uses the contrast only to locate the crucifixion in the flesh.

The following searches recover the excerpts and test the fragments
separately before pooling them. Only minimal changes appear in the
withdrawal report, so Cyril’s two single withdrawals leave no entry.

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

Leo’s answer about suffering depends on a passage cataloged under
crucifixion. The optional `--excerpts` flag shows `leo-cross (la)`
beside the numbered grant that the hypothetical withdrawal removes.
The link belongs to Leo’s premise, while the inference to suffering
belongs to `cross`.

```sh
python3.12 -B -m casaubon.retractions 'suffered(word,human)' --doc Leo28 --max-checks 1 --excerpts
python3.12 -B -m casaubon catalog leo-cross
```

With `--excerpts --json` or `analyze(..., excerpts=True)`, each grant
in `eligible` and in a solution’s `remove` list gains an `excerpts` list.
Each reference gives the catalog ID, language, work and passage locator.
For Leo the Latin locator is “V, opening paragraph”. The grant retains
its own document locator and URL. Both interfaces omit the list by
default.

Matching requires the same document key and exact signed direct grant.
Thus Cyril’s crucifixion grant leads to `cyril-cross (grc)` even when
pooled with Leo’s. The two eligible grants from `431` have `[]`
(“no linked excerpt”). This gap in catalog coverage leaves both
premises available to `passion`. References change neither the
withdrawals tested nor the check budget.

## Withdrawing whole passages

```sh
python3.12 -B -m casaubon.retractions 'suffered(word,human)' \
  --doc 431 --doc Cyril12 --doc Leo28 --passages --max-checks 15 --excerpts
```

With `--passages` or `analyze(..., passages=True)`, the report sets
`passages` to true. Each entry in `eligible` and `remove` gives a
`document`, a `locator` and all its `grants` in claim order. One grant
on a proof route for either sign suffices to qualify the passage.
Excerpt links still belong to individual grants. For instance,
`cyril-birth` accompanies only `!originates(mary,divine)`, even though
the identity premise brings that passage into the search.

Each nonempty subset costs one check, in order of size and then
document key and locator. The four eligible passages give 15 trials.
A limit of 10 exhausts the four singles and six pairs, so the report
is truncated before either three-passage solution appears.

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

Both signed formulas contribute routes for either sign to one list
of eligible units. Each trial costs one check and evaluates both
questions against the same closure of surviving grants. The text
lists verdicts in query order. JSON and Python add `second_query`
and `second_baseline` to the report and `second_status` to each
solution only when a second question is supplied.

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

In the default pooled example, five eligible grants give **31 nonempty
withdrawals**. Each grant can stay or go, and the unchanged baseline is
free. A complete search takes 2^n − 1 checks for n eligible grants or
n eligible passages, depending on the mode. Time, memory and output can
grow exponentially. The first 25 checks here exhaust withdrawals of
one, two or three grants without finding a change. An empty list at
that point would miss both solutions.

The [search](../../casaubon/retractions.py) follows every enabled route
to either sign in the [provenance graph](../provenance/README.md).
In grant mode each `eligible` row gives a document, signed claim, locator and URL.
A claim occurs at most once per document. Trials filter attributions
before pooling identical surviving claims and computing fresh forward
closure. They leave documents and sessions unchanged.

The [law of preservation under inclusion](../../agda/README.md#when-can-a-verdict-change)
explains why checking one restoration at a time suffices. Under the
fixed rules, removing premises can only disable proofs.
A grant outside those routes cannot by itself affect the answer,
though it may belong to a passage that does. Within each size the
search orders grants by document key and claim, or passages by
document key and locator. If a proper subset already changed the
verdict, we could restore a grant or passage outside that subset and
the lost sign would still be absent. Every such restoration came
earlier, so reported sets are inclusion-minimal even at cutoff.
Their sizes can differ.

The command accepts a typed signed query and one or more `--doc`
options. Keys are case-sensitive and duplicates count once. The API
also accepts an empty document list. Neither interface supplies
implicit grants, readings or aliases. The nonnegative integer
`max_checks` defaults to 4096. TRUNCATED (`truncated: true` in JSON)
means trials remain. A single OPEN query has no eligible grants and
completes even at zero. In a joint search the other question can
still contribute trials, though an OPEN answer cannot change by
withdrawal. Complete and truncated reports both exit
successfully. Invalid command-line input exits with code 2.

A signed denial is distinct from a constructive proof that no derivation
exists. Forward closure and backward certificate search share premises
and rules. [Agda](../../agda/README.md#what-the-check-establishes) checks
emitted contexts. These hypothetical withdrawals emit no certificates.

```sh
python3.12 -B -m unittest tests.test_retractions
python3.12 -B -m unittest tests.test_guide_retractions
```
