# Case 13 · Does naming Father and Son give us two principles?

The Latin creed known as the *Quicumque* says that the Holy Spirit
proceeds from “Father and Son”. The local catalog renders a phrase
from Augustine’s *De Trinitate* V.14.15 as
“So in relation to the Holy Spirit, one principle.”

If *procession* names the Spirit’s eternal origin and a *principle*
is a source of that origin, does the creed commit us to two
principles where Augustine counts one?

We get two if we count a distinct source for each distinct person.
Suppose instead that Father and Son share a single act and we count
sources by distinct acts. Then we get one. Either way we have supplied
a **criterion of identity**, a way of deciding when two participants
count as the same source. The creed gives us the names but leaves
that choice open.

Augustine gives us the numeral, but neither the Latin excerpt
nor its English gloss names anyone besides the Spirit. The catalog
editor identifies Father and Son as the pair of whom Augustine speaks.
Even if we accept that identification, what entitles us to cite
Augustine for “from the Son”?

## Three Latin excerpts

Does John 15:26 exclude the Son by naming only the Father as
the one from whom the Holy Spirit proceeds? If so, the *Quicumque*
already conflicts with the Gospel by including the Son, whatever
we make of Augustine’s count of one principle.

The local catalog supplies the three Latin quotations and their
English glosses. The [case notes](../../sources/13-procession/README.md#L12-L16)
explain the selection and leave the authorship of the creed open.
We consulted only the local texts and records. The edition links
indicate their provenance.

### John1526 · Gospel according to John

[john-spirit](../../sources/catalog.json#L206-L220) · 15:26, relative clause  
[Vatican · Nova Vulgata, Latin translation](https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_nt_evang-ioannem_lt.html)

> Spiritum veritatis, qui a Patre procedit

Gloss · The Spirit of truth, who proceeds from the Father.

In this Latin translation *a Patre* goes with *procedit*. A reader
who takes the clause as a complete list of sources would exclude
the Son. Another might look back to Jesus’ promise to send the
Spirit earlier in the verse and count the Son as a second source
of procession.

To see how far the clause takes us on its own, we give Casaubon,
the program used here, just one premise for
[John 15:26, relative clause on the Spirit of truth](../../sources/13-procession/case.json#L4-L12).
We write it as `proceeds(spirit,father)`. Gregory of Nazianzus
shows how much one can make of that claim while leaving both the
Father’s exclusive role and the Son’s participation open.

#### What does Gregory take from John 15:26?

In [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
Gregory of Nazianzus challenges a speaker who divides everything
into the unbegotten and the begotten. Begetting describes the way
a son has his origin in a father. Where in this division, Gregory
asks, is there room for the Spirit who proceeds?

Gregory quotes the words about the Spirit proceeding from the
Father. He attributes the saying to *τοῦ σωτῆρος ἡμῶν* (“of our
Saviour”), and the edition’s footnote identifies “John xv 26”. The
two local Gospel texts show which part of the verse Gregory takes
up. The English renderings in this comparison are tentative local
glosses.

| Witness | Sending | Spirit and procession |
| --- | --- | --- |
| [Westcott and Hort, 15:26](../../sources/_texts/john-wh.txt#L681) | ον εγω πεμψω υμιν παρα του πατρος | το πνευμα της αληθειας ο παρα του πατρος εκπορευεται |
| [Clementine Vulgate, 15:26](../../sources/_texts/john-clementine.txt#L681) | quem ego mittam vobis a Patre | Spiritum veritatis, qui a Patre procedit |
| Gregory’s citation, §8 | Outside the citation | Τὸ πνεῦμα τὸ ἅγιον, ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται |

In both [Gospel volumes](../../sources/_texts/README.md) the words
“from the Father” occur twice. In the Clementine Latin, Jesus
promises “I shall send” (*mittam*) and addresses those to whom he
will send the Spirit (*vobis*). This future sending is what we mean
by the Spirit’s *temporal mission*. With *procedit* the subject
changes. The Spirit proceeds, and on our reading *a Patre* tells
us from whom he has his eternal origin. To infer that the Spirit
also proceeds from the Son, we would need a reason to take Jesus’
promise to send the Spirit as evidence of his part in that origin.

Gregory cites only the clause about procession. He calls its
subject “the Holy Spirit” where both Gospel texts have
“the Spirit of truth”. The comparison cannot tell us which copy
Gregory used. Although the Clementine wording here agrees with
the catalog quotation, the premise we use for John comes from
the catalog’s excerpt of the Nova Vulgata.

Gregory makes his inference immediately after the citation, repeating
the verb of procession in
*ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα*
(“which, insofar as it proceeds from there, is no creature”). The
[apparatus](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L741-L744),
where the editor lists variant readings, notes that *f* omits
this second *ἐκπορεύεται*. On the reading printed in the XML body,
“from there” refers back to the Father. Gregory appeals to that
origin to deny that the Spirit is a creature.

Gregory’s repeated appeal to the Father might suggest that he has
listed every source of procession. But to challenge the division
into begotten and unbegotten he needs only to show where it fails
to accommodate the Spirit. Neither John’s relative clause nor
Gregory’s “from there” says “alone”.

Which step would rule out the Son’s participation? In the
**hypothetical** dialogue below (`python3.12 -B dialogue.py`),
a reader called Trial begins with John’s clause (`John1526`).
We first add Gregory’s denial that the Spirit is a creature. We
then add our own assumption that the Father is the sole origin.
Neither addition belongs to John’s clause. A plus sign
adds a premise, a question mark asks what follows so far, and
`!` marks an explicit denial. Here `word` stands for the Son.

```dialogue
Trial uses John1526
Trial + !created(spirit)
Trial ? proceeds(spirit,word)
Trial + soleorigin(spirit,father)
Trial ? proceeds(spirit,word)
Trial ? count(principles,one)
```

Just before each addition, the proposed claim is **OPEN**. Neither
it nor its denial follows from the premises and rules available
at that point. Denying creaturehood leaves the Son’s participation
**OPEN**. Adding “alone” makes it **OPPOSED** because the rule
`solenotson` now gives grounds for denying that the Spirit proceeds
from the Son.

The [test of all four combinations](../../tests/test_context_13.py)
drops each addition in turn. Exclusivity alone still gives **OPPOSED**,
whereas dropping exclusivity restores **OPEN**. In all four trials
the question whether there is one principle, or source of
procession, remains **OPEN**. Even a reader who excludes the Son
needs a reason to turn the list of participants into a count.

The [reader guide](../../sources/_texts/first1k/README.md) identifies
`oration-31` as *De Spiritu Sancto (Orat. 31)*. The XML dates the
printed volume edited by Arthur James Mason to 1899 and the digital
edition to 2014. Like 1881 for Westcott and Hort, these dates
identify editions. The excerpts from §8 retain the Greek wording
with markup omitted and whitespace collapsed. The patristic reader
omits the notes. Neither it nor the Gospel reader adds a document
or grant to the case. Open Greek and Latin distributes the Greek
text through [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

```sh
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon.library 15:26
python3.12 -B -m unittest tests.test_context_13
```

### Quicumque · Quicumque vult

[quicumque-spirit](../../sources/catalog.json#L221-L237) · Spirit clause following Filius a Patre solo  
[Fordham Internet Medieval Sourcebook · Latin version](https://sourcebooks.fordham.edu/source/quicumque.asp)

> Spiritus Sanctus a Patre et Filio: non factus, nec creatus, nec genitus, sed procedens.

Gloss · The Holy Spirit is from Father and Son, neither made nor created nor begotten, but proceeding.

The creed brings two names under one preposition. In
[Latin version, Spiritus Sanctus a Patre et Filio](../../sources/13-procession/case.json#L13-L23)
we read *a Patre et Filio* distributively, applying “from” to
each name. We can now say of the Son what John’s clause said of
the Father. Casaubon calls the premises we take directly from a
reading its *grants*. Here we grant `proceeds(spirit,father)` and
`proceeds(spirit,word)`, where `word` designates the Son in the
[typed vocabulary](../../casaubon/corpus.py#L12-L33). Gregory
argued from procession that the Spirit is no creature. The creed
says so explicitly in *nec creatus*, giving us the last grant,
`!created(spirit)`.

A reader could instead take the two names together as a joint
origin. Neither reading tells us how many principles to count.
Augustine gives us the numeral itself.

### Augustine5 · Augustine, De Trinitate

[augustine-principle](../../sources/catalog.json#L238-L253) · V.14.15, conclusion on Father and Son  
[Augustinus.it · Liber V, Latin text](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)

> sic relative ad Spiritum Sanctum unum principium

Gloss · So in relation to the Holy Spirit, one principle.

What does Augustine count as one? As the case notes explain,
one can speak of a principle in relation to creation. Here
*unum* qualifies *principium*, and *relative ad Spiritum Sanctum*
specifies the relation to the Spirit. In
[V.14.15, Father and Son relative to the Spirit](../../sources/13-procession/case.json#L24-L33)
we take Augustine to be speaking of procession, the Spirit’s
eternal origin, although the excerpt contains no verb of procession.
Reading “one” as an exact count gives us `count(principles,one)`.
By the [exact count rule](../../casaubon/corpus.py#L94-L101)
`principlesOneExcludesTwo`, one excludes two of the same kind.
We write that denial as `!count(principles,two)`.

Where does the Son enter the argument? The opening *sic* (“So”)
points back to the preceding argument. According to the catalog
editor, that argument identifies Father and Son together. The
preceding Latin is missing from the local record, so we cannot
check the antecedent of *sic* or the force of the comparison
for ourselves.

If we accept the editor’s identification, we can take a further
step and treat Father and Son together as the Spirit’s origin.
We record this premise as `jointorigin(spirit,father,word)`,
where `word` stands for the Son. The rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L83)
let us say of each person that the Spirit proceeds from him.
Here “from” means that he participates in the Spirit’s origin,
without implying that he acts separately. A reader who finds
grounds only for speaking of the pair can withhold both inferences
without disturbing the argument from *unum*.

On our distributive reading of the *Quicumque*, the preposition
in *a Patre et Filio* applies to each name and gives us those two
statements directly. Neither rule runs backwards, so a reader of
the creed can accept both statements and still reserve judgment
on joint origin.

The [Florence study](09-florence.md) traces joint origin and the
count to distinct phrases in [`1439`, *Laetentur caeli*, §1300](../../sources/catalog.json#L254-L269).
The phrase *ex utroque* (from both) tells us that two contribute. Here too
we rely on the editor’s account of the preceding clause to identify
them as Father and Son. On our collective reading, “from both”
supplies joint origin and so warrants the Son’s participation.
The count comes from *tamquam ab uno principio* (as from one
principle). On these readings Florence and Augustine yield the same
two premises. That agreement leaves textual dependence and reception
open.

## Can both persons participate without a grant of joint origin?

We compare four readings of Augustine’s *De Trinitate* V.14.15.
All take *unum principium* to mean **exactly one principle** of
the Spirit’s procession. Between
[the count alone and the full reading of Augustine](../research/observations.md#a-family-of-mappings-for-augustine)
lie two ways of accepting the [editor’s identification of the pair](../../sources/catalog.json#L245-L247)
as Father and Son while hesitating over what “together” implies.

We abbreviate `count(principles,one)` as **N**. In `count(Axis,Number)`
the two entries say what we count and how many. Neither names the
Spirit or specifies the relation to him, so we must agree in advance
on the sense of `principles`. Counting persons or asking about a
principle of creation would change the question.

* **Count** takes N as its only premise, or *grant*. Even a reader
  who accepts the identification of the pair might hesitate to say
  “from” of each person.
* **Participants** takes that step. It grants procession from the
  Father (**F**, `proceeds(spirit,father)`) and from the Son (**S**,
  `proceeds(spirit,word)`) directly. Reading inclusion in the pair
  as a contribution by each goes beyond the excerpt but leaves open
  how the two act together.
* **Exclusion** adds **D**, `!soleorigin(spirit,father)`. A reader
  might take the Son’s contribution to exclude “Father alone” while
  reserving judgment on a joint mode. We supply that denial explicitly
  because the excerpt lacks it and the rules do not infer D from S.
* **Context** is the registered `Augustine5` reading. It grants N and
  **J**, `jointorigin(spirit,father,word)`, linking the Spirit to both
  contributors in one relation. From J we derive F, S, and D. The
  other readings withhold J without denying it.

For each reading, [assess](../../casaubon/observations.py) starts
from the premises in the Grants column and answers each question
by checking both signs. SUPPORTED means only the affirmation
follows, OPPOSED only its denial, and OPEN neither.
Sole asks whether the Father is the sole origin and Created whether
the Spirit is a creature.

| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | N | SUPPORTED | OPPOSED | OPPOSED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Participants | N F S | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPEN | OPEN | OPEN |
| Exclusion | N F S D | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Context | N J | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | OPEN |

Why does the Participants reading leave “the Father alone” open
when it affirms “from the Son”? Given exclusive origin, `solenotson`
would deny the Son’s participation. The rule runs only in that
direction. As the [trial of exclusive origin](#can-q-accept-an-open-claim-without-a-clash)
shows, a premise can cause a clash elsewhere even when we lack
grounds for denying the premise itself.

From N alone we can affirm one principle and deny two and three.
Every reading grants N, and Count yields nothing else. That is why
**exactly three signed conclusions survive all four readings**.
Three appears because the model allows numbers up to three. We
have no evidence that Augustine faced a proposal of three principles.
All four readings leave `created(spirit)` open. Its denial comes
from the *Quicumque*.

### How much depends on exact counting?

Could we recover the count from the participants alone? Even on
a collective reading, the creed’s *a Patre et Filio* names the pair
without saying what would make them one source or two. On our
reading Augustine’s *unum principium* tells us that he counts one
principle but leaves his reason for doing so unexplained. A reader
who took unity to fall short of numerical identity would still
owe us an account of what *unum* contributes.

To see whether we can recover the numerical verdicts without
the count (N), we vary the grants while keeping the rules fixed. The
[offline test of all 32 subsets](../../tests/test_foundations_augustine.py)
of N, F, S, D, and J includes the empty set and even combinations
we would hesitate to attribute to a reader of the note, such as
naming only one member of the pair. We leave out rival counts and
affirmations of exclusive origin because neither the excerpt nor
the note supplies them.

Within those bounds each of F, S, and D follows from a direct grant
of that claim or from J. Only J itself establishes joint origin.
The three numerical verdicts follow exactly when we grant N.

In the [Joint trial](#withhold-one-premise-at-a-time) we keep
joint origin (J) and withhold the count. We lose **all three**
numerical verdicts, yet we can still say “from the Son” and rule
out “the Father alone”.

### Can we exclude “the Father alone” without saying “from the Son”?

The Joint trial used different rules for those two conclusions.
Could a reader accept one inference without the other? Suppose
two readers accept both premises of the Context reading of
Augustine. They count exactly one principle (N) and take Father
and Son together as the Spirit’s origin (J).
This time we hold the premises fixed and vary the rules each
reader accepts.

For the first reader, “from the Son” acknowledges the Son’s part
in the Spirit’s origin without implying that he acts separately.
The same holds for the Father, so this reader accepts both
`jointson` and `jointfather`. The second reader points out that
*relative ad Spiritum Sanctum* tells us in what respect the pair
is one. Finding no separate “from” clause for either person in
the excerpt, this reader withholds both inferences.

The second reader still has to explain what a separate attribution
would add if “from” means participation in any capacity. Yet even
on this reading, the catalog’s “Father and Son together” includes
the Son. Both readers accept `jointnotsole`, which rules out
“the Father alone” directly from J. Neither needs to establish
“from the Son” first. Both also exclude two principles on the
strength of *unum*.

Could another passage supply the missing words? For each row the
[reader model](../../casaubon/standpoints.py) pools the passages’
grants **before** comparing the two hypothetical readers. The first
accepts every rule and can always affirm both attributions. The
table gives the second reader’s answers. These are also the answers
on common grounds because the two share every premise and all but
the two disputed rules.

| Passages | From Father | From Son | Father alone | Two principles |
| --- | --- | --- | --- | --- |
| Augustine5 | OPEN | OPEN | OPPOSED | OPPOSED |
| Augustine5 + John1526 | SUPPORTED | OPEN | OPPOSED | OPPOSED |
| Augustine5 + Quicumque | SUPPORTED | SUPPORTED | OPPOSED | OPPOSED |

The first row reverses the difficulty we met with Participants.
There we could affirm “from the Son” without ruling out “the Father
alone”. Here we can rule out “the Father alone” while lacking grounds
either to affirm or to deny “from the Son”. John’s *a Patre* helps
only with the Father.

In the last row both readers can cite *et Filio* for “from the Son”
without settling their dispute about Augustine. That agreement
depends on reading the creed distributively. On the
[collective reading](#does-the-quicumque-rule-out-the-father-as-sole-origin),
the creed repeats the claim of joint origin (J) in place of the
separate attributions (F and S). Both remain OPEN for the second
reader.

Why does the second reader need another witness? In the
[comparison of two readings of Cyril](../research/theory.md#what-if-the-inference-itself-is-in-dispute),
a reader who declines to infer suffering from crucifixion can
cite Cyril’s own words about suffering. Augustine’s excerpt offers
no such alternative.

In the first two rows the only route to “from the Son” (S)
requires both J and permission to use `jointson`.
Only the first reader accepts that step, which is why the shared
answer is OPEN even though we can count one route. The distributive
reading of the creed adds a second route, S alone. Each set of
inputs is *minimal* because no smaller part of it suffices.

The [permission argument](../../agda/Agreement.agda#L143-L218)
explains why we can count permission as an input. Agda, the proof
checker, verifies that when permissions are fixed in advance,
requiring permission at each use of a disputed rule gives the same
conclusions as restricting readers to rules they accept.

A conclusion survives the withdrawal of permissions exactly when
some minimal set of inputs sufficient to prove it avoids them all.
Such a set still supplies a proof. Conversely, if a proof survives,
we can remove inputs as long as the conclusion still follows.
Since the inputs are finite, we reach a minimal set without ever
restoring a permission. Python computes the reader comparisons
separately from the proofs of the dialogue answers.

## Reproduction

All commands run offline from the repository root. The group beside
the Gregory citation retrieves the local texts and checks the trial.
The commands below give the catalog entries, replay the
[original dialogue](../../sources/13-procession/dialogue.txt#L1-L23)
with its thirteen judgments, compare the creed with Augustine, and
run the tests for the readings and dialogues.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B dialogue.py --common Quicumque Augustine5
python3.12 -B -m unittest tests.test_foundations_augustine tests.test_study_13
python3.12 -B -m unittest tests.test_grounds_permissions_history
```

The [test](../../tests/test_grounds_permissions_history.py) checks
what the two readers can establish from Augustine alone, with John,
and with the creed. It also checks the minimal grounds for each
attribution. The example below asks whether the Spirit proceeds
from the Son. It prints the shared verdict and the number of minimal
routes, counting permission to use `jointfather` and `jointson` as
the only additional inputs. The expected pairs are `open 1`, `open 1`,
and `supported 2`. The route count includes routes available only
to the first reader.

```sh
python3.12 -B - <<'READERS'
from casaubon.corpus import DOCS, RULES
from casaubon.standpoints import Reader, compare, grounds

disputed = {"jointfather", "jointson"}
son = "proceeds(spirit,word)"
for extra in ((), ("John1526",), ("Quicumque",)):
    grants = set(DOCS["Augustine5"].claims).union(*(DOCS[k].claims for k in extra))
    a = Reader(grants, RULES)
    b = Reader(grants, RULES.keys() - disputed)
    print(compare(a, b, son)["shared"], len(grounds(grants, disputed, son)))
READERS
```

### Certificates for the five Augustine contexts

What can we prove about the Spirit’s origin if we withhold
Augustine’s count of one principle? Four readings of *De Trinitate*
V.14.15 retain that count. A fifth, Joint, keeps only the premise
that Father and Son together are the Spirit’s origin. We ask the
same eight questions in each context, following the column order
of the table of four readings.

Only the reading called Context uses the document `Augustine5`,
which supplies both premises. Loading it for Joint would silently
restore the very numeral we want to withhold. The other four
contexts therefore list their premises as local grants. Each group
of eight answers shares one scope, so its proofs can be reused
within that group.

This offline example needs the proof checker Agda on the path.
It copies the base definitions and generates `Councils.agda` and
`Sessions.agda` in a temporary directory that disappears after the
check. For each verdict reached by applying rules to the premises,
the [certificate generator](../../casaubon/certify.py) works backwards
from the claim and its denial using the same documents, local
grants, and rules.

```sh
python3.12 -B - <<'PY'
from pathlib import Path
from shutil import copyfile
from subprocess import run
from tempfile import TemporaryDirectory
from casaubon import certify, dialogue

questions = (
    "count(principles,one)", "count(principles,two)", "count(principles,three)",
    "proceeds(spirit,father)", "proceeds(spirit,word)", "soleorigin(spirit,father)",
    "jointorigin(spirit,father,word)", "created(spirit)",
)
contexts = (
    ("Count", (), ("count(principles,one)",)),
    ("Participants", (), ("count(principles,one)", "proceeds(spirit,father)",
                          "proceeds(spirit,word)")),
    ("Exclusion", (), ("count(principles,one)", "proceeds(spirit,father)",
                       "proceeds(spirit,word)", "!soleorigin(spirit,father)")),
    ("Context", ("Augustine5",), ()),
    ("Joint", (), ("jointorigin(spirit,father,word)",)),
)
rows = []
for name, books, local in contexts:
    known = dialogue.close(books, dict.fromkeys(local, name))
    for q in questions:
        rows.append((books, local, q, dialogue.status(known, q), name))

with TemporaryDirectory() as directory:
    tree = Path(directory)
    copyfile("agda/Base.agda", tree / "Base.agda")
    (tree / "Councils.agda").write_text(certify.kernel(), encoding="utf-8")
    source = certify.sessions(rows)
    (tree / "Sessions.agda").write_text(source, encoding="utf-8")
    print(source.count("module Scope-"), "scopes,", len(rows), "answers")
    command = "agda --safe --without-K --no-libraries Sessions.agda"
    run(command.split(), cwd=tree, check=True)
PY
```

The expected result is **5 scopes, 40 answers** and a successful
Agda check. The [proof discussion](#proof-scope) follows four of
the open answers in this temporary module.

### Reading the dialogues

The Gregory trial and each dialogue below start in separate, fresh
`python3.12 -B dialogue.py` sessions with no documents, commitments,
or lexical readings. Where present, comments give the expected first
line of each judgment. [OPEN](../dialogues/README.md#what-the-results-mean)
means that neither sign follows in this fragment.

## Ask the same questions of the three readings

In the dialogues J reads John 15:26, Q reads the *Quicumque*,
and A reads Augustine’s *De Trinitate* V.14.15. To make their
answers comparable we keep the original moves, asking
Q and A an additional question about the Father and A a further
question about joint origin. Only within the supposition opened by
`push` does Q venture the **hypothetical** claim that there are two
principles.

```text
J uses John1526
J ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
J ? soleorigin(spirit,father)        # OPEN  soleorigin(spirit,father)
J ? proceeds(spirit,word)            # OPEN  proceeds(spirit,word)

Q uses Quicumque
Q ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Q ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Q ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
Q ? count(principles,one)            # OPEN  count(principles,one)
Q ? count(principles,two)            # OPEN  count(principles,two)

A uses Augustine5
A ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
A ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
A ? jointorigin(spirit,father,word)  # SUPPORTED  jointorigin(spirit,father,word)
A ? count(principles,one)            # SUPPORTED  count(principles,one)
A ? count(principles,two)            # OPPOSED  count(principles,two)
push
Q + count(principles,two)            # BEFORE COMMITMENT  OPEN  count(principles,two)
Q&A ? count(principles,two)          # BOTH  count(principles,two)
pop
Q&A ? count(principles,two)          # OPPOSED  count(principles,two)
```

Q can cite the *Quicumque* directly for `proceeds(spirit,word)`,
whereas A needs `jointson`. When we ask what each voice can establish
independently, the comparison with `--common` retains just the two
procession relations. The count of two principles remains **OPEN**
for Q and is **OPPOSED** for A.

Pooling their premises with `Q&A` lets a single argument draw on
both voices. The `+` move checks Q’s prior position before committing
Q alone to two principles. For the duration of the supposition
the pool therefore yields **BOTH**, an affirmation and a denial
of the **same count claim**. The disagreement appears only when
Q supplies the count that the creed left open. Once `pop` withdraws
Q’s commitment, only A’s grounds for denying two remain.

## Withhold one premise at a time

Which premise in our reading of Augustine rules out two principles
of procession? In these **hypothetical** trials Count keeps only
the exact count of one principle. Joint keeps only the claim that
Father and Son together are the Spirit’s origin. Each reader
withholds the other premise without denying it.

Would an exclusive claim about the Father settle the count? J reads
in John 15:26 that the Spirit proceeds from the Father and adds the
assumption that the Father alone is the source.

```text
Count + count(principles,one)            # BEFORE COMMITMENT  OPEN  count(principles,one)
Count ? proceeds(spirit,father)          # OPEN  proceeds(spirit,father)
Count ? proceeds(spirit,word)            # OPEN  proceeds(spirit,word)
Count ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
Count ? count(principles,one)            # SUPPORTED  count(principles,one)
Count ? count(principles,two)            # OPPOSED  count(principles,two)

Joint + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
Joint ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Joint ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Joint ? count(principles,one)            # OPEN  count(principles,one)
Joint ? count(principles,two)            # OPEN  count(principles,two)

J uses John1526
J + soleorigin(spirit,father)            # BEFORE COMMITMENT  OPEN  soleorigin(spirit,father)
J ? proceeds(spirit,word)                # OPPOSED  proceeds(spirit,word)
J ? count(principles,one)                # OPEN  count(principles,one)
```

Count excludes two without identifying either contributor, whereas
Joint identifies both without settling either count. In J’s trial
the added premise lets [`solenotson`](../../casaubon/corpus.py#L84-L89)
rule out the Son’s participation, yet the number of principles
remains undecided. The *Quicumque* already affirms the participation
that “alone” would exclude. Can we reason back from that affirmation
to a denial of “alone”?

## Does the Quicumque rule out the Father as sole origin?

Two readers agree that the *Quicumque* denies that the Holy Spirit
is a creature. They differ over *a Patre et Filio*. Q reads the
phrase distributively, taking the Spirit to proceed from the Father
and from the Son. On a **hypothetical collective reading**, C takes
the pair together as the Spirit’s origin. C enters both premises
directly because loading `Quicumque` would retain Q’s two separate
attributions.

```text
Q uses Quicumque
Q ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
Q ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
Q ? count(principles,one)            # OPEN  count(principles,one)
Q ? count(principles,two)            # OPEN  count(principles,two)
Q ? soleorigin(spirit,father)        # OPEN  soleorigin(spirit,father)

C + !created(spirit)                 # BEFORE COMMITMENT  OPEN  !created(spirit)
C + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
C ? proceeds(spirit,father)          # SUPPORTED  proceeds(spirit,father)
C ? proceeds(spirit,word)            # SUPPORTED  proceeds(spirit,word)
C ? count(principles,one)            # OPEN  count(principles,one)
C ? count(principles,two)            # OPEN  count(principles,two)
C ? soleorigin(spirit,father)        # OPPOSED  soleorigin(spirit,father)
```

Only the last question put to each voice reveals the change. Both
name Father and Son and leave both counts open, yet only C can deny
that the Father is the sole origin. The premise from which C derives
the two attributions by `jointfather` and `jointson` also yields
`!soleorigin(spirit,father)` by [jointnotsole](../../casaubon/corpus.py#L82-L83).

Q might reason that if the Father alone were the source, the Son
could have no part in procession. Since the creed gives the Son a
part, the Father cannot be the sole source. This use of `solenotson`
would require contraposition, reasoning back from the rejection
of a rule’s conclusion to the rejection of its premise. The rules
allow no such inference. Q therefore answers **OPEN** where C answers
**OPPOSED**.

## Can Q accept an OPEN claim without a clash?

On Q’s reading of the *Quicumque*, the Spirit proceeds from the
Father and from the Son. Yet for Q the claim that the Father is
the sole source is **OPEN**. The rules yield neither an affirmation
nor a denial. For C, the premise that Father and Son together are
the Spirit’s origin already rules out the Father as sole source.

Both readers now accept the **hypothetical** premise that the
Father alone is the Spirit’s origin. Neither takes it from the
Latin. Between `push` and `pop`, each `+` reports the prior judgment
under `BEFORE COMMITMENT`. The dialogue then prints a `BOTH` line
for each new clash, where the reader can both affirm and deny a
claim. The comments show only the first line of each reply.

```text
Q uses Quicumque
C + !created(spirit)                 # BEFORE COMMITMENT  OPEN  !created(spirit)
C + jointorigin(spirit,father,word)  # BEFORE COMMITMENT  OPEN  jointorigin(spirit,father,word)
push
Q + soleorigin(spirit,father)        # BEFORE COMMITMENT  OPEN  soleorigin(spirit,father)
C + soleorigin(spirit,father)        # BEFORE COMMITMENT  OPPOSED  soleorigin(spirit,father)
Q ? jointorigin(spirit,father,word)  # OPPOSED  jointorigin(spirit,father,word)
C ? jointorigin(spirit,father,word)  # BOTH  jointorigin(spirit,father,word)
pop
Q ? jointorigin(spirit,father,word)  # OPEN  jointorigin(spirit,father,word)
C ? jointorigin(spirit,father,word)  # SUPPORTED  jointorigin(spirit,father,word)
```

Under the [procession rules](../../casaubon/corpus.py#L78-L89) the
new commitment puts both voices in difficulty precisely where they
agreed, over the Son’s participation.

* **Q reports one clash**, over `proceeds(spirit,word)`. The creed
  grants the claim directly, while `solenotson` derives its denial
  from sole origin. Although `solejoint` also denies joint origin,
  Q has no grounds for affirming it. The joint question is therefore
  **OPPOSED**.
* **C reports three clashes**. Here `jointson` supplies the affirmative
  side of the same clash over the Son. The premise of that inference,
  `jointorigin(spirit,father,word)`, conflicts in turn with the denial
  from `solejoint`, giving **BOTH** on the joint question. Since joint
  origin had already yielded a denial of sole origin by `jointnotsole`,
  the new commitment to `soleorigin(spirit,father)` produces a third
  clash.

For Q, **OPEN** described the evidence about sole origin before
the trial. It gave no assurance that adding “alone” would leave
the rest of the creed intact. When `pop` removes the trial premise
and its consequences, Q retains the creed and C retains both joint
origin and the denial of creation. Joint origin returns to **OPEN**
for Q and **SUPPORTED** for C.

## Proof scope

How can we prove that a question about the Spirit’s origin is
open? We must show that the premises and rules of a particular
reading yield neither an affirmation nor a denial.

The [Python test](../../tests/test_study_13.py) replays the four
annotated dialogues, while a separate Python check covers the Gregory
trial. The [case certificates](../../agda/Sessions.agda#L1901-L2079)
give proofs for the original dialogue in Agda. In
[answers 138–140](../../agda/Sessions.agda#L1891-L1932)
the premise we take from John 15:26 supports procession from the
Father. For each of the other questions, exclusive origin and the
Son’s participation, the certificate rules out a derivation of
either sign.

Q, the reader of the *Quicumque*, asks whether there are two
principles of procession. Answer 144 establishes that the question
is open. Answer 148 checks the same claim just before Q adopts it
as a supposition. Since Q’s premises are still the same, the two
answers share both proofs of absence.

In [Scope-48](../../agda/Sessions.agda#L1998-L2042) we can follow
the two inferences from Augustine separately. Answer 145 starts
from the premise that Father and Son together are the Spirit’s
origin. It derives the Son’s participation by `jointson` and
excludes a derivation of its opposite. Answer 147 derives the
denial of two principles from the count of one. Why must it also
prove that we cannot derive two? When we pool Augustine’s premises
with Q’s trial count of two, we retain the denial even as we gain
grounds for the affirmation. To establish absence we must rule out
every route to the affirmation in the context at hand.

[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
use the same premises and rules. The first applies rules until
nothing more follows. The second starts from each claim and its
denial and works back to the premises that could establish them.
Agda checks the resulting proofs in the contexts supplied to it.
Python checks the extra questions, the family of readings, and the
reduced trials. The [five-context experiment](#certificates-for-the-five-augustine-contexts)
gives the Augustine questions a separate Agda check. Its numbering
starts again at one. None of its 40 declarations is added to the
checked-in `Sessions.agda`.

In the experiment the Participants reading grants one principle
and says of Father and Son separately that the Spirit proceeds
from each. **Participants answer 14** asks whether the Father
is the sole origin. The verdict `unsettled` (OPEN) requires two proofs
of absence. No grant supplies sole origin and no rule concludes it.
Although the grants also omit its denial, we still have to rule out
`jointnotsole`, the rule that excludes sole origin given joint origin.
We cannot recover its premise from the two separate attributions.
The Exclusion reading adds the denial of sole origin (D) directly
while still giving us no grounds to affirm it.

In **Joint answers 33–35** we keep only joint origin and ask about
one, two, and three principles in turn. Joint origin supplies no
number, and no rule concludes an affirmative count. Yet to exclude
a denial of two we need proofs that neither one nor three can be
derived, since either would exclude two. Each answer thus pairs
the absence of its own count with a proof that uses the absence of
both other counts to block the denial.

To judge whether Augustine himself makes the inference in answer
145, we would need the argument to which his opening *sic* points.
That argument is missing from the local record. Even
if the catalog editor has correctly identified Father and Son,
does Augustine say of each person what he says of both? A reader
who withholds `jointson` can still cite *et Filio* in the *Quicumque*
for “from the Son” if the creed’s “from” applies to each name.
That settles what the reader can say about the Son, but leaves
Augustine’s own argument in doubt.

Read as an exact count of principles of procession, *unum principium*
already excludes two. What the numeral leaves unexplained is why
the two persons count as one source. A shared act would explain
it if we counted sources by acts. To attribute that criterion to
Augustine we would need evidence from his argument. A reader who
finds a contradiction with the creed owes a comparable explanation
of why its second name must add a second principle.
