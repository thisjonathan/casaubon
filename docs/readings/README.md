# Compare readings of a phrase

How can the [Cairo agreement of 2014, §8](../../sources/07-wills/README.md)
affirm one will in Christ while acknowledging two? On the local reading
of §8, each of Christ’s two natures, human and divine, has its own power
of willing. When the agreement speaks of one will, it attributes that
will to the person who acts. A claim of one *natural* will would still
contradict the passage.

Could we cite Constantinople III for both counts? In the
[wills dialogue](../../sources/07-wills/dialogue.txt) two readers put
different questions to the council before one of them brings in Cairo.
Their exchange shows how far we can get by clarifying “one will”.
The [counterpositions](#where-the-disagreement-survives) show where
disagreement persists even when the speakers count the same thing.
A [comparison of Cyril and Leo](#trace-a-grant-to-an-excerpt) takes up
the converse difficulty. When two writers give us grounds for the
same answer, can we credit them with the same argument?

## Read the results

A and B begin with the same clauses of the council’s *Exposition of
faith* (`681`). When A first asks about “one will”, Casaubon replies
**AMBIGUOUS**. We need to know what A is counting before we can say
whether the council agrees. Choosing a reading tells us which claim
to examine without committing A to its truth.

The two rows below spell out the alternatives. **Down the `681`
column**, we can compare A’s and B’s readings against the same clauses.
**Across either row**, the question stays fixed and we hear each
witness separately. The `2014` column gives Cairo’s answer alone.

| Reading of “one will” | Signed question | 681 | 2014 |
| --- | --- | --- | --- |
| natural | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| personal | `count(personalwills,one)` | OPEN | SUPPORTED |

A asks whether Christ has just one natural faculty of willing. The
[mapping of natural volitions and action](../../sources/07-wills/case.json#L16-L21)
records two as a *grant*, a premise the editor takes directly from the
passage. The [rule for exact counts](../../casaubon/corpus.py#L94-L101)
excludes one because both counts concern natural faculties. That is
why A’s claim is **OPPOSED** even though the human will follows the
divine will. To take their agreement (`concord`) for identity would
contradict the council’s count.

For B, the question is whether the person who acts has one personal
will. The council counts one acting subject, but no rule transfers
that count to personal wills. B’s question is precise, yet it remains
**OPEN** because neither the claim nor its denial follows from the
selected clauses and rules.

B now asks exactly the same question after adding Cairo to the
council. The dialogue gives **SUPPORTED**. To see whether B needs
both witnesses, we can follow the personal row across the table.
Cairo alone suffices. The editor takes one personal will directly
from [§8](../../sources/07-wills/case.json#L34-L39), alongside two
natural faculties. Crediting the council with B’s answer would
read §8 back into the *Exposition*.

The [result about pooling whole documents](../research/theory.md)
explains why we can always look for a single witness in a case
like this. With the registered rules and the grants of whole
documents in this edition, every conclusion from a pool already
follows from at least one member. In the next exchange one speaker goes
beyond those documents to dispute the council’s count.

## Where the disagreement survives

In [case 11](../../sources/11-counterpositions/README.md), both speakers
count natural wills. `Third` accepts the council’s two and `Monothelite`
grants exactly one. The name marks a hypothetical position and identifies
no historical witness.

These four lines from the [full exchange](../../sources/11-counterpositions/dialogue.txt#L37-L43)
retain [Third’s initial document](../../sources/11-counterpositions/dialogue.txt#L9)
and both questions about the pair. The ampersand brings the two speakers’
premises together, so the questions specify the counts explicitly.

```text
Third uses 681
Monothelite + count(naturalwills,one)
Third&Monothelite ? count(naturalwills,two)
Third&Monothelite ? count(operations,two)
```

Although the council counts two natural wills and two activities,
only the former receives **BOTH**. One natural will entails a denial
of two wills and says nothing about activities, so the council’s
second count remains **SUPPORTED**.

The [two Agda certificates](../../agda/Sessions.agda#L1634-L1668)
make the distinction precise. For wills the second proof derives
the denial. For activities it shows that any derivation of the denial
from these premises would lead to a contradiction. That proves the
denial is underivable in this context.

## Trace a grant to an excerpt

On the `flesh` reading, “God suffered” means that the Word, God’s Son,
suffered in his humanity. Both excerpts oppose the denial
`!suffered(word,human)`. Switching to `divinity` asks whether the same
subject suffered in his divine nature, a question neither excerpt
settles. To see what the authors share on the first reading, trace
each proof back to the words that warrant its grants.

| Document and passage | Words in the local catalog | Grounds for affirming suffering in the flesh |
| --- | --- | --- |
| `Cyril12`, Anathema 12, [cyril-cross](../../sources/catalog.json#L125-L140) | παθόντα σαρκὶ | The required confession supplies `suffered(word,human)` directly. |
| `Leo28`, Letter 28, V, opening paragraph, [leo-cross](../../sources/catalog.json#L141-L155) | crucifixus dicitur | The sole grant is `crucified(word,human)`. The rule `cross` derives suffering. |

The [local readings](../../sources/04-ephesus/README.md#god-suffered)
take Cyril’s “in the flesh” as the human respect. In Leo the editor
identifies the Son with the Word, takes “is said” as an attribution
and draws the human qualification from the following contrast.
If Leo were merely reporting what others say, withholding the grant
would leave suffering in the flesh open for `Leo28`.

The table shows only one proof per sign, so it can obscure an
agreement. Cyril also supplies crucifixion. Both arguments can
therefore proceed by the [rule *cross*](../../casaubon/corpus.py)
that crucifixion entails suffering, though the excerpts alone do
not establish that rule. Only Cyril’s excerpt lets us dispense with it.

The catalog credits Early Church Texts for the Greek and Latin Wikisource
for the Latin. The linked editions were not consulted here.

## Reproducing the comparisons

Run these commands offline from the repository root. The first compares
the documents separately. The two dialogues show what each speaker adds.

```sh
python3 -m casaubon.readings 'one will' 681 2014
python3 -m casaubon run 07
python3 -m casaubon run 11
python3 -m casaubon.readings 'one nature' 553 --reading union
python3 -m casaubon.readings '!God suffered' 431 Nestorius Cyril12 Leo28 --json
python3 -m casaubon.readings 'one hypostasis' 362 Tert25
python3 -m casaubon.readings '!God suffered' Cyril12 Leo28 --reading flesh --with-passages
python3 -m casaubon.readings 'one will' 681 --with-passages
```

`python3 dialogue.py --language` lists registered phrases and senses,
and `python3 -m casaubon list` lists case-sensitive document keys.
The ordinary table requires at least one key and keeps the first
occurrence of each. Phrase case and extra whitespace are ignored.
A single leading `!` asks about the denial. Unknown phrases (including
raw formulas), unavailable readings and unknown keys give an error on
stderr and exit 2. `python3 -m casaubon source` accepts raw formulas.

A choice such as `--reading union` marks a row and changes the header
to **RESOLVED**. The alternatives remain visible. For “one nature”
[553](../../sources/06-one-nature/README.md) supports `united`, the union
of humanity and divinity without blending them or dividing Christ.
It opposes both fusion and an exact count of one, for different reasons.

Each cell uses the document’s *closure*, its grants and everything the
rules let us infer from them. A signed question asks for an affirmation
or a denial. The cell reports whether we can prove the requested sign
alone (**SUPPORTED**), its opposite alone (**OPPOSED**), both (**BOTH**)
or neither (**OPEN**).

Use `--with-passages` to trace proofs to grants and print edition links
without fetching them. In the last command **No linked transcription**
means the catalog lacks a match for the grant of two natural wills.
The grant still counts against one. The table computes closure forwards
and emits no new [Agda certificates](../../agda/README.md).

### Python and JSON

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

Cyril’s proof leads straight to the passage. For Leo we must follow
`premises` back one step to crucifixion. With `with_passages=True` or
`--with-passages --json`, only documentary leaves of the proof gain
a `passages` list. It gives every catalog match in order for that
document and exact signed grant, or an empty list if none is linked.

Each entry includes `id`, `language`, `locator`, `url`, the original
`excerpt`, a local `gloss` and the editorial `reading`. Asking for
`credits=True` or `--credits` includes passages with `work` and `edition`.
By default the table skips the catalog and omits `passages`.

### Which questions change when the readings change?

Repeating `--reading` checks every choice but marks only the last.
To compare two choices across a list of questions, use `--batch`.
Here the left and right sides represent A and B *before* B introduces
Cairo. Both read the same council clauses.

```sh
python3.12 -B -m casaubon.readings --batch 681 <<'JSON'
{"questions":["one will"],"left":{"will":"natural"},"right":{"will":"personal"}}
JSON
```

The JSON list records one change at position 1, from `opposed` to
`open`. Using `personal` on both sides gives `[]`. A change of claim
also appears in the list even when the verdict stays the same.
We can see why in the last of these three calls to `reading_delta`,
the Python equivalent of `--batch`.

```python
from casaubon.readings import reading_delta

questions = ["one will", "count(naturalwills,two)", "one nature"]
for row in reading_delta(questions, "681", {"will": "natural"}, {"will": "personal"}):
    print(row["position"], row["question"], row["left"], row["right"])

print(reading_delta(["one will"], "681", {}, {"will": "personal"}))
print(reading_delta(["one nature"], "553", {"nature": "fusion"}, {"nature": "number"}))
```

Of the three questions in the first call, only “one will” appears
in the result. Changing `will` changes what we ask the
[681 Exposition](../../sources/07-wills/case.json). It gives A grounds
to deny `count(naturalwills,one)` and leaves B’s `count(personalwills,one)`
open. The explicit formula already names what to count, while “one
nature” remains ambiguous on both sides.

The second call shows why **AMBIGUOUS** and **OPEN** cannot be used
interchangeably. With no reading on the left, `ambiguous=True` and
both `claim` and `verdict` are `None`. Choosing `personal` on the right
supplies a claim whose verdict is `open`. Changing the document to
`"2014"` would test both sides against Cairo alone. Neither side can
add a document as B does in case 07.

The last call returns **two different claims with the same verdict**.
On the local reading of [553, anathemas 7–8](../../sources/06-one-nature/case.json),
the council rules out fusion directly (`!fusion`). Its count of two
natures rules out `count(natures,one)` by inference. Both claims are
**OPPOSED**. The proof trees in `reading_table` show how the grounds
for the two denials differ.

Both `reading_delta` and `--batch` use one document’s closure
without local commitments or pooling. The JSON-ready list keeps
changed occurrences in order, including repetitions, original
`question` spelling, and one-based `position`. Each side records
`claim`, `verdict`, and `ambiguous`. An empty list means all three agree
for every question asked. Neither interface produces proof trees
or Agda certificates.

In Python supply a list or tuple of signed phrases or typed formulas.
Each side maps case-sensitive axes to senses as in `A read will natural`.
Omitted axes stay unresolved. Invalid axes or senses (even unused ones),
unknown keys and invalid or ill-typed questions stop the comparison
with `ValueError`.

`--batch DOCUMENT` takes no other arguments. Standard input must be one
JSON object with exactly three fields and unique keys in each object.
`questions` lists question bodies without speaker names or `?`.
`left` and `right` map axes to senses. Input and output use UTF-8 even
under another shell encoding. A nonbreaking space in “one will” separates
the words for lookup and survives in the returned question.

Missing standard input, a read failure (`OSError`) or an invalid request
(including an empty stream) gives exit status 2 and a diagnostic on
stderr. Read errors identify stdin and include the operating system’s
message. Stdout stays empty even if an earlier question changed.
Tables and `--cost` work without standard input.

### When does a new premise matter only on the other reading?

In the wills dialogue we could see what Cairo contributed because
B kept the personal reading when adding a witness. Had we followed
only A’s question, we would have missed the difference. Both
witnesses oppose one natural will.

Instead of adding a whole document, we can try a single hypothetical
premise. Consider what the [Definition of Chalcedon](../../sources/05-chalcedon/case.json)
allows us to say about “God suffered”. On the local reading of `451`,
the exclusions deny suffering in the divine nature. The final
confession identifies Mary’s child with the Word. That identity,
`sameperson(child,word)`, tells us **who** suffered if the child
suffered in his humanity. It leaves the event itself open.

Suppose for one trial that the child suffered in his humanity. For
a second trial, suppose instead that the Word lacked a human mind.
This conflicts with the confession’s `mind(word)`, but supplies no
evidence of suffering. In each trial we ask about the divine nature
on the left (`divinity`) and the human nature on the right (`flesh`).
The first two verdicts in each row use `451` alone. The next two
repeat the comparison with the supposition added.

```python
from casaubon.readings import reading_premise_comparison

left, right = {"suffering": "divinity"}, {"suffering": "flesh"}
columns = ("baseline", "reading_only", "premise_only", "reading_and_premise")
for premise in ("suffered(child,human)", "!mind(word)"):
    row, = reading_premise_comparison(
        ["God suffered"], "451", left, right, premise, joint=True)
    print(premise, *(row[key]["verdict"] for key in columns))
```

| Hypothetical premise | `baseline` | `reading_only` | `premise_only` | `reading_and_premise` |
| --- | --- | --- | --- | --- |
| `suffered(child,human)` | opposed | open | opposed | supported |
| `!mind(word)` | opposed | open | opposed | open |

To find out what the supposition contributes on the divine reading,
we compare `baseline` with `premise_only`. Neither supposition changes
the answer. On the human reading the corresponding comparison is
between `reading_only` and `reading_and_premise`. Here the two trials
part company. Even knowing the first three answers, identical in
both trials, would not tell us the fourth.

The [`passion` rule](../../casaubon/corpus.py#L70-L71) needs both the
identity of child and Word and an event to attribute to that person.
Only the first supposition supplies the event, yielding
`suffered(word,human)`. Had the editor credited `451` itself with the
event, `reading_only` would already show support in both rows.

The keyword-only option `joint=True` adds `reading_and_premise` to the
three default answers. The call accepts one canonical signed premise
and keeps every question in order, including repetitions and unchanged
formulas. An unresolved right reading stays ambiguous in both right-hand
answers. The call returns no proof certificates. The `--batch` command
compares readings alone.

### How many documents separate the readings?

We saw that `553` opposes two readings of “one nature” on different
grounds. If all we kept were the verdicts, which other witness could
distinguish fusion from an exact count of one? We can ask the same
question for every pair of readings at once. `reading_cost` finds a
smallest set of columns preserving every distinction in the full
table. Each document costs one. By default only closure verdicts
count, so different claims or proofs can tie. With `--cost`, omitting
the keys searches the full registry.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 --cost
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --json
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --max-checks 2
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost
```

The second command returns the Python result below as JSON. Each
row’s `vector` is the sequence of answers across the table.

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

Cover the second column of verdicts. In
[553, anathemas 4–5 and 7–8](../../sources/06-one-nature/case.json),
union without fusion or division stands out, but the two objections
look alike. Now cover the first column instead. The count of two
natures in the [681 Exposition](../../sources/07-wills/case.json)
excludes one, while the selected clauses settle neither `fusion` nor
`united`. Each council breaks the other’s tie. We need both.

Cairo alone can do the same job. Its §§4–5 supply the premises for
`united` and deny fusion, while the numerical reading stays open.
The search compares each document’s answers separately. It neither
pools their premises nor chooses a preferred sense.

With just the councils the search checks the empty set, each council
alone and finally the pair. Stopping after two checks leaves the size
between 1 and 2 (`[1, 2]`) and the minimum unconfirmed (`null` in JSON).
Even zero checks show all verdicts and ties.

`--max-checks N` requires `--cost` and accepts a nonnegative integer
(default 10,000). To mark a reading or inspect sources, use the ordinary
table with document keys. Combining `--cost` with `--reading`,
`--with-passages` or `--credits` exits with status 2 and no stdout.

#### Does the council deny both readings directly?

Comparing the councils by verdict alone left us dependent on `681`
to distinguish fusion from a count of one. Could we dispense with
`681` if we also recorded which answers the grants of `553` supply
on their own?

The [mapping of anathemas 7–8](../../sources/06-one-nature/case.json)
denies fusion directly (`!fusion`). It also grants two natures, but
neither affirms nor denies a count of one directly. Only the
[rule for exact counts](../../casaubon/corpus.py#L94-L101) turns two
into a denial of one on that same axis. Union still leaves room for
two distinguishable natures.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --paired
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --paired --all-minima --json
```

With `--paired` the direct answer comes first. Fusion and number
now differ, **(OPPOSED, OPPOSED)** against **(OPEN, OPPOSED)**.
Why keep the second answer? On the grants alone, number would tie
with union. Only by combining the premises from anathemas 4–5 and
7–8 do we get `united`, giving **(OPEN, SUPPORTED)**. Together the
answers separate all three readings in `553` alone. Adding Cairo
gives two equally small choices, `["553"]` and `["2014"]`.

In Python, `reading_cost("one nature", ["553", "681"], paired=True)`
returns the same paired vectors as the first command with `--json`.
Each entry now has two fields, `direct_verdict` for the signed grants
and `verdict` for closure. The [same separation argument](../research/observations.md#what-does-a-collection-let-us-observe)
applies because a difference in either field at one document suffices.
The pair costs one column and reveals no further differences between
proofs. The mapping and rules stay fixed. The table option `--direct`
remains incompatible with `--cost`, and `--paired` requires `--cost`.

#### Which distinctions survive the loss of a document?

To preserve every distinction after **any one loss** using conclusions
alone, we need all three documents. Losing Cairo leaves the two councils,
each of which breaks a tie the other cannot. Losing either council
leaves Cairo.

With paired answers we can keep just `553` and `2014`. Either can
stand alone because we can now tell which denial in anathemas 7–8
depends on the rule for exact counts. The interpretation of the
passage stays fixed.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --survive-loss --all-minima
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --survive-loss --all-minima --paired
```

`survive_loss=True` and the cost-only flag `--survive-loss` apply the
[one-deletion theorem](../../agda/Separation.agda#L148). Each pair of
rows that differs in the original table must differ at two distinct
selected keys. Losing one witness leaves the other, whereas losing a
sole witness erases the distinction. Repeating a key adds no witness.
Both parts of a paired answer disappear with their column.

With just `553` and `681`, only `553` distinguishes union from fusion
in either mode. Even the full selection fails. The report shows
`INFEASIBLE` (`feasible=false`, `truncated=false`, with the minimum and
both bounds null). This check precedes the subset search even at zero
budget. When `feasible=true`, the search can still run out of checks
before finding a minimum or listing all minima.

#### Can two witnesses depend on the same inference?

Losing a document tests whether we have a second witness. It tells
us little about whether we have a second argument. Consider
[Leo’s Letter 28, V](../../sources/catalog.json#L141) alongside
[Constantinople II, anathema 10](../../sources/06-one-nature/case.json#L31).
On our [reading of *dicitur*](../../sources/04-ephesus/README.md#god-suffered),
Leo attributes crucifixion to the Son in his humanity. Taking the
words as a report alone would leave that attribution open.

On the adopted reading either witness suffices. Each supplies
crucifixion, so each supports suffering in the flesh and leaves
suffering in divinity open. But both depend on `cross`. Withhold
that inference and both readings become **OPEN** in each fragment.
If we also [read anathema 3 as affirming suffering directly](../research/agreement-topology.md#what-did-the-council-itself-say),
`553` would retain the distinction without `cross`.

[Cyril’s Twelfth Anathema](../../sources/catalog.json#L126) names suffering
in the flesh alongside crucifixion, so its direct grant alone preserves
the distinction. A second witness comes from a different argument in
[Cyril’s second letter](../../sources/04-ephesus/case.json#L8), under the
key `431`. Identifying the child with the Word lets `passion` attribute
the child’s suffering to the Word, while the letter directly denies
suffering in divinity. Even if we withhold `passion` instead, **OPEN** and
**OPPOSED** still differ. What survives is the distinction between the
readings, even when the answer to one of them changes.

```python
from casaubon.readings import reading_cost

docs = ["Leo28", "553"]
print(reading_cost("God suffered", docs, survive_loss=True)["minimum"])  # ['Leo28', '553']
trial = dict(survive_rules=["cross"], all_minima=True)
print(reading_cost("God suffered", docs, **trial)["feasible"])  # False
docs.append("Cyril12")
print(reading_cost("God suffered", docs, **trial)["minima"])  # [['Cyril12']]
docs.append("431")
print(reading_cost("God suffered", docs, survive_loss=True, **trial)["minima"])  # [['Cyril12', '431']]
```

Use `survive_rules` to look for one selection that separates every
pair distinguished in the original table, first with all rules and
then with each listed rule withheld **one at a time**. Each document
keeps its grants, so with `paired=True` only the closure answer can
change. Adding `survive_loss=True` requires two distinct witnesses
for each difference in each setting. By the one-deletion theorem
the witnesses can vary between settings.

For *n* distinct documents and *r* distinct rule labels, the trials add
*nr* separate closures before the subset search. Each subset check covers
up to *r* + 1 settings and counts once against `max_checks`. Even at zero
budget, failure on the full set gives `feasible=False` without truncation.
The report lists the distinct labels in sorted order under `survive_rules`.
An empty collection preserves the ordinary report. A bare string or an
unknown label raises `ValueError`.

#### Can an editor shorten Cyril’s confession?

Since `cross` lets us infer suffering, an editor might shorten Cyril’s
[Anathema 12](../../sources/catalog.json#L126) by recording only crucifixion.
In [Gregory’s Letter 101](../../sources/catalog.json#L176) there is a
different reason to reconsider the event. The contrast between flesh
and divinity describes a *capacity* to suffer. Only our reading of
the wider letter warrants the stronger attribution.

Both records include suffering in the flesh directly. With `omissions`
we can withdraw just that grant from each.

```python
from casaubon.readings import reading_table

docs = ["Cyril12", "Gregory101"]
event = "suffered(word,human)"
edit = [(key, event) for key in docs]
trial = reading_table("God suffered", docs, omissions=edit,
                      direct=True, with_passages=True)
flesh, divine = trial["rows"]
cyril, gregory = flesh["cells"]
for cell in (cyril, gregory, divine["cells"][1]):
    print(cell["document"], cell["direct_verdict"], cell["verdict"])
# Cyril12 open supported
# Gregory101 open open
# Gregory101 opposed opposed
print(cyril["proofs"][0]["premises"][0]["passages"][0]["id"])  # cyril-cross

whole = reading_table("God suffered", "Cyril12",
                      omissions=[("Cyril12", event), ("Cyril12", "crucified(word,human)")])
print(whole["rows"][0]["cells"][0]["verdict"])  # open
```

The edit leaves neither author with a direct answer about the event.
Only Cyril’s remaining words let us recover it. His crucifixion clause
yields suffering by `cross`, so the passage link now belongs to that
premise. Under these rules the [closure replacement theorem](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
explains why the shorter record preserves every consequence even
after further premises are added. Withdrawing the whole passage would
remove both grants and close off that route.

Gregory still distinguishes the readings because he denies suffering
in divinity while the event in the flesh remains open. Withdrawing
both grants of the catalog excerpt would leave both readings open.

We can restore support by adding `premise=event` to the first call.
Gregory’s direct answer stays open because we supplied the event
ourselves. The hypothesis applies independently to both columns,
so even Cyril now shows a hypothetical leaf without a passage link.

The Python keyword `omissions` takes a finite iterable of (document,
signed claim) tuples for one hypothetical edit. The table lists distinct
pairs in sorted order under `omissions`. An empty edit leaves the output
unchanged. Invalid pairs, unselected keys and claims absent from that
document’s direct grants raise `ValueError`. The registry stays fixed.

#### What if the reader declines the inference?

A reader who declines `cross` can still point to the words about
suffering in Cyril’s full confession. The shortened version leaves
that reader without grounds for either sign.

```python
from casaubon.readings import reading_table

event = "suffered(word,human)"
for edit in ([], [("Cyril12", event)]):
    table = reading_table("God suffered", "Cyril12", omissions=edit,
                          without_rules=["cross"], direct=True, with_passages=True)
    cell = table["rows"][0]["cells"][0]
    print(cell["direct_verdict"], cell["verdict"],
          [proof["passages"][0]["id"] for proof in cell["proofs"]])
# supported supported ['cyril-cross']
# open open []
```

Now consider two independent inferences. [Constantinople II](../../sources/06-one-nature/case.json)
supplies crucifixion in Anathema 10 and identifies the child with the
Word in Anathemas 2–3. Suppose, as we did for Chalcedon, that the child
suffered in his humanity. With that **hypothesis**, `passion` can
attribute the child’s suffering to the Word independently of `cross`.

```python
from casaubon.readings import reading_table

for cut in ([], ["cross"], ["passion"], ["cross", "passion"]):
    table = reading_table("God suffered", "553", premise="suffered(child,human)",
                          direct=True, without_rules=cut)
    cell = table["rows"][0]["cells"][0]
    print(cell["direct_verdict"], cell["verdict"],
          [proof["origin"].split(" · ")[0] for proof in cell["proofs"]])
# open supported ['passion']
# open supported ['passion']
# open supported ['cross']
# open open []
```

The first two answers look identical because the table displays one
proof per sign. Withholding `passion` reveals the other proof. Only
withholding both rules leaves the question **OPEN** in this fragment.
Recording suffering directly from Anathema 3 would change even that
answer, just as retaining Cyril’s first clause does.

The Python keyword `without_rules` takes a finite collection of registered
rule names and withdraws them **together** from every column after grant
omissions and local additions. The table reports distinct names in sorted
order under `without_rules`. An empty collection preserves the usual output.
A bare string or unknown name raises `ValueError`. The trial leaves the
registry and batch format unchanged.

#### Does one citation suffice for both arguments?

Two readers cite [Cyril’s Twelfth Anathema](../../sources/04-ephesus/case.json#L51)
to show that the Word suffered in the flesh. One quotes the clause
on suffering while the other infers it from crucifixion by `cross`.

`requirements` pairs evidence with permission to use disputed rules,
here just `cross`. It keeps each combination that suffices and would
fail if we dropped any part.

```python
from casaubon.readings import reading_table

event = "suffered(word,human)"
for edit in ([], [("Cyril12", event)]):
    table = reading_table("God suffered", ["Cyril12", "Gregory101"],
                          requirements=["cross"], omissions=edit, max_checks=4096)
    report = table["rows"][0]["cells"][0]["requirements"]
    if report["truncated"]:
        print("Incomplete search")
        continue
    routes = report["families"][event]
    for evidence, permissions in routes["passage"]:
        print(len(routes["grant"]), evidence[0], permissions)
# 2 ('Cyril12', 'Twelve Anathemas, 12') ()
# 1 ('Cyril12', 'Twelve Anathemas, 12') ('cross',)
```

The list of **grants** keeps both arguments because each needs a clause
the other can do without. Both arguments cite the same
**passage** (document, case locator). Since the full passage explicitly
affirms suffering, the citation alone suffices. The passage list drops
the alternative that also requires `cross`.

Cut the first clause and the argument missing from that list becomes
the only one left. Casaubon therefore removes arguments using omitted
grants or withheld rules **before** replacing claims by locators and
minimizing again. The same citation now requires `cross`.

Why can we trust the shorter list for choices among whole passages
and permissions? By [grant replay](../../agda/GrantSupports.agda) with
[disputed permissions](../research/theory.md#what-if-the-inference-itself-is-in-dispute),
any withdrawal that blocks a minimal argument also blocks every
argument that needs all the same grants and permissions plus others.
Replacing grants by locators preserves that inclusion.

The list cannot recover proof counts, a writer’s intention or the
effect of cutting another clause. In the
[mapping of Gregory’s Letter 101](../../sources/12-gregory/case.json#L12),
withdrawing the whole passage also removes Mary’s title, Mother of God.
A reader can accept that title while doubting that the capacity
to suffer establishes that Christ suffered.

The Python keyword `requirements` lists disputed rule names. An empty
list fixes all available rules, while omitting the keyword leaves the
ordinary table unchanged. `without_rules` always takes precedence.
The table records the disputed names and `fixed_premises` separately.
Even when a hypothetical premise repeats a grant, it remains available
without documentary evidence. Each column treats both signs independently.
An empty family means that sign lacks a proof in this fragment, whereas
`(((), ()),)` means the fixed inputs suffice.

Each cell shares `max_checks` (a nonnegative integer, default 4096) between
its two signs. The [provenance calculation](../../casaubon/provenance.py)
counts one seed per relevant step and one union per pair in a premise
product before withdrawals. Extra choices of locators for a route
also count. Graph construction and passage minimization fall outside
the budget. If the next step would exceed it, the cell reports
`checked`, `truncated=True` and `families=None`. The ordinary verdict
and displayed proofs remain available.

#### Which distinctions survive an edit and a rule withdrawal?

Cyril and Gregory can each distinguish suffering in the flesh from
suffering in divinity. If the editor cuts Cyril’s first clause and
the reader declines `cross`, can we still afford to lose either witness?

```python
from casaubon.readings import reading_cost

docs = ["Cyril12", "Gregory101"]
cyril = ("Cyril12", "suffered(word,human)")
event = ("Gregory101", "suffered(word,human)")
denial = ("Gregory101", "!suffered(word,divine)")

def survives(edit=(), rules=()):
    return reading_cost("God suffered", docs, survive_loss=True,
                        survive_omissions=edit, survive_rules=rules)["feasible"]

print(survives(rules=["cross"]), survives([cyril]), survives([cyril], ["cross"]))
# True True False
print(survives([event]), survives([event, denial]))
# True False
```

Either change alone leaves Cyril one argument. Together they leave
us dependent on Gregory. In a separate trial we omit Gregory’s
affirmation of suffering in the flesh. His denial of suffering in
divinity still distinguishes the readings until we omit it too.

`survive_omissions` treats the tuples as **one simultaneous hypothetical
edit**. Other grants remain available and the registry stays fixed.
Before and after the edit, `reading_cost` tests the full set of rules
and then withholds each rule in `survive_rules` separately.
The table option `without_rules` withdraws the named rules together.

One selection must preserve every original distinction in every
setting. With `survive_loss=True` the one-deletion theorem applies in each.
Paired mode recomputes both answers from each document’s remaining
grants. Reported vectors and ties describe the original table.

A nonempty edit adds at most *n*(*r* + 1) closures, for at most
2*n*(*r* + 1) in total. Each subset still costs one check across all
settings. The report lists distinct tuples in sorted order under
`survive_omissions`. An empty collection leaves the report unchanged.
Malformed entries and claims absent from the named document’s direct
grants, including inferred claims, raise `ValueError`, as do keys outside
the selected documents.

#### How are ties and bounds reported?

`reading_cost` accepts the same signed phrase and nonempty key input
as `reading_table`. Omitting `documents` includes all keys in registry
order. The JSON-ready result gives the normalized `phrase`, axis `key`
and each typed row’s `vector` in `documents` order.

Groups in `indistinguishable` have identical original vectors. Keeping
fewer columns cannot break such a tie. An edit or rule withdrawal
might break it, but the search requires only the distinctions in the
original table. If all readings tie, the minimum is `[]`. For a
nonempty minimum, `reading_table` shows the original proofs.

For a feasible table the search starts with the empty set and tries
larger subsets in input order within each size. There are at most
2ⁿ subsets for *n* distinct keys. The nonnegative integer `max_checks`
(default 10,000) limits only these attempts, counted by `checked`
after the full table is built. If the next check would exceed the
budget, `truncated` is true and all vectors and ties remain available.

Until a subset succeeds, `minimum` is `None`. The inclusive bounds
`lower_bound` and `upper_bound` give the size under consideration and
the full document count (1 and 2 in the limited example). At the
first success both bounds equal the minimum size. By default the
search stops there.

#### Which other sets are equally small?

With `--all-minima`, the search continues through the remaining sets
of the first successful size until it exhausts them or reaches the
budget. It never checks larger sets once it finds a minimum.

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

With no documents we cannot tell the readings apart. Either document
alone suffices, so the first success after two checks depends on key
order. Reversing the keys reverses the list and changes `minimum`.

With enumeration enabled, two checks give `minima=[["681"]]` and size
bounds `[1, 1]`. The size is settled, but `truncated=true` means the list
is incomplete. Zero checks give `minimum=null` and `minima=[]` in JSON.
When all readings tie, as for “one will” under 553 alone, one check
completes the search with `minima=[[]]`, the single empty set.
The same 10,000-check default and exponential 2ⁿ limit apply. The opt-in
report stores every minimum found within the budget.

The [Agda proof for these two witnesses](../../agda/Separation.agda#L122-L177)
shows why the distinction survives the loss of either `681` or `2014`.

What we can attribute to each witness is another matter. The council
alone distinguishes the readings because it opposes one natural will
while leaving one personal will **OPEN**. Only Cairo makes that same
personal claim **SUPPORTED**.
