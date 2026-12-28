# Compare readings of a phrase

How can the [Cairo agreement of 2014, §8](../../sources/07-wills/README.md)
affirm one will in Christ while acknowledging two? If each nature has
its own faculty of willing, the count is two. If the question concerns
the will of the one who acts, the same passage gives a count of one.
**The apparent disagreement disappears when the counts refer to different
things.** A claim of one *natural* will would still contradict the passage.

The [wills dialogue](../../sources/07-wills/dialogue.txt) tests how much
of this distinction a reader could recover from Constantinople III alone.
The [counterpositions](#where-the-disagreement-survives) put the rival
count into a speaker’s mouth. A [comparison of Cyril and Leo](#trace-a-grant-to-an-excerpt)
then asks how much two readers share even when their answers coincide.

## Read the results

A and B begin with the same clauses of the council’s *Exposition of
faith* (`681`). Before either reader chooses a sense, “one will” is
**AMBIGUOUS**. Even a document that supports just one alternative cannot
tell us which question the speaker meant to ask.

| Reading of “one will” | Signed question | 681 | 2014 |
| --- | --- | --- | --- |
| natural | `count(naturalwills,one)` | OPPOSED | OPPOSED |
| personal | `count(personalwills,one)` | OPEN | SUPPORTED |

A asks about natural faculties. The [mapping of natural volitions and
action](../../sources/07-wills/case.json#L16-L21) grants two, so the
[rule for exact counts](../../casaubon/corpus.py#L94-L101) excludes one
on that same axis. The human will’s agreement with the divine (`concord`)
presupposes the distinction here. Reading agreement as numerical identity
would put the passage in conflict with its own count.

B asks instead about the will of the acting subject. Although the
council fragment counts one subject, no rule transfers that number to
personal wills. **OPEN** means that neither the claim nor its denial
follows from these clauses and rules. B’s choice of words fixes the
question. Only when B adds [Cairo §8](../../sources/07-wills/case.json#L34-L39)
does the answer become **SUPPORTED**.

The table gives each document a column of its own. B now has both
documents, but Cairo alone already supplies the personal count. This
is an instance of the [result about pooling whole documents](../research/theory.md).
The distinction matters for attribution. Reading B’s final answer back
into the *Exposition* would credit the council with Cairo’s premise.

## Where the disagreement survives

Two speakers might agree with A about what to count and still
disagree about the number.
In [case 11](../../sources/11-counterpositions/README.md), `Third` takes
the council’s side and `Monothelite` grants exactly one natural will.
The latter is a hypothetical position. The name does not identify a
historical witness.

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

For two natural wills the answer is **BOTH**. The council supplies two natural wills
directly, while the speaker’s count of one entails the denial of two.
Yet two activities remain **SUPPORTED**. The same council passage gives
both counts, but the rival count of wills supplies no premise
against two activities. The [two Agda certificates](../../agda/Sessions.agda#L1634-L1668)
show the difference. For wills the second proof derives a signed denial.
For activities it shows that a derivation of the denial in this context
would lead to contradiction. Only the latter establishes nonderivability.

## Trace a grant to an excerpt

Even agreement on a precise question can conceal a difference in the
argument. On the `flesh` reading, “God suffered” attributes suffering
to the Word in his humanity. Changing to `divinity` keeps the subject
and changes the respect. Neither excerpt below settles that second
question, although both oppose the denial `!suffered(word,human)`.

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

Cyril also supplies crucifixion. The two readings therefore share a
route through the [rule *cross*](../../casaubon/corpus.py), even though
the table displays Cyril’s direct proof and Leo’s inference. It retains
one proof per sign. The excerpts alone do not establish the rule.
The catalog credits Early Church Texts for the Greek and Latin Wikisource
for the Latin. The linked editions were not consulted here.

## Reproducing the comparisons

The commands run offline from the repository root. The first produces the
comparison of the two counts of will. The two dialogues show what each speaker adds.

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

`--reading union` marks the selected row and changes the header to
**RESOLVED** while keeping every alternative visible. Under
[553](../../sources/06-one-nature/README.md), union without fusion or
division supports `united`. The other two readings illustrate why
a shared verdict can hide a change of question.

Each cell reports proofs of the signed question alone (**SUPPORTED**),
its opposite alone (**OPPOSED**), both (**BOTH**) or neither (**OPEN**).
`--with-passages` follows each proof to its grants and prints edition
links without fetching them. In the last command **No linked transcription**
means the grant of two natural wills lacks a catalog match. It still
counts against one. The table computes forward closure and emits no
new [Agda certificates](../../agda/README.md).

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

With `with_passages=True` or `--with-passages --json`, only direct proof
leaves gain a `passages` list. It includes every match in catalog order
for the cell's document and the leaf's exact signed grant. Each entry gives
`id`, `language`, `locator`, `url`, the original `excerpt`, a local `gloss`
and the editorial `reading`. An empty list means no linked transcription.
With `credits=True` or `--credits`, entries also include `work` and
`edition`. By default the table skips the catalog and omits this field.

### Which questions change when the readings change?

Before B introduces Cairo, the two speakers disagree about what “one
will” counts. Repeating `--reading` in a table checks every choice but
marks only the last one. The following command compares A’s reading on
the left with B’s on the right over the same council clauses. It runs
offline from the repository root.

```sh
python3.12 -B -m casaubon.readings --batch 681 <<'JSON'
{"questions":["one will"],"left":{"will":"natural"},"right":{"will":"personal"}}
JSON
```

The JSON list contains one change at position 1, from `opposed` on the
natural reading to `open` on the personal reading. With `personal` on
both sides the result is `[]`. Since each comparison holds one document
fixed, neither choice can supply Cairo’s additional premise.

`--batch DOCUMENT` takes no other options or positional arguments. It
reads one UTF-8 JSON object from standard input and writes UTF-8 JSON
even when the shell uses another encoding. For example, a nonbreaking
space in “one will” separates the words for lookup and survives in the
returned question. The input object has exactly three fields.
`questions` is an array of question bodies without speaker names or
`?`, and `left` and `right` are objects mapping axes to senses. Keys
must be unique within each object. The command returns the same list
as `reading_delta` in Python.

If standard input is missing, a read raises `OSError`, or the request
is invalid, batch mode exits with status 2 and writes a diagnostic to
stderr. For a read failure, the diagnostic identifies stdin and includes
the operating system’s error message. An empty stream counts as invalid
JSON. Stdout stays empty even if an earlier question changed. Tables and
`--cost` work without standard input.

```python
from casaubon.readings import reading_delta

questions = ["one will", "count(naturalwills,two)", "one nature"]
for row in reading_delta(questions, "681", {"will": "natural"}, {"will": "personal"}):
    print(row["position"], row["question"], row["left"], row["right"])

print(reading_delta(["one will"], "681", {}, {"will": "personal"}))
print(reading_delta(["one nature"], "553", {"nature": "fusion"}, {"nature": "number"}))
```

Only position 1 changes in the first Python comparison. Under the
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
inference. Both questions are **OPPOSED**. The proof trees in
`reading_table` preserve the difference.

The result is a JSON-ready list in input order. Each changed occurrence
keeps its original `question` spelling and one-based `position`, including
repetitions. Each side has `claim`, `verdict` and `ambiguous`. Identical
answers disappear, so an empty list means no changes among the questions
asked. Both sides use the same document closure without local commitments
or pooling. Neither `--batch` nor `reading_delta` produces proof trees
or Agda certificates.

In Python the questions form a list or tuple of signed phrases or typed
formulas. Each environment maps case-sensitive reading axes to senses
as in `A read will natural`.
An omitted axis stays unresolved. Invalid axes or senses on either side
raise `ValueError` even when unused, as do unknown document keys and invalid
questions. An ill-typed question stops the comparison.

### When does a new premise matter only on the other reading?

The [Definition of Chalcedon](../../sources/05-chalcedon/case.json)
poses a difficulty for a reader asking whether “God suffered”. Its
exclusions deny suffering in the divine nature, while the final
confession identifies Mary’s child with the Word. On this mapping,
`sameperson(child,word)` tells us **who** suffered if the child suffered.
It leaves the event itself open.

Suppose for one trial that the child suffered in his humanity. For a
second trial, suppose instead that the Word lacked a human mind. This
second premise conflicts with the confession’s `mind(word)`, but supplies
no evidence of suffering. The following Python example keeps the two
suppositions separate.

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

The first two answers use the document alone, first on the divine
reading and then on the flesh reading. The last two repeat that order
after adding the trial premise and applying the rules. Both trials
leave the divine denial intact. Only in the first does the
[`passion` rule](../../casaubon/corpus.py#L70-L71) combine the confession’s
identity grant with the hypothetical event to derive `suffered(word,human)`.
The attribution depends on the supposition. Recording the event as a
grant of `451` would already make `reading_only` supported in both rows.
Here `open` means neither sign follows in the selected fragment under
these rules. A denial would give evidence against the claim.

The three default answers therefore cannot predict the fourth.
The keyword-only option `joint=True` adds `reading_and_premise` for
every question. Unlike `reading_delta`, this comparison retains even
unchanged formulas and repeated questions in order. An unresolved right
reading stays ambiguous in both right-hand answers, even with a premise.
The call accepts one canonical signed premise and returns no proof
certificates. The `--batch` command still compares readings alone.

### How many documents separate the readings?

`reading_cost` finds a smallest set of columns that preserves every
verdict distinction visible in the full table. Each document costs one. By default
the search compares closure verdicts alone, so different formulas or proofs can still tie.

With `--cost`, omitting the document keys searches the full registry.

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

#### Does the council deny both readings directly?

The two **OPPOSED** entries under `553` conceal a difference in what
the editor records. The [mapping of anathemas 7–8](../../sources/06-one-nature/case.json)
denies fusion directly (`!fusion`). For the numerical reading it grants
two natures. Neither sign of the count of one appears among the grants,
so the direct answer is **OPEN**. Only the [rule for exact counts](../../casaubon/corpus.py#L94-L101)
turns two into a denial of one on the same axis. Reading “one” as a
claim about union instead leaves room for two distinguishable natures.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 681 --cost --paired
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --paired --all-minima --json
```

The first search needs only `553`. With the direct verdict first, fusion
gives **(OPPOSED, OPPOSED)** and number **(OPEN, OPPOSED)**. The grants
also leave `united` open until the rule for union combines premises from
anathemas 4–5 and 7–8, giving **(OPEN, SUPPORTED)**. Either coordinate alone loses a
distinction. With Cairo available, the second search finds two equally
small choices, `["553"]` and `["2014"]`.

In Python, `reading_cost("one nature", ["553", "681"], paired=True)`
returns the same paired vectors as the first command with `--json`.
Each entry now has two fields, `direct_verdict` for the signed grants
and `verdict` for closure. The [same separation argument](../research/observations.md#what-does-a-collection-let-us-observe)
applies because a difference in either field at one document suffices.
The pair costs one column and reveals no further differences between
proofs. The mapping and rules stay fixed. The table option `--direct`
remains incompatible with `--cost`, and `--paired` requires `--cost`.

#### Which distinctions survive the loss of a document?

Cairo alone distinguishes all three readings of “one nature” by their
conclusions. Could one council take its place if the Cairo column were
lost? In `553` fusion and number are both opposed, while in `681` union
and fusion are both open. Each council resolves the other's tie, so
both are needed to replace Cairo. Keeping all three documents preserves
every distinction after **any one loss**.

The direct denial of fusion in `553` changes that answer when we keep
paired observations. Now `553` and `2014` each distinguish every reading
alone, so either can be lost from the pair. The interpretation of
anathemas 7–8 stays fixed. What changes is whether the reader can tell
which denial depended on the rule for exact counts.

```sh
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --survive-loss --all-minima
python3.12 -B -m casaubon.readings 'one nature' 553 681 2014 --cost --survive-loss --all-minima --paired
```

The Python option `survive_loss=True` and the cost-only flag
`--survive-loss` apply the [one-deletion theorem](../../agda/Separation.agda#L148)
to the distinct rows of the original table. Each pair that differs there
must differ at two distinct selected keys. Losing one leaves the other,
whereas losing a sole witness erases the distinction. Repeating a key
adds no witness, and both coordinates of a paired answer disappear
together. Losing a document removes its column. Withdrawing an individual
grant requires recomputing what follows in that fragment.

With just `553` and `681`, only `553` distinguishes union from fusion
in either mode. Even the full selection fails. The report shows
`INFEASIBLE` (`feasible=false`, `truncated=false`, with the minimum and
both bounds null). This check uses the full vectors before trying any
subsets, even with a zero budget. When `feasible=true`, the usual
limit of 10,000 subset checks by default still applies, with at most
2ⁿ subsets for *n* distinct keys. A truncated search may leave the
minimum unknown or the list of minima incomplete.

#### Can two witnesses depend on the same inference?

In [Leo’s Letter 28, V](../../sources/catalog.json#L141), the force of
*dicitur* matters. Our [reading of the passage](../../sources/04-ephesus/README.md#god-suffered)
allows Leo to attribute crucifixion to the Son in the human respect.
Taking the words as a report alone would leave even that attribution
open. On the adopted reading, Leo and [Constantinople II, anathema 10](../../sources/06-one-nature/case.json#L31)
each distinguish the two senses of “God suffered”. Both support suffering
in the flesh and leave suffering in divinity open. We can lose either
document because the other still supplies crucifixion. Yet if we withhold
the inference from crucifixion to suffering (`cross`), both answers become
**OPEN** in each fragment. The scope of the council excerpt matters here.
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

The Python option `survive_rules` fixes every pair of readings that differs
in the full baseline table. One selection must distinguish each such pair
at baseline and with each listed rule withheld **one at a time**. Each
document keeps its own grants. With `paired=True` the direct verdict stays
fixed while closure is recomputed. Applying the one-deletion criterion
to each required pair in each setting gives the combined test for
`survive_loss=True`. Two distinct keys must witness that difference in
each setting, though the keys can vary between settings.

For *n* distinct documents and *r* distinct rule labels, the trials add
*nr* separate closures before the subset search. Each subset check covers
up to *r* + 1 settings and counts once against `max_checks`. Even at zero
budget, failure on the full set gives `feasible=False` without truncation.
The report lists the distinct labels in sorted order under `survive_rules`.
An empty collection preserves the ordinary report. A bare string or an
unknown label raises `ValueError`.

#### Can an editor shorten Cyril’s confession?

Where Cyril’s [Anathema 12](../../sources/catalog.json#L126) asks the
reader to confess that the Word suffered in the flesh, the contrast in
[Gregory’s Letter 101](../../sources/catalog.json#L176) describes a
capacity to suffer. Our reading of the wider letter goes further in
attributing an event. Both documents therefore start with direct support
for “God suffered” on the flesh reading. How much depends on recording
that event separately in each case?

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

The two **OPEN** direct answers conceal a difference in what remains.
Cyril’s crucifixion clause still yields suffering by `cross`, so the
passage link belongs to the crucifixion premise. Withdrawing the whole
passage removes both grants and closes off that route. This illustrates
the [closure replacement theorem](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).
Keeping crucifixion alone preserves every consequence even after further
premises are added, although the displayed proof changes.

Gregory’s fragment supplies no such route. Neither sign follows for
suffering in the flesh, while the retained denial of suffering in
divinity still distinguishes the readings. Withholding both grants of
the catalog excerpt would leave both readings open. Adding
`premise=event` to the first call instead restores support in Gregory’s
column only as a hypothesis. Its proof has no passage link and the
direct answer remains open. The premise applies independently to both
columns, so Cyril too would now display the hypothetical leaf.

The Python keyword `omissions` takes a finite iterable of (document,
signed claim) tuples for one hypothetical edit. The table lists distinct
pairs in sorted order under `omissions`. An empty edit leaves the output
unchanged. Invalid pairs, unselected keys and claims absent from that
document’s direct grants raise `ValueError`. The registry stays fixed.

#### What if the reader declines the inference?

Cyril’s shorter confession preserves the conclusion only while the
reader accepts `cross`. A reader who declines it can still point to the
words about suffering in the full confession. In the shortened version
the same reader has no grounds left for either sign.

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

The absence of one inference can be harder to detect when two arguments
reach the same conclusion. [Constantinople II](../../sources/06-one-nature/case.json)
supplies crucifixion in Anathema 10 and identifies the child with the Word
in Anathemas 2–3. Suppose we add, **as a hypothesis**, that the child
suffered in his humanity. The identity now lets `passion` attribute that
suffering to the Word even if the reader declines `cross`.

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

An editor who cites [Cyril’s Twelfth Anathema](../../sources/04-ephesus/case.json#L51)
can point to the same passage before and after shortening the confession.
Yet a reader who declines `cross` can verify the conclusion from that
citation only in the full version. To see why, we can ask which grants
and permissions together suffice for a proof.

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

Each pair gives the evidence first and the required permissions second.
At **grant** scale the direct event and the crucifixion with `cross`
are incomparable because they use different signed claims. At **passage**
scale both cite the same (document, case locator). The direct route
requires less, so it alone survives minimization. Dropping the event
from that shorter list would lose the second argument. The table instead
discards routes using omitted grants or withheld rules **before** replacing
claims by locators and minimizing again.

This is an application of [grant replay](../../agda/GrantSupports.agda)
with [disputed permissions](../research/theory.md#what-if-the-inference-itself-is-in-dispute).
Any selection that contains a route also contains every smaller route
included in it. Consequently, if a withdrawal blocks a minimal route,
it blocks all its supersets too. Mapping each remaining grant to its
locator preserves inclusion. The resulting pairs tell us whether a proof
exists under further selections of whole passages and permissions.
The passage pairs alone cannot recover proof counts, the argument a
writer intended or the effect of cutting another clause. In the
[mapping of Gregory’s Letter 101](../../sources/12-gregory/case.json#L12),
withdrawing the locator would also remove the Marian title, which a
more cautious reading of the passion alone need never touch.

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
product before withdrawals. Graph construction and passage minimization
fall outside this count. If the next seed or product would exceed the
limit, the cell reports `checked`, `truncated=True` and `families=None`.
The ordinary verdict and displayed proofs remain available.

#### Which distinctions survive an edit and a rule withdrawal?

Where `without_rules` withdraws rules together, `reading_cost` tests
each name in `survive_rules` independently.
After the cut to Cyril alone, losing Gregory would erase the distinction
for a reader who declines `cross`. The selection test below asks which
distinctions survive such losses.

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

The Python option `survive_omissions` treats the tuples as **one
simultaneous hypothetical edit**. Withholding a grant leaves the other
grants from its passage available. Losing the entire passage would also
remove Cyril’s crucifixion premise, while losing a document removes its
whole column. The registered texts and grants stay fixed.

One selection must separate every originally distinct pair before and
after the edit, both with all rules and with each named rule withdrawn
individually. The same one-deletion theorem applies in each setting when
`survive_loss=True`. Each document is evaluated separately, and paired
mode recomputes both direct and closure verdicts from the remaining grants.
The reported vectors and ties always describe the original table.

A nonempty edit adds at most *n*(*r* + 1) closures, for at most
2*n*(*r* + 1) in total. Each subset still costs one check across all
settings. The report lists distinct tuples in sorted order under
`survive_omissions`. An empty collection leaves the report unchanged.
Malformed entries and claims absent from the named document’s direct
grants, including inferred claims, raise `ValueError`, as do keys outside
the selected documents.

#### How are ties and bounds reported?

The Python function accepts the same signed phrase and nonempty key
input as `reading_table`. Omitting `documents` includes all keys in
registry order. The JSON-ready
result gives the normalized `phrase`, axis `key` and each typed row's
`vector` in `documents` order. Groups in `indistinguishable` have identical
full baseline vectors. No subset can separate their members at baseline.
A trial may split a tie without creating a new requirement. Any successful
selection separates the original groups, and the minimum is `[]` if all
readings tie. For a nonempty minimum, `reading_table` as above shows the
baseline proofs.

For a feasible table the search tries the empty set first, then larger subsets
in input order within each size. By default it stops at the first success. With *n* distinct keys
there are at most 2ⁿ subsets. `max_checks` defaults to 10,000 and must be
a nonnegative integer. It limits only subset checks, after the full table
is built. If the next required check exceeds the budget, `truncated` is true.
Until a subset succeeds, `minimum` is `None`. The full vectors and ties remain available.
`checked` counts attempted subsets. The inclusive `lower_bound` and
`upper_bound` give the current size and full document count before success
(1 and 2 in the limited example). Both equal the minimum size on success.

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

The empty set fails. Each singleton separates natural from personal,
even though the personal verdict is **OPEN** under 681 and **SUPPORTED**
under 2014. The [Agda proof for these two witnesses](../../agda/Separation.agda#L122-L177)
shows why the distinction survives the loss of either document.
Reversing the keys reverses the list and changes which set
appears first in `minimum`. By default only that first set is reported
after two checks.

With enumeration enabled, two checks give `minima=[["681"]]` and size
bounds `[1, 1]`. The size is settled, but `truncated=true` means the list
is incomplete. Zero checks give `minimum=null` and `minima=[]` in JSON.
When all readings tie, as for “one will” under 553 alone, one check
completes the search with `minima=[[]]`, the single empty set.
The same 10,000-check default and exponential 2ⁿ limit apply. The opt-in
report stores every minimum found within the budget.
