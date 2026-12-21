# Case 12 · Does healing establish that the Word took a human mind?

In Letter 101 to Cledonius, Gregory of Nazianzus takes up the
objection that Christ could be human without a human mind. His maxim
about healing seems to settle the matter. If what the Word left
unassumed remains unhealed, and the human intellect has been healed,
must the Word have taken a human mind?

In Casaubon’s dialogue the speaker called Reader grants both premises
yet has grounds neither to affirm nor to deny that the Word took a
human mind. The force of the maxim appears when Reader entertains
the objection. If the Word left out the intellect, then on this
reading the intellect itself remains unhealed. Reader now has grounds
both to affirm healing and to deny it.

The mapping of Letter 101 draws the affirmation of a human mind
directly from Gregory’s wider argument. Elsewhere
Gregory gives us independent grounds for the same conclusion when he
names the mind in his account of what the Son became.

<a id="read-the-maxim"></a>

## The maxim and the letter

**Gregory101 · Gregory of Nazianzus, Letter 101 to Cledonius**  
[gregory-healing](../../sources/catalog.json#L191-L205) · Maxim following the objection about a mindless human  
[Early Church Texts · extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)

> Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον

The local catalog gives the gloss “For what is unassumed is unhealed.”
According to the [case notes](../../sources/12-gregory/README.md#L5-L21),
Gregory’s argument in Ep. CI leads from the objection about a mindless
human through the example of half of Adam to the distinction between
soul and intellect. We depend on the local records for the transcription,
the gloss and this account of the argument. Neither the edition above
nor [the linked letter](https://www.newadvent.org/fathers/3103a.htm) was
consulted.

The catalog applies the maxim to the intellect, giving us a single
premise, or grant, `requires(intellect)`. In the [typed vocabulary](../../casaubon/corpus.py#L12-L36),
`requires` and `healed` concern a Faculty (`intellect`), whereas `mind`
concerns a Person (`word`). The
[healing rule](../../casaubon/corpus.py#L63-L67) connects a denial
about the person with a denial about the faculty. Given the maxim
as applied here, a signed denial that the Word took a human mind,
`!mind(word)`, yields `!healed(intellect)`. No rule takes us back
from an affirmation of healing to an affirmation of assumption.

The affirmation comes with the wider passage. The mapping of
[Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11)
grants `mind(word)` alongside `requires(intellect)`. The case notes
attribute the affirmation to Gregory’s surrounding argument, for which
the catalog gives no separate Greek quotation. The letter’s grants
include neither the objection nor either sign of healing. Even the
choice to apply the maxim to the intellect needs defending.

### Does “what is unassumed” range over each faculty?

The two terms *ἀπρόσληπτον, ἀθεράπευτον* describe the same “what”
in the catalog gloss. The excerpt names neither a
faculty nor the one who assumes it. On a **distributive** reading,
whatever component of humanity the Word leaves out would itself
remain unhealed. The objection about a mindless human gives us reason
to single out the intellect, especially in light of the distinction
the case notes draw between intellect and soul. Taking the Word as
subject and the intellect as one such component gives the editor
R, `requires(intellect)`.

A reader concerned with **the whole** might take the example of half
of Adam to establish the need for complete humanity. The distinction
between soul and intellect would then explain why a soul alone falls
short. On these grounds the reader could affirm A, `mind(word)`,
while reserving judgment about the intellect’s own healing. The more
sharply Gregory distinguishes the intellect from the soul, the more
natural it may seem to apply the maxim to each in turn. The local
excerpt gives too little of the surrounding Greek to settle the scope.

Some of that difference disappears in the formal language. Since
`intellect` is the only Faculty, R looks the same whether the editor
accepts a principle about every component or just this instance.
There is no formula here for a general maxim left unapplied. Nor can
we substitute humanity as a whole for the intellect. Both
`requires(human)` and `healed(human)` are ill-typed because `human`
is a Nature. Withholding R therefore records neither a denial of the
maxim nor a proof about the whole.

What we can compare is the effect of granting R. The first two rows
take the clause in isolation, first without the application and then
with it. The last two retain A throughout, comparing the reading
concerned with the whole to the registered **first passage** of Ep. CI.
The [`assess` comparison](../research/observations.md#a-family-of-mappings-for-augustine)
derives the consequences of each row’s grants separately under the
same rules. The last columns introduce two hypothetical premises.
M stands for the objection `!mind(word)` and H for Reader’s hope
that the intellect has been healed, `healed(intellect)`.

For the questions below, **SUPPORTED** means that only the affirmation
follows in this fragment and **OPPOSED** that only the denial follows.
The answer is **OPEN** if neither follows and **BOTH** if both do.

| Reading | Grants | Mind | Healing | Mind after objection | Healing after objection | Healing with objection and hope |
| --- | --- | --- | --- | --- | --- | --- |
| Clause | ∅ | OPEN | OPEN | OPPOSED | OPEN | SUPPORTED |
| Application | R | OPEN | OPEN | OPPOSED | OPPOSED | BOTH |
| Whole | A | SUPPORTED | OPEN | BOTH | OPEN | SUPPORTED |
| Passage | A R | SUPPORTED | OPEN | BOTH | OPPOSED | BOTH |

At first Whole and Passage agree on both questions. Even the objection
leaves them in agreement about the mind, since both retain A alongside
its denial. It is over healing that they part company. In Passage the
objection combines with R to deny healing, so that Reader’s hope meets
a denial already in force. In Whole the same hope stands unopposed.

Exactly the same difference separates Clause from Application, where
neither reading grants A. Adding hope alone leaves the mind verdict
unchanged in every row. Even on the distributive reading we owe the
affirmation of a human mind to the wider passage.

### When can the answers reveal the application?

The [account of remaining premises](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains both pairs of rows by asking what further grants would
complete a proof of each sign we observe. Asking about R itself would
distinguish the assignments at once, but here we observe only the
verdicts on mind and healing.

Against any common background of direct signed grants lacking R,
adding R changes the healing verdict **exactly when M is present and
a direct denial of healing is absent**. It never changes the mind
verdict. To see why, we need only look at what the registered rules
can conclude. None supplies R, M, A or H. For `!healed(intellect)`
there are just two minimal sets of grants, the denial itself and
the pair R and M.

Once both readings include a direct denial of healing, no further
grants added to both can reveal the difference through these verdicts.
Otherwise M completes a proof of the denial only on the side with R.
Whether the verdict changes from OPEN to OPPOSED or from SUPPORTED
to BOTH depends on H. This is an instance of the general argument
about observations under extensions.

Reader’s hope is needed for the clash, but the denial of healing
already follows without it. A fresh `python3.12 -B dialogue.py` session
with no documents, commitments or readings brings out the point in
lines 3, 8 and 10 of the [original](../../sources/12-gregory/dialogue.txt).

~~~dialogue
Reader + requires(intellect)
Reader - mind(word)
Reader ? healed(intellect)
~~~

The answer is OPPOSED. Removing either commitment leaves healing
OPEN. With only the objection we are back at the Clause trial.
The maxim thus exposes the cost of omitting the mind. For independent
evidence that the Word did take a human mind, we can turn to Gregory’s
account of the Son.

## Does Oration 30 give the same argument?

**§1** Gregory begins by distinguishing two kinds of sayings about
Christ. He assigns the higher sayings *τῇ θεότητι* (“to the divinity”)
and the more human ones *τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ* (“to the new Adam for our sake”).
This distinction helps us read the letter’s two claims about suffering.
In `suffered(word,human)` and `!suffered(word,divine)` the subject
remains the Word while the respect in which we speak of him changes.
The distinction by itself cannot establish that an event occurred.
A similar difficulty arises over what the Son knows.

**§15** Ignorance of the last day might seem particularly good
evidence for a human mind. Yet *Δέκατον αὐτοῖς* (“tenth for them”)
introduces the opponents’ objection. Gregory’s reply turns on a
change of verb in *γινώσκει μέν, ὡς θεός, ἀγνοεῖν δέ φησιν, ὡς ἄνθρωπος*
(“he knows as God, but says he does not know as man”). He adds a condition,
*ἄν τις τὸ φαινόμενον χωρίσῃ τοῦ νοουμένου* (“if one distinguishes
what appears from what is understood”). At the close of §15 he assigns
the ignorance *τῷ ἀνθρωπίνῳ, μὴ τῷ θείῳ* (“to the human, not the divine”).

That contrast favours the reading preferred in
[Mason’s editorial footnote on line 11](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1820-L1834).
On this reading the condition distinguishes the Lord’s human nature as
what is seen from his divine nature as what is unseen. Mason reports
that Elias understands the distinction this way too. But to infer a
human mind we would have to take the ignorance as a limitation of a
human intellect the Son assumed. The verb “says” leaves open whether
the saying describes such a limitation.

The note’s alternative distinguishes the appearance of the saying from
its meaning. A casual reader might hear an assertion of absolute
ignorance where closer attention
to “as man” reveals a qualification. The condition would then tell us
how to hear the saying without specifying which faculties the Son
assumed. Neither reading alone warrants `mind(word)`.

**§21** When Gregory explains the name “man”, he includes
*σῶμα, ψυχή, νοῦς* (“body, soul, mind”) in what the Son became,
sin excepted. The list gives us independent grounds for `mind(word)`.
Yet in the very sentence that names the mind Gregory speaks of the
whole. The Son joins to himself *τὸ κατακριθὲν ὅλον* (“the whole that was condemned”)
to release it from condemnation.

A reader might already hear the letter’s maxim in these words. If the
mind too came under death, how could it be left out of that union?
Gregory’s list tells us what the Son included. To conclude further
that **any faculty left unassumed would remain unhealed**, we would
have to understand release from condemnation as healing and take
union to be necessary for the healing of each faculty. On that reading
we would have grounds for a separate grant, `requires(intellect)`.

The [local XML](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml)
attributes *De Filio (Orat. 30)* to Gregorius Nazianzenus (Gregory of
Nazianzus). Arthur James Mason’s print edition dates from 1899 and
the digital publication from 2014. Neither date belongs to the speech.
The short extracts follow the numbered chapters in the XML, with line
breaks collapsed and apparatus omitted. The discussion of §15 separately
paraphrases Mason’s note, which the offline reader omits. Neither Elias’s own text
nor the printed pages were consulted. The English glosses are tentative local
renderings. Open Greek and Latin, [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The name `oration-30` is an [offline reader key](../../sources/_texts/first1k/README.md)
and supplies no document grants. The oration enters the dialogue only
through a reader’s interpretation.

```sh
python3.12 -B -m casaubon.patristics oration-30 1
python3.12 -B -m casaubon.patristics oration-30 15
python3.12 -B -m casaubon.patristics oration-30 21
```

In a fresh `python3.12 -B dialogue.py` session without documents,
grants or readings, the voice Trial provisionally accepts the §21
reading that the Son took a human mind.
Trial then entertains Reader’s hypothetical objection. By delaying
the application of the maxim until after the first question about
healing, we can see how much turns on that further step.

```dialogue
Trial + mind(word)
Trial - mind(word)
Trial ? healed(intellect)
Trial + requires(intellect)
Trial ? healed(intellect)
```

The opposing claims already give **BOTH** on assumption when Trial
first asks about healing. Yet healing remains **OPEN** until the
application of the maxim makes it **OPPOSED**. Without the second move
both answers about healing are **OPEN**. Even where the Greek names
the mind, the conditional needs the objection to yield a denial of
healing.

## Two objections, one clash

Suppose we knew only that Reader had grounds both to affirm healing
and to deny it. Could we recover the objection from that clash?

Reader grants the application of the maxim and, hypothetically, the
healing of the intellect. In the original trial the objector disputes
the completeness of the humanity assumed. An objector who accepts
the need for complete assumption could challenge Reader’s second
premise directly by denying that the intellect was healed.

| Hypothetical addition to Reader | Healing | Human mind | Ground for denying healing |
| --- | --- | --- | --- |
| None | SUPPORTED | OPEN | None |
| Denial of assumption | BOTH | OPPOSED | Maxim and objection |
| Denial of healing | BOTH | OPEN | Direct grant |
| Both denials | BOTH | OPPOSED | Direct grant and an available rule |

The middle rows agree on healing because each objection supplies
grounds for denying what Reader affirms. Only the objection to
assumption commits the speaker to a view about Christ’s mind. With
a direct denial of healing alone, assumption stays OPEN.

When the speaker raises both objections, the verdicts on mind and
healing are just what they were with the objection to assumption
alone. What the last row adds is a second way to prove the denial
of healing.

The [Healing proof note](../laws/Healing.md) asks when we can infer
a denial of assumption from the negative half of the clash. For any
fixed grants in this calculus, [`invert` and `necessary`](../../agda/Healing.agda#L84-L104)
give a necessary and sufficient condition. **Every local grant denying
healing must yield a derivation denying assumption in that context.**

If a proof denying healing ends with the healing rule, the objection
is already one of its premises. The only remaining possibility is a local
grant denying healing, and any proposed reverse inference must work
for that grant too. Neither positive healing nor the maxim is a
separate premise of the reverse inference.

In the original trial, where no one grants a denial of healing
directly, the rule must account for the denial. In the
[direct counterfactual](../../agda/Healing.agda#L106-L118),
`directConflict` establishes the clash while `noDenial` rules out
the objection to assumption. Yet excluding all direct denials would
go too far. In the last row the objection is available even though
the [interpreter](../../casaubon/dialogue.py#L112-L134) still displays
the direct grant. Recovering a premise cannot tell us which proof a
speaker used.

Reader’s original hope invites a more ambitious inference. If denying
assumption leads to a clash over healing, why can we not dismiss the
objection and affirm that the Word took a human mind?

<a id="change-the-meaning-of-negation"></a>

## What changes with constructive negation?

The difficulty lies in what counts as a denial. In
[Reports](../../agda/Healing.agda#L9-L46), `undecided` rules out a
proof of either sign of the mind claim in Reader’s initial context.
We can therefore prove that Reader cannot derive the affirmation.
Reader still has no signed denial.

In the trial it takes a new premise, `denyMind`, to supply that
denial. The proof `conflict` then pairs the two derivations about
healing. For the letter, `author` draws directly on the affirmation
that the Word took a human mind.

In [Constructive](../../agda/Healing.agda#L48-L65), A means assumption
of the human intellect and H its healing. Now a negation ¬A is a
function A → ⊥, where ⊥ is empty. The two signed reports about the
mind can stand together, as they do in the Author trial below. A
witness of A together with a function A → ⊥ would give an inhabitant
of the empty type.

That difference lets us argue against omission. Given a maxim m of
type ¬A → ¬H and a witness h of H, we can turn any proposed refutation
n of A into a refutation m(n) of H. Applying it to h gives m(n)(h)
of type ⊥. Thus `cannotOmit` gives **¬¬A**.

It is tempting to read A and H here as affirmative derivability in
Reader’s initial context. But [`noConstructiveMaxim`](../../agda/Healing.agda#L120-L124)
rules out the proposed maxim on that interpretation. We already have
both a proof that A is impossible and a witness of H, so applying m
would produce ⊥ before anyone had raised an objection. Reader can
grant the signed maxim even where no such function exists.

Suppose instead that we have the constructive maxim and a witness
of healing. How far are we from A? A decision for A suffices by
`recover`. For this particular A and H the
[exact condition](../laws/Healing.md#what-if-healing-means-just-the-healing-of-the-intellect)
for recovery from **any** constructive maxim and healing is
`H → Stable A`, where stability means ¬¬A → A.

In one direction, given h, the condition supplies just the stability
we need to eliminate the double negation proved above. Conversely,
given h and a proof d of ¬¬A, we can form a maxim sending n and any
healing witness to d(n). Recovery with this maxim and h yields A.
Even in Reader’s initial context affirmative derivability of the mind
claim is stable, but that stability cannot supply the missing function
([`noSignedRecovery`](../../agda/Healing.agda#L125-L170)).

Uniform recovery for arbitrary A and H is [equivalent to double-negation elimination](../../agda/Healing.agda#L67-L82).
Elimination takes us from ¬¬A to A. For the converse we take H to be
the unit type. Ignoring the unit argument turns any proof of ¬¬A into
a maxim, so uniform recovery yields A.

Gregory’s own logical commitments remain open. We need no decision
about a general principle of logic to answer the question about the
letter. The mapping draws the affirmation of a human mind directly
from Gregory’s wider argument, while his list in the oration gives
us independent grounds for the same conclusion. The conditional
explains what omitting the mind would cost. On the distributive
reading, the very faculty left out would remain unhealed.

## Replay the argument

Run the commands from the repository root. The catalog search
identifies the grant attached to the maxim. For the wider letter the
two source queries return `SUPPORTED` on the mind and `OPEN` on healing.
The last command replays the original dialogue.

```sh
python3.12 -B -m casaubon catalog --document Gregory101 'ἀπρόσληπτον'
python3.12 -B -m casaubon source Gregory101 'mind(word)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
python3.12 -B -m casaubon run 12
```

The [original dialogue](../../sources/12-gregory/dialogue.txt#L1-L19)
and each replay begin without documents, commitments or lexical readings.
Start a fresh `python3.12 -B dialogue.py` at the root for each dialogue
block, including the reduced exchange and Trial above. Comments give
the first response to each annotated move, omitting the prefix
`BEFORE COMMITMENT` on `+` and `-`. The interpreter checks the
proposed sign before adding it.
[OPEN](../dialogues/README.md#what-the-results-mean) means neither
sign follows in the current fragment.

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

The first rule check stops for want of a denial of assumption.
As soon as Reader supplies it, both signs of healing follow. The
second rule check reports the clash as `BOTH  !healed(intellect)`.
After `pop` only Reader’s affirmation of healing survives. Author,
starting from the letter, can affirm the mind while leaving healing
open.

The original closes with two more `SUPPORTED` answers. Author’s proof
of `suffered(word,human)` comes from [Ep. CI, attribution of the passion and the Marian title](../../sources/12-gregory/case.json#L12-L16).
The [catalog note](../../sources/catalog.json#L175-L190) distinguishes
capacity to suffer from the stronger attribution of an event in the
mapping. The final query `Reader&Author ? mind(word)` pools the two
voices’ grants for one question. Author alone supplies the proof,
which is why intersecting their separate conclusions would lose it.

How much rests on reading the adjective παθητόν as evidence for
an event? In the [triangle of agreements](../research/agreement-topology.md),
the attribution gives Gregory a ground for confessing the Passion
that he shares with Cyril’s Twelfth Anathema. Withholding it breaks
both cycles involving Gregory, even though his confession of the
Marian title and his argument for a human mind remain available.
The wider letter must therefore bear the weight of an interpretation
that the adjective alone cannot sustain.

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

Reader already affirms healing, so the direct denial is `OPPOSED`
before commitment. The two pairs of questions reproduce the last
two rows of the table. The healing verdict stays the same when Reader
also denies assumption, but the final rule check now shows a second
route to the denial of healing.

### What if the denial meets an affirmation?

Here Author is the dialogue voice who provisionally admits the
objection alongside the letter’s own affirmation.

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

The clash now concerns the mind. The letter’s affirmation stands
alongside the denial that activates the healing rule. Since Author
lacks Reader’s extra premise, only the negative sign of healing
follows. Neither clash settles the unrelated creation question.

The [NoMind trial in case 11](11-counterpositions.md#index-by-signed-objection)
shows how the clash over the mind can arise independently of Gregory’s
maxim. In separate pools the objection meets the affirmation from
`382` or `451`. Each pool gives `BOTH` on the mind without invoking
healing.

## Verification

The [mapping test](../../tests/test_foundations_gregory.py) checks the
first table by comparing `assess` with independent rounds of rule
application. It also replays the reduced exchange and checks the
effect of deleting each commitment in turn. Across the 16 subsets
of A, H, M and a direct denial of healing, adding R changes four
healing verdicts and no mind verdicts. In precisely those four cases
the objection is present and no one has granted a denial of healing
directly.

```sh
python3.12 -B -m unittest tests.test_foundations_gregory
```

The [original certificates](../../agda/Sessions.agda#L1773-L1863)
cover Reader’s question about the mind, the clash over healing, the
restoration after discharge and Author’s answers from the letter.
[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share their inputs. Agda checks each verdict against its emitted
context.

The [Python test](../../tests/test_study_12.py) replays the three
blocks for Reader and Author. The [Oration 30 test](../../tests/test_context_12.py)
checks the excerpts against the XML and replays Trial with and without
the objection. Trial lies outside the checked-in session certificates.
The replays can neither verify the constructive theorem nor establish
the historical attribution. Whether Gregory’s words warrant applying
the maxim to each faculty remains a question for the reader of the
passage.
