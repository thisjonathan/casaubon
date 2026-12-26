# Case 13 · Does naming Father and Son give us two principles?

When the *Quicumque* tells us whence the Holy Spirit proceeds, it
names Father and Son. Augustine, in the short passage we have from
*De Trinitate*, speaks of *unum principium*. How are we to reconcile
Augustine’s “one” with the creed’s “Father and Son”? Only if we count
a distinct principle for each person named as a source of procession
do the two passages appear to contradict each other. The creed
itself leaves the number of principles open.

On the reading adopted here Augustine agrees with the creed that
the Spirit proceeds from Father and Son. The evidence for that
agreement is less direct than the evidence for the count. We can
see what noun *unum* qualifies, and if we read the phrase as an
exact count of principles of procession, we can already exclude two.
The only person named in the excerpt, however, is the Spirit. For
Father and Son we depend on an editor’s account of the preceding
argument. We can keep the sense of the numeral fixed while asking
what that account entitles us to say of each person.

## Three Latin excerpts

Before we come to Augustine there is a difficulty in John. If the
mention of the Father in the relative clause sufficed to exclude
the Son, the creed would already be at odds with the Gospel.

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

In this Latin translation *a Patre* goes with *procedit*. Accordingly
our reading of [John 15:26, relative clause on the Spirit of truth](../../sources/13-procession/case.json#L4-L12)
supplies just one premise, `proceeds(spirit,father)`. A reader might
take the relative clause to exhaust the question of origin. Another
might look back to the promise of sending earlier in the verse and
reckon the sender a second source of procession. We leave both the
Father’s exclusive role and the Son’s participation open.

#### What does Gregory take from John 15:26?

In [Oration 31 §8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L789)
Gregory of Nazianzus draws on the verse to challenge an interlocutor
who divides everything into the unbegotten and the begotten. Where
in that division is there room for the Spirit who proceeds?
Gregory attributes the saying to *τοῦ σωτῆρος ἡμῶν* (“of our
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
“from the Father” occur twice, first in the speaker’s promise
“I shall send” and then in the account of the Spirit’s procession.
To infer that the sender also contributes to procession we would need
an argument connecting the two verbs. Gregory cites only the second
clause, calling its subject “the Holy Spirit” where both Gospel
texts have “the Spirit
of truth”. We cannot identify his exemplar from this comparison.
Although the Clementine wording here agrees with the catalog
quotation, our premise comes from the Nova Vulgata.

Gregory makes his inference immediately after the citation, repeating
the verb of procession in
*ὃ καθ’ ὅσον μὲν ἐκεῖθεν ἐκπορεύεται, οὐ κτίσμα*
(“which, insofar as it proceeds from there, is no creature”). The
[apparatus](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L741-L744)
records the omission of this second *ἐκπορεύεται* in *f*. On the
reading printed in the XML body, “from there” refers back to the
Father. Gregory appeals to that origin to deny that the Spirit
is a creature.

In returning to a single source Gregory might seem to have given
an exhaustive account of the Spirit’s origin. His immediate concern,
however, is where the Spirit belongs in his interlocutor’s division.
Neither John’s relative clause nor Gregory’s “from there” says
“alone”.

The **hypothetical** dialogue below (`python3.12 -B dialogue.py`)
separates Gregory’s conclusion from the further claim of exclusivity.
The first addition records a signed denial of creaturehood, marked
by `!`. The second makes the Father the sole origin. Neither belongs
to `John1526`.

```dialogue
Trial uses John1526
Trial + !created(spirit)
Trial ? proceeds(spirit,word)
Trial + soleorigin(spirit,father)
Trial ? proceeds(spirit,word)
Trial ? count(principles,one)
```

Each proposed addition is **OPEN** just before it is made, since
neither the claim nor its opposite follows from the premises and
rules then available. Denying creaturehood leaves the question of
the Son **OPEN**. Only with “alone” does the answer become **OPPOSED**,
for `solenotson` now warrants denying that the Spirit proceeds from
the Son. The [test](../../tests/test_context_13.py) confirms the
distinction by dropping each addition in turn. Exclusivity alone
still gives **OPPOSED**, whereas dropping exclusivity restores **OPEN**.

In all four combinations the claim of one principle remains **OPEN**.
Even the reader who excludes the Son has yet to explain how to
count principles.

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

Where John’s relative clause names the Father, the creed brings
two names under one preposition. In our reading of
[Latin version, Spiritus Sanctus a Patre et Filio](../../sources/13-procession/case.json#L13-L23)
we take *a Patre et Filio* distributively. Applying “from” to each
name allows us to say of the Son what we said of the Father in John.
We therefore accept both `proceeds(spirit,father)` and
`proceeds(spirit,word)` as direct grants, the premises supplied by
our reading of the phrase. In the [typed vocabulary](../../casaubon/corpus.py#L12-L33)
`word` designates the Son.

So far we have counted the contributors. To arrive at two principles
we would have to explain what distinguishes one principle from
another and why each contributor counts separately. The creed’s
*nec creatus* answers the question Gregory pursued. Like his denial,
this last grant, `!created(spirit)`, leaves the count undecided.

### Augustine5 · Augustine, De Trinitate

[augustine-principle](../../sources/catalog.json#L238-L253) · V.14.15, conclusion on Father and Son  
[Augustinus.it · Liber V, Latin text](https://www.augustinus.it/latino/trinita/trinita_05_libro.htm)

> sic relative ad Spiritum Sanctum unum principium

Gloss · So in relation to the Holy Spirit, one principle.

With Augustine the difficulty is reversed. We have both the numeral
and the noun it qualifies, *unum principium*, and even the respect in
which the principle is one, *relative ad Spiritum Sanctum*. The
qualification matters because, as the case notes explain, one can
also speak of a principle in relation to creation. Our reading of
[V.14.15, Father and Son relative to the Spirit](../../sources/13-procession/case.json#L24-L33)
records `count(principles,one)`. To count principles of procession
here is already an editorial judgment. The excerpt contains no verb
of procession.

Of whom, then, is *unum principium* predicated? The catalog draws
on the preceding argument to identify Father and Son. Taking them
together as the Spirit’s origin gives us a second premise,
`jointorigin(spirit,father,word)`, from which the rules
[`jointfather` and `jointson`](../../casaubon/corpus.py#L78-L83)
derive the two relations the creed grants directly. Since neither
rule runs backwards, we may accept both relations in the creed and
still reserve judgment on joint origin.

To exclude two principles we need only the first premise. From the
count of one the [exact count rule](../../casaubon/corpus.py#L94-L101)
`principlesOneExcludesTwo` yields `!count(principles,two)`. We need
never name the Son to draw this inference.

The [Florence study](09-florence.md) offers a useful comparison
because the text supplies a distinct expression for each premise.
In our reading of
[`1439`, *Laetentur caeli*, §1300](../../sources/catalog.json#L254-L269),
*ex utroque* supplies joint origin and so warrants the Son’s
participation while leaving both counts open. The count comes from
*tamquam ab uno principio*. Florence and Augustine thus yield the
same two premises on different textual grounds. That formal agreement
tells us little about dependence or reception. In Augustine’s case,
even the identification of the pair depends on the editor’s account.

## Can both persons participate without a grant of joint origin?

The [two trials in the observations guide](../research/observations.md#a-family-of-mappings-for-augustine)
compare the bare count with the full reading of Augustine. Taking
Father and Son as a joint origin gives us grounds at once for
affirming the Son’s participation and for denying that the Father
is the sole origin. Must a reader who affirms the Son’s participation
also accept the other two claims?

Much turns on *sic*. The catalog gloss begins “So”, pointing back
to an argument whose Latin is absent from the local record. Although
the [editor’s note](../../sources/catalog.json#L245-L247) identifies
Father and Son together, we cannot check the antecedent or the force
of the comparison against the preceding sentences. Two intermediate
readings show how much latitude remains even if we accept the
identification.

All four readings take *unum principium* to mean **exactly one principle**
relative to the Spirit. The form `count(Axis,Number)` has no place
for a person or a respect, so it falls to the editor to specify both
in choosing the `principles` axis. We would be asking a different
question if we counted persons or spoke of a principle relative to
creation.

* **Count** records only the numerical commitment (**N**). We may
  accept the catalog’s identification of the subject yet hesitate
  to translate a relative predication into separate “from” statements.
* **Participants** takes that step, attributing procession from the
  Father (**F**) and from the Son (**S**) separately. The note warrants
  naming both, but to read their inclusion as a contribution by each
  goes beyond the wording of the excerpt. This hypothetical rival
  to the registered reading grants each attribution directly and
  leaves open how the two act together.
* **Exclusion** adds an explicit denial of sole origin (**D**). A
  reader might take the Son’s contribution to exclude “Father alone”
  while reserving judgment on a joint mode. We have to stipulate
  that incompatibility for this trial because the excerpt contains
  no explicit denial and the rules do not infer D from S.
* **Context**, the registered `Augustine5` reading, gives “together”
  its full force in **J**, a ternary relation linking the Spirit to
  both contributors. From J we derive F, S and D. The other readings
  withhold J without denying it.

In the table N stands for `count(principles,one)`, F and S for
`proceeds(spirit,father)` and `proceeds(spirit,word)`, D for
`!soleorigin(spirit,father)` and J for `jointorigin(spirit,father,word)`.
Each row lists **all** the direct grants for that reading.
[assess](../../casaubon/observations.py) works out the consequences
of each set of grants separately. Since all questions are affirmative,
OPPOSED under Sole means that the reading denies that the Father is
the sole origin. Created asks whether the Spirit is a creature.

| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Count | N | SUPPORTED | OPPOSED | OPPOSED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Participants | N F S | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPEN | OPEN | OPEN |
| Exclusion | N F S D | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Context | N J | SUPPORTED | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | OPEN |

The last three rows agree about the Son, but only Context derives
his participation from joint origin. Participants and Exclusion
grant his participation directly, leaving joint origin open. The
Sole column shows how far apart even these two readings can be.
Exclusion denies that the Father is the sole origin. Participants
withholds judgment.

Why withhold judgment when admitting sole origin would give us,
by `solenotson`, a denial of the Son’s participation? The rule works
in just that direction. As the [creed trial below](#can-q-accept-an-open-claim-without-a-clash)
shows, we can lack grounds for denying a premise even when accepting
it would produce a clash elsewhere.

**Exactly three signed conclusions survive all four readings.** N
establishes one principle and excludes both two and three. These
conclusions exhaust what follows from Count, so nothing else can
be common to all four. The exclusion of three reflects the range
of numbers available in the model. We have no evidence here that
Augustine was answering a proposal of three principles. Nor can we
carry the creed’s denial of creaturehood over into Augustine, since
neither sign of `created(spirit)` follows in this family.

### How much depends on exact counting?

Since all four readings retain N, their agreement on number leaves
one question unanswered. Would joint origin alone have done the
work of the numeral?

The [offline test](../../tests/test_foundations_augustine.py) considers
all 32 subsets of N, F, S, D and J, including the empty set. In the
four readings we kept the names together because the note identifies
Father and Son as a pair. The wider calculation allows us to name
just one contributor or to withhold the numeral itself. These are
**stress tests** of the inference rules. Neither the excerpt nor
the note supplies a rival count or an affirmation of exclusive origin,
so both remain outside the calculation.

Within these bounds we can establish each of F, S and D either by
granting it directly or by granting J. Only J itself establishes
joint origin. Every numerical verdict depends on N. Thus in the
[Joint trial](#withhold-one-premise-at-a-time) we retain the strongest
collective interpretation and still lose **all three** numerical
verdicts when we withhold the exact count. A reader who took unity
to fall short of numerical identity would still owe us an account
of what *unum* contributes.

### Can we exclude “the Father alone” without saying “from the Son”?

In Context we inferred two separate attributions from joint origin.
Could a reader accept the premise and still hesitate over that step?
The [comparison of two readings of Cyril](../research/theory.md#what-if-the-inference-itself-is-in-dispute)
shows why the distinction matters. A reader who declines to infer
suffering from crucifixion can still cite Cyril’s words about
suffering. Augustine’s excerpt offers no corresponding second way
to say “from the Son”. We can isolate the difficulty by keeping
both editorial grants, N and J, and varying only the inferences
permitted from J.

For one reader the catalog’s “Father and Son together” identifies
two contributors. On this reading “from the Father” and “from the
Son” each acknowledge participation without implying that either
acts separately. This reader accepts both `jointfather` and
`jointson`. A second reader takes the singular *unum principium*
as a description of the pair. Since *relative ad Spiritum Sanctum*
specifies the relation in which the pair is one and supplies no
separate “from” clause for either person, this reader withholds
both inferences. Even so, the pair includes the Son. Both readers
therefore accept `jointnotsole`, since “the Father alone” would
exclude him, and both retain the exclusions warranted by an exact
count. These are hypothetical editorial choices. If “from” already
means participation in any capacity, the second reader owes us an
explanation of what more the separate attributions would assert.

The [reader model](../../casaubon/standpoints.py) keeps every other
rule fixed. Each row gives both readers the same direct grants,
pooling the indicated passages **before** comparing the readers.
With all the rules the first reader supports both attributions in
every row and opposes both sole origin and two principles. The table
shows what the second reader can establish. These are also the answers
on common grounds, since the first reader accepts every inference
the second allows.

| Passages | From Father | From Son | Father alone | Two principles |
| --- | --- | --- | --- | --- |
| Augustine5 | OPEN | OPEN | OPPOSED | OPPOSED |
| Augustine5 + John1526 | SUPPORTED | OPEN | OPPOSED | OPPOSED |
| Augustine5 + Quicumque | SUPPORTED | SUPPORTED | OPPOSED | OPPOSED |

The first row reverses the difficulty we met with Participants.
There we could affirm procession from the Son without ruling out
the Father alone. Here we can rule out the Father alone while
leaving procession from the Son open. The denial D supplies no
proof of S, and withholding the inference to S supplies no denial
of S either. John’s *a Patre* settles just the Father’s column.
The creed’s *et Filio*, read distributively, settles the Son’s as
well. Thus even complete agreement on the last row tells us nothing
about whether either reader would distribute Augustine’s predication.
On the collective reading of the creed [examined below](#does-the-quicumque-rule-out-the-father-as-sole-origin),
the creed repeats J in place of F and S. Pooling it with Augustine
then leaves both attributions OPEN for the second reader.

This is an instance of the [permission argument](../../agda/Agreement.agda#L143-L218).
With permissions fixed as inputs, accepting a rule can equally be
represented by requiring its permission at each use. A supported
sign survives withdrawal of permissions exactly when some minimal
proof requirement avoids them. Such a proof still works, and any
surviving proof can be reduced to a minimal set of inputs because
the inputs are finite. For S in the last row those sets are S alone
and J with permission to use `jointson`. In the first two rows only
the latter is available. The general Agda equivalence explains the
method. The particular comparisons here are Python calculations
outside the dialogue certificates.

## Reproduction

All commands run offline from the repository root. The group beside
the Gregory citation retrieves the local texts and checks the trial.
The commands below give the catalog entries, replay the
[original dialogue](../../sources/13-procession/dialogue.txt#L1-L23)
with its thirteen judgments, compare the creed with Augustine and
run the tests for the readings and dialogues.

```sh
python3.12 -B -m casaubon catalog --case 13
python3.12 -B -m casaubon run 13
python3.12 -B dialogue.py --common Quicumque Augustine5
python3.12 -B -m unittest tests.test_foundations_augustine tests.test_study_13
python3.12 -B -m unittest tests.test_grounds_permissions_history
```

The [test](../../tests/test_grounds_permissions_history.py) checks
the three rows and their minimal grounds. For the Son the following
example prints the shared verdict and the number of minimal routes,
counting only the two disputed permissions as additional inputs.
The expected pairs are `open 1`, `open 1` and `supported 2`. The
route count includes routes available only to the first reader.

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

The four readings above and the Joint-only control each answer the
same eight questions in table order. Only Context opens the book
`Augustine5`. Loading it for Joint would silently restore the very
numeral we want to withhold. The other four contexts therefore list
their premises as local grants. Each group of eight answers shares
one scope, so its proofs can be reused within that group.

This offline example needs Agda on the path. It copies the base
definitions and generates both modules in a temporary directory
that disappears after the check. For each verdict computed by forward
closure, the [certificate generator](../../casaubon/certify.py) works
backwards from each sign using the same books, local grants and rules.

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
`python3.12 -B dialogue.py` sessions with no documents, commitments
or lexical readings. Where present, comments give the expected first
line of each judgment. [OPEN](../dialogues/README.md#what-the-results-mean)
means that neither sign follows in this fragment.

## Ask the same questions of the three readings

The voices J, Q and A read John, the creed and Augustine respectively.
To make their answers comparable we keep the original moves, asking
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
whereas A needs `jointson`. The comparison with `--common` retains
just the two procession relations, which each voice can establish
independently. The count of two principles remains **OPEN** for Q
and is **OPPOSED** for A.

When we pool their premises with `Q&A`, the result depends on
whether Q has ventured a count. The `+` move checks Q’s prior
position before committing Q alone to two principles. During the
supposition the pool therefore contains both signs of the **same
count claim**. Once `pop` withdraws Q’s commitment, only A’s grounds
for denying two remain. Which of A’s premises suffices for that
denial?

## Withhold one premise at a time

In these **hypothetical** trials Count and Joint each retain one
of A’s grants. We simply withhold the other, since denying it would
change the experiment. The last voice returns to John to isolate
the effect of exclusivity.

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
remains undecided. The question of exclusivity will prove more
revealing when we return to the creed.

## Does the Quicumque rule out the Father as sole origin?

Q takes *a Patre et Filio* distributively. To try a **hypothetical
collective reading**, C keeps the denial of creation and replaces
the two direct procession grants with joint origin. C begins without
a document because loading Quicumque would preserve both grants.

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

To reach the same denial from the Son’s participation alone, Q
would have to use `solenotson` by contraposition. The rules allow
no such inference. Q therefore answers **OPEN** where C answers
**OPPOSED**.

## Can Q accept an OPEN claim without a clash?

Both voices now accept the same **hypothetical** commitment to the
Father as sole origin. Neither takes it from the Latin. For each `+`
inside `push`, the dialogue reports the prior judgment under
`BEFORE COMMITMENT` and then prints a `BOTH` line for each new clash.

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

For Q the surprise lies in where the clash occurs. The creed had
supplied neither sign of sole origin. Admitting it now gives Q grounds
for denying the very participation of the Son that the creed affirms.
An open question need not be one we can answer either way without
disturbing the rest of the argument.

When `pop` removes the trial premise and its consequences, Q retains
the creed and C retains both joint origin and the denial of creation.
Joint origin accordingly returns to **OPEN** for Q and **SUPPORTED**
for C.

## Proof scope

The [Python test](../../tests/test_study_13.py) replays the four
annotated dialogues, while a separate Python check covers the Gregory
trial. The [case certificates](../../agda/Sessions.agda#L1901-L2079)
cover the original judgments. In [answers 138–140](../../agda/Sessions.agda#L1891-L1932)
John’s grant supports procession from the Father. For each of the
other questions, exclusive origin and the Son’s participation, the
certificate rules out a derivation of either sign. Answers 144 and 148
share two absence proofs because Q’s premises at the check
before commitment are unchanged from the earlier question about two
principles.

In [Scope-48](../../agda/Sessions.agda#L1998-L2042) we can follow
the two inferences from Augustine separately. Answer 145 derives
the Son’s participation by `jointson` and excludes a derivation of
its opposite. Answer 147 derives the denial of two principles from
the count of one. Why must it also prove that we cannot derive two?
In the pooled trial we saw that grounds for a denial can survive
the addition of evidence for the affirmation. To establish absence
we must rule out every route to the affirmation in the context at
hand.

[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
use the same premises and rules. Agda checks the emitted contexts,
while Python checks the extra questions, the family of readings and
the reduced trials. The [five-context experiment](#certificates-for-the-five-augustine-contexts)
gives the Augustine questions a separate Agda check. Its numbering
starts again at one. None of its 40 declarations is added to the
checked-in `Sessions.agda`.

In the experiment, **Participants answer 14** asks whether the Father
is the sole origin. The verdict `unsettled` (OPEN) requires two proofs
of absence. No grant supplies sole origin and no rule concludes it.
Although the grants also omit its denial, we still have to rule out
`jointnotsole`. Its premise, joint origin, cannot be recovered from
the two separate attributions. The difference becomes clear in
Exclusion, where the reader still lacks grounds for affirming sole
origin but can now cite D for the denial.

For **Joint answers 33–35** the same distinction applies to one, two
and three principles in turn. Joint origin supplies no number, and
no rule concludes an affirmative count. Yet to exclude a denial of
two we need the proofs that neither one nor three can be derived,
since either would exclude two. Each of the three answers thus pairs
the absence of its own count with a proof that uses the absence of
both other counts to block the denial. All three rely on withholding
the numeral even as we retain the collective reading.

Neither check can recover the argument to which *sic* refers. Once
we read *unum principium* as an exact count of principles of
procession, we can exclude two without consulting that argument.
We feel the loss of the preceding Latin when we ask whether
Augustine agrees with the creed that the Spirit proceeds from the
Son. Even after we accept the editor’s identification of Father
and Son, we must decide what we may say of each on the strength
of what Augustine says of both.
