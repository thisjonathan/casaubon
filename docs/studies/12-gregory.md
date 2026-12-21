# Case 12 · Does healing establish that the Word took a human mind?

Where does the affirmation of a human mind enter the argument? The
mapping of Letter 101 gives it directly. An editor who applies the
maxim to the intellect can show what denying assumption would cost.
Even a reader who also grants healing still lacks a signed proof of
assumption from those two premises alone.

Can a clash over healing tell us what the objector denied? In the dialogue
on Gregory’s Letter 101, two objections give the same answer, **BOTH**.
One denies that the Word assumed a human mind. The other disputes the
healing of the intellect itself and leaves the question of assumption
**OPEN**. The difference appears in the grounds for denying healing.

<a id="read-the-maxim"></a>

## The maxim and the letter

**Gregory101 · Gregory of Nazianzus, Letter 101 to Cledonius**  
[gregory-healing](../../sources/catalog.json#L191-L205) · Maxim following the objection about a mindless human  
[Early Church Texts · extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)

> Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον

The local catalog gloss reads “For what is unassumed is unhealed.”
The [case notes](../../sources/12-gregory/README.md#L5-L21) direct the
reader to the objection, the example of half of Adam and the distinction
between soul and intellect in Ep. CI. The transcription, gloss and account
of the argument here come from the local records. The edition above and
[the linked letter](https://www.newadvent.org/fathers/3103a.htm) were
not consulted.

The catalog’s sole grant for the maxim is
`requires(intellect)`. In the
[typed vocabulary](../../casaubon/corpus.py#L12-L36), `requires` and
`healed` concern a Faculty (`intellect`), while `mind` concerns a Person
(`word`). The [healing rule](../../casaubon/corpus.py#L63-L67) takes the
application of the maxim and a signed denial of assumption, `!mind(word)`, to
`!healed(intellect)`. It has no reverse step from healing to assumption.

The wider mapping answers the question of assumption directly.
[Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11)
grants `mind(word)` alongside `requires(intellect)`. The case notes attribute
that affirmation to Gregory’s surrounding argument. The catalog gives no
separate Greek quotation for it. Neither the objection nor either sign of
healing belongs to the letter’s grants.

### Does “what is unassumed” range over each faculty?

The pair *ἀπρόσληπτον, ἀθεράπευτον* describes the same “what” on
both sides of the catalog gloss. The excerpt names neither a faculty
nor the one who assumes it. On a **distributive** reading, whatever
component of humanity the Word leaves out would itself remain unhealed.
The objection about a mindless human and the distinction of intellect
from soul in the case notes give a reason to single out the intellect.
The editor takes the Word as subject and counts the intellect as one
such component. These choices give R, `requires(intellect)`.

A reader concerned with **the whole** could take the example of half
of Adam to establish the need for complete humanity. That reader could
affirm A, `mind(word)`, on the surrounding argument while hesitating
to describe the healing of one faculty separately. The distinction
between soul and intellect puts pressure on this reading. It explains
why omitting the intellect would leave the humanity incomplete, but
does that settle what can be said of the intellect’s own healing?
The local excerpt lacks the surrounding Greek needed to settle the scope.

There is a loss in recording either reading. The only Faculty is
`intellect`. A general maxim left unapplied has no formula here.
Both `requires(human)` and `healed(human)` are ill-typed because
`human` is a Nature. Withholding R records
neither a denial of the maxim nor a proof about the whole. Conversely,
R cannot tell us whether the editor accepted a principle about every
component or only this instance.

The first two rows isolate the clause. The last two retain the wider
affirmation, comparing the rival with the registered **first passage**
of Ep. CI. Each row gives all its grants before the trial. The
[`assess` comparison](../research/observations.md#a-family-of-mappings-for-augustine)
closes each row separately under the same rules. The objection M is
`!mind(word)`. Hope H is Reader’s `healed(intellect)`. Both additions
are hypothetical stress tests.

| Reading | Grants | Mind | Healing | Mind after objection | Healing after objection | Healing with objection and hope |
| --- | --- | --- | --- | --- | --- | --- |
| Clause | ∅ | OPEN | OPEN | OPPOSED | OPEN | SUPPORTED |
| Application | R | OPEN | OPEN | OPPOSED | OPPOSED | BOTH |
| Whole | A | SUPPORTED | OPEN | BOTH | OPEN | SUPPORTED |
| Passage | A R | SUPPORTED | OPEN | BOTH | OPPOSED | BOTH |

With hope alone, the mind column stays unchanged. Even on the
distributive reading the affirmation enters with the wider passage.

### When can the answers reveal the application?

The [account of remaining premises](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains both pairs of rows. For any common background of direct
signed grants lacking R, adding R changes the healing verdict **exactly
when M is present and a direct denial of healing is absent**. It never
changes the mind verdict. Here the observations are the two verdicts.
Asking about R itself would distinguish the assignments immediately.

To see why, the only minimal supports for `!healed(intellect)` are
the denial itself and the pair R, M. No rule supplies R, M, A or H.
With R in hand the second support needs only M. A direct denial
already completes the first support, so even later common additions
cannot reveal the difference through these verdicts. Without that
denial, M alone suffices to expose it. H determines whether the change
is from OPEN to OPPOSED or from SUPPORTED to BOTH. This is an instance
of the general argument about observations under extensions. The
support calculation here follows from the registered rule heads.

In a fresh `python3.12 -B dialogue.py` session with no documents,
commitments or readings, just lines 3, 8 and 10 of the
[original](../../sources/12-gregory/dialogue.txt) suffice.

~~~dialogue
Reader + requires(intellect)
Reader - mind(word)
Reader ? healed(intellect)
~~~

The answer is OPPOSED. Deleting either commitment leaves OPEN.
Deleting the first gives the Clause trial. No hope of healing is
needed to see what the application contributes. The same contrast
survives the independent affirmation in the next witness.

## Does Oration 30 give the same argument?

**§1** Which sayings belong to whom? Gregory assigns the higher sayings
*τῇ θεότητι* (“to the divinity”) and the more human ones
*τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ* (“to the new Adam for our sake”).
The distinction helps explain why the letter’s mapping can keep one
subject in `suffered(word,human)` and `!suffered(word,divine)` while
varying the respect. It cannot by itself establish that an event occurred.

**§15** Does ignorance of the last day settle the question of a mind?
*Δέκατον αὐτοῖς* (“tenth for them”) introduces the opponents’ objection.
Gregory’s reply turns on a change of verb in
*γινώσκει μέν, ὡς θεός, ἀγνοεῖν δέ φησιν, ὡς ἄνθρωπος*
(“he knows as God, but says he does not know as man”). He adds a condition,
*ἄν τις τὸ φαινόμενον χωρίσῃ τοῦ νοουμένου* (“if one distinguishes
what appears from what is understood”). At the close of §15 he assigns
the ignorance *τῷ ἀνθρωπίνῳ, μὴ τῷ θείῳ* (“to the human, not the divine”).

What does the condition distinguish? [Mason’s editorial footnote on line 11](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1820-L1834)
favours the Lord’s human nature as what is seen and his divine nature
as what is unseen. Mason reports that Elias reads it this way too.
Gregory’s closing words favour this reading. To infer a human mind
one must also take the ignorance as a limitation of a human intellect
the Son assumed. The verb “says” leaves room to ask whether the saying
describes such a limitation.

The note’s alternative distinguishes the appearance of the saying from
its meaning. A casual reader might hear an assertion of absolute ignorance.
Closer attention to “as man” limits the claim without specifying which
faculties the Son assumed. Neither reading alone warrants `mind(word)`.
What evidence for the trial premise survives either reading?

**§21** Gregory gives an independent reason to grant `mind(word)`. Explaining
the name “man”, he includes *σῶμα, ψυχή, νοῦς* (“body, soul, mind”) in
what the Son became, sin excepted. He joins to himself
*τὸ κατακριθὲν ὅλον* (“the whole that was condemned”) to release it
from condemnation. A reader might hear the letter’s maxim here already.
If the mind too came under death, how could it be left out of that union?
Yet describing how the whole is restored leaves a further step to the
claim that **any faculty left unassumed would remain unhealed**.
That reading takes release from condemnation as healing and makes
union necessary for each faculty. It would justify adding
`requires(intellect)` separately.

The [local XML](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml)
attributes *De Filio (Orat. 30)* to Gregorius Nazianzenus (Gregory of
Nazianzus). The dates 1899 and 2014 belong to Arthur James Mason’s print
edition and the digital publication respectively. Neither dates the speech.
The short extracts above follow its numbered chapters, with line breaks
collapsed and apparatus omitted. The discussion of §15 separately paraphrases
the editorial note omitted by the offline reader. Neither Elias’s own text
nor the printed pages were consulted. The English glosses are tentative local
renderings. Open Greek and Latin, [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

`oration-30` is an [offline reader key](../../sources/_texts/first1k/README.md).
It supplies no document grants.

```sh
python3.12 -B -m casaubon.patristics oration-30 1
python3.12 -B -m casaubon.patristics oration-30 15
python3.12 -B -m casaubon.patristics oration-30 21
```

In a fresh `python3.12 -B dialogue.py` session with no documents, grants
or readings, Trial provisionally accepts the §21 reading and adds the
same hypothetical objection as Reader below.

```dialogue
Trial + mind(word)
Trial - mind(word)
Trial ? healed(intellect)
Trial + requires(intellect)
Trial ? healed(intellect)
```

The mind clash gives **BOTH** on assumption while healing stays **OPEN**.
Adding the maxim makes healing **OPPOSED**. Without the second move,
both healing answers are **OPEN**. The rule needs the objection even
when the reader accepts both the mind and the maxim.

## Two objections, one clash

Reader grants the maxim and, hypothetically, the healing of the intellect.
An objector might accept the demand for complete assumption yet dispute
whether the intellect was healed. That objection challenges Reader’s
second premise directly. The original trial instead challenges the
completeness of the humanity assumed.

| Hypothetical addition to Reader | Healing | Human mind | Ground for denying healing |
| --- | --- | --- | --- |
| None | SUPPORTED | OPEN | None |
| Denial of assumption | BOTH | OPPOSED | Maxim and objection |
| Denial of healing | BOTH | OPEN | Direct grant |
| Both denials | BOTH | OPPOSED | Direct grant and an available rule |

The [Healing proof note](../laws/Healing.md) asks exactly when the negative
half of the clash warrants a denial of assumption. For any fixed grants
in this calculus, [`invert` and `necessary`](../../agda/Healing.agda#L84-L104)
give a necessary and sufficient condition. **Every local grant denying
healing must yield a derivation denying assumption in that context.**
A proof by the healing rule already contains the objection. The only
other way to deny healing is by a local grant, to which any proposed
reverse inference must also apply. Neither positive healing nor the maxim
is a separate premise of this reverse inference.

In the original trial there is no such local grant. In the
[direct counterfactual](../../agda/Healing.agda#L106-L118),
`directConflict` establishes the clash and `noDenial` rules out the
objection to assumption. The last row shows why excluding all direct
denials would be too strong. Reader can now supply the objection, even
though the [interpreter](../../casaubon/dialogue.py#L112-L134) still
displays the direct grant. Recovering a premise does not identify which
proof a speaker used.

<a id="change-the-meaning-of-negation"></a>

## What changes with constructive negation?

In [Reports](../../agda/Healing.agda#L9-L46), `undecided` excludes proofs
of either sign of the mind claim in Reader’s initial context. This absence
cannot supply the signed denial. In the trial, `denyMind` supplies it and
`conflict` pairs the healing proofs. In the letter, `author` uses the
direct affirmation.

In [Constructive](../../agda/Healing.agda#L48-L65), A means assumption of
the human intellect and H its healing. A negation ¬A is a function A → ⊥,
where ⊥ is empty. Given a maxim m of type ¬A → ¬H and a witness h of H,
any n of type ¬A yields m(n)(h) of type ⊥. Thus `cannotOmit` gives **¬¬A**.
Unlike the two signed reports about the mind in the Author trial below,
a witness of A and a function A → ⊥ would produce an inhabitant of ⊥.

Could A and H simply mean affirmative derivability in Reader’s initial
context? [`noConstructiveMaxim`](../../agda/Healing.agda#L120-L124)
rules this out for the proposed maxim. Reader already has a proof of H
and a proof that A is impossible there. Applying m would produce ⊥ even
before an objection, although Reader grants the signed maxim.

A decision for A suffices to recover A by `recover`. For this particular
A and H the [exact condition](../laws/Healing.md#what-if-healing-means-just-the-healing-of-the-intellect)
for recovery from **any** constructive maxim and healing is
`H → Stable A`, where stability means ¬¬A → A. Given h, stability
eliminates the double negation above. Conversely, given h and d of
type ¬¬A, the maxim sending n and any healing witness to d(n) lets
recovery yield A. Even stability of affirmative derivability in Reader
cannot supply the missing constructive maxim
([`noSignedRecovery`](../../agda/Healing.agda#L125-L170)).

Recovering A uniformly for arbitrary A and H is
[equivalent to double-negation elimination](../../agda/Healing.agda#L67-L82).
One direction applies elimination to ¬¬A. In the other, H is the unit
type. Ignoring the unit argument turns any proof of ¬¬A into a maxim.
This comparison leaves Gregory’s own logical commitments open.

## Replay the argument

From the repository root, the catalog search identifies the grant. The
two source queries return `SUPPORTED` and `OPEN` respectively.

```sh
python3.12 -B -m casaubon catalog --document Gregory101 'ἀπρόσληπτον'
python3.12 -B -m casaubon source Gregory101 'mind(word)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
python3.12 -B -m casaubon run 12
```

The [original dialogue](../../sources/12-gregory/dialogue.txt#L1-L19)
and each replay begin without documents, commitments or lexical readings.
For each block, start a fresh `python3.12 -B dialogue.py` at the root.
Comments give first responses, omitting `BEFORE COMMITMENT` on `+` and
`-`. These moves check the proposed sign before adding it.
[OPEN](../dialogues/README.md#what-the-results-mean) means neither sign
follows in the current fragment.

### Original trial, lines 3–13 and 15–17

```text
Reader + requires(intellect)    # OPEN  requires(intellect)
Reader + healed(intellect)      # OPEN  healed(intellect)
Reader ? mind(word)             # OPEN  mind(word)
Reader by healing               # BLOCKED  healing needs !mind(word)
push
Reader - mind(word)             # OPEN  !mind(word)
Reader by healing               # APPLIES  healing
Reader ? healed(intellect)      # BOTH  healed(intellect)
Reader ? created(word)          # OPEN  created(word)
pop
Reader ? healed(intellect)      # SUPPORTED  healed(intellect)
Author uses Gregory101
Author ? mind(word)             # SUPPORTED  mind(word)
Author ? healed(intellect)      # OPEN  healed(intellect)
```

The first rule check lacks the objection. Adding it immediately reports
the healing clash. The second check also reports `BOTH  !healed(intellect)`.
After `pop` only the positive report of healing survives.

The original ends with two more `SUPPORTED` answers. Author’s
`suffered(word,human)` comes from [Ep. CI, attribution of the passion and the Marian title](../../sources/12-gregory/case.json#L12-L16).
The [catalog note](../../sources/catalog.json#L175-L190) distinguishes
capacity from the stronger event attribution in the mapping.
`Reader&Author ? mind(word)` pools their grants for one question.
Author supplies the proof. Intersecting the separate conclusions would
omit it because Reader still lacks it.

### Counterfactual · a direct denial of healing

```
Reader + requires(intellect)
Reader + healed(intellect)
push
Reader - healed(intellect)
Reader ? healed(intellect)
Reader ? mind(word)
Reader - mind(word)
Reader ? healed(intellect)
Reader ? mind(word)
Reader by healing
pop
```

The direct denial is `OPPOSED` before commitment. The two pairs of
questions reproduce the last two rows of the table. The final rule check
shows the second route to the same denial.

### What if the denial meets an affirmation?

This counterfactual adds our objection to the letter’s grants. Author
names a dialogue voice.

```text
Author uses Gregory101
push
Author - mind(word)             # OPPOSED  !mind(word)
Author ? mind(word)             # BOTH  mind(word)
Author ? healed(intellect)      # OPPOSED  healed(intellect)
Author ? !healed(intellect)     # SUPPORTED  !healed(intellect)
Author ? created(word)          # OPEN  created(word)
pop
Author ? mind(word)             # SUPPORTED  mind(word)
Author ? healed(intellect)      # OPEN  healed(intellect)
```

This time the immediate clash is on the mind. The denial can coexist
with the letter’s affirmation and still activate the rule. Without
Reader’s extra premise only the negative sign of healing follows.
Neither clash settles the unrelated creation question.

The [NoMind trial in case 11](11-counterpositions.md#index-by-signed-objection)
tests whether the mind clash depends on Gregory’s maxim. There the
objection meets the affirmation from `382` or `451` in separate pools.
Each gives `BOTH` on the mind without invoking healing.

## Verification

The [mapping test](../../tests/test_foundations_gregory.py) compares
`assess` with independent rounds of rule application for the table.
Across the 16 subsets of A, H, M and a direct denial of healing,
adding R changes four healing verdicts and no mind verdicts. The
test also replays the reduction and both deletions.

```sh
python3.12 -B -m unittest tests.test_foundations_gregory
```

The [original certificates](../../agda/Sessions.agda#L1773-L1863)
cover the mind question, clash, restoration and letter answers.
[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts. The [Python test](../../tests/test_study_12.py)
replays the three blocks. It cannot verify the constructive theorem or
the historical attribution. The [Oration 30 test](../../tests/test_context_12.py)
checks the excerpts against the XML and replays Trial with and without
the objection. Trial is outside the checked-in session certificates.
