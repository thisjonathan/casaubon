# Case 12 · Does healing establish that the Word took a human mind?

In Letter 101 to Cledonius, Gregory of Nazianzus describes Christ
as capable of suffering in his flesh and incapable of suffering in
his divinity. Can a reader who accepts that description say that
the Word, God’s Son, actually suffered in his humanity? The answer
matters if we want to know whether Gregory and Cyril of Alexandria
make the same claim about the Passion, Christ’s suffering on the
cross. Cyril asks his readers to confess that the Word suffered.
Gregory’s adjectives alone leave the event undecided.

Casaubon records the stronger claim in its reading of the wider
letter. To see how much depends on looking beyond a single phrase,
follow the same reader through Gregory’s argument about the human
mind. Could the Word have become human without taking a human mind
as his own? Gregory’s maxim says that whatever the Word left out
remains unhealed. Suppose the reader grants that the human intellect
has been healed. It seems that the Word must have taken it after all.

The reader has supplied the premise about healing. Even with that
premise, the rules of the dialogue give the reader grounds neither
to affirm nor to deny that the Word took a human mind. What they
bring out is the cost of the objection. If the reader now denies
that the Word took a human mind, the maxim gives a reason to deny
the very healing the reader has granted.

The affirmation of a human mind comes from the wider argument of
the letter. Gregory’s account of what the Son became in Oration 30
gives us independent grounds for it. The same speech describes how Christ’s
sufferings rescue us, giving the reader a reason to affirm the
Passion while leaving the wording of the letter in question.

<a id="read-the-maxim"></a>

## The maxim and the letter

**Gregory101 · Gregory of Nazianzus, Letter 101 to Cledonius**  
[gregory-healing](../../sources/catalog.json#L191-L205) · Maxim following the objection about a mindless human  
[Early Church Texts · extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)

> Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον

The local catalog gives the gloss “For what is unassumed is unhealed.”
According to the [case notes](../../sources/12-gregory/README.md#L5-L21),
the argument in Letter 101 (Ep. CI) leads from the objection about a
mindless human through the example of half of Adam to the distinction
between soul and intellect. We depend on the local records for the transcription,
the gloss and this account of the argument. Neither the edition above
nor [the linked letter](https://www.newadvent.org/fathers/3103a.htm) was
consulted.

To test the argument, Casaubon lets us give a speaker a premise,
called a *grant*, and ask what follows. The speaker called Reader
begins by applying the maxim to one human faculty, the power of
thought. The catalog records this application as a single grant,
`requires(intellect)`. It means that for the intellect to be healed,
the Word must have assumed it, that is, taken it as his own.

The [typed vocabulary](../../casaubon/corpus.py#L12-L36) keeps track
of whom or what each claim concerns. We ask about the healing of a
faculty (`intellect`) and about the mind of a person (`word`). The
[healing rule](../../casaubon/corpus.py#L63-L67) connects the two
questions in one direction. If Reader grants the application and
denies that the Word took a human mind, `!mind(word)`, the rule
yields a denial that the intellect was healed, `!healed(intellect)`.
The exclamation mark records an explicit denial. No rule runs from
an affirmation of healing back to an affirmation of assumption.

Why, then, can a speaker who accepts the letter affirm that the
Word took a human mind? The editor records two premises under
[Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11).
Alongside `requires(intellect)` stands the affirmation `mind(word)`.
The case notes trace it to Gregory’s surrounding argument, for which
the catalog gives no separate Greek quotation. The editor includes
neither the objection nor an affirmation or denial of healing. Even
the first step Reader took, applying the maxim to the intellect,
calls for a closer look at the wording.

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

We can still ask what difference R makes to the reader. In the
first two rows below, the reader has only the clause and must decide
whether to apply it to the intellect. In the last two the reader
already accepts A on the strength of the wider argument. Adding R
to this reading of the whole gives the two grants of the registered
**first passage** of Ep. CI. The
[`assess` comparison](../research/observations.md#a-family-of-mappings-for-augustine)
draws conclusions from each row separately using the same rules.

Read across a row to follow the reader through two hypothetical
moves. First comes M, the objection `!mind(word)`. In the last
column Reader also grants H, the hope that the intellect has been
healed, `healed(intellect)`. Each answer concerns only the evidence
and rules available at that point. **SUPPORTED** means that only
the affirmation follows and **OPPOSED** that only the denial follows.
The answer is **OPEN** if neither follows and **BOTH** if both do.

| Reading | Grants | Mind | Healing | Mind after objection | Healing after objection | Healing with objection and hope |
| --- | --- | --- | --- | --- | --- | --- |
| Clause | ∅ | OPEN | OPEN | OPPOSED | OPEN | SUPPORTED |
| Application | R | OPEN | OPEN | OPPOSED | OPPOSED | BOTH |
| Whole | A | SUPPORTED | OPEN | BOTH | OPEN | SUPPORTED |
| Passage | A R | SUPPORTED | OPEN | BOTH | OPPOSED | BOTH |

Imagine hearing only the answers from Whole and Passage. Both
affirm that the Word took a human mind and leave healing open.
Even after Reader raises the objection, both retain A alongside
its denial. To tell which reader applied the maxim we have to ask
about healing *after* the objection. Passage now gives a reason to
deny healing, so that when Reader adds the hope of healing it meets
a denial already in force. In Whole the same hope stands unopposed.

Clause and Application part company at exactly the same point,
although neither grants A. Adding hope alone leaves the mind verdict
unchanged in every row.

### When can the answers reveal the application?

The [account of remaining premises](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
gives a general way to answer this question. For each affirmation
and denial we want to observe, ask what is still missing from each
possible proof. We could distinguish the readings immediately by
asking whether the speaker grants R. Here we want to learn how much
we can tell from the answers about mind and healing alone.

Start with any set of direct grants, affirmative or negative, that
omits R. Adding R changes the healing verdict **exactly when M is present and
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
already follows without it. To see why, keep just
lines 3, 8 and 10 of the [original](../../sources/12-gregory/dialogue.txt).
In a fresh `python3.12 -B dialogue.py` session with no documents,
commitments or readings, Reader affirms (`+`) the application,
denies (`-`) assumption and asks (`?`) about healing.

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

**§1** Gregory distinguishes two kinds of sayings about Christ.
He assigns the higher sayings *τῇ θεότητι* (“to the divinity”)
and the more human ones *τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ* (“to the new Adam for our sake”).
This distinction helps us read the editor’s two claims about suffering
in the letter. The first, `suffered(word,human)`, says that the Word
suffered as man. The second, `!suffered(word,divine)`, denies that
he suffered as God. The subject remains the same while the respect
in which we speak of him changes. The distinction by itself cannot
establish [that suffering occurred](#who-suffered).

**§15** A similar difficulty arises over what the Son knows.
Ignorance of the last day might seem particularly good evidence
for a human mind. Yet *Δέκατον αὐτοῖς* (“tenth for them”)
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
ignorance where closer attention to “as man” reveals a qualification. The condition would then tell us
how to hear the saying without specifying which faculties the Son
assumed. Neither reading alone warrants `mind(word)`.

What makes the human attribution seem so clear to Gregory? The
[*γὰρ* (“for”)](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1794)
introduces a reason that [continues across the page break](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1864-L1867).
Gregory takes the unqualified title “the Son” as an invitation to
assign the ignorance to the human. Since the saying does not specify
whose Son, it leaves room to understand him here as the Son who
became man.

[Mason’s separate note on line 12](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1835-L1861)
first explains Gregory’s inference, then raises a possibility that
cuts against it. The absolute title may denote the eternal relation
of the Son to the Father rather than the temporary condition of his
human life. Gregory’s closing contrast still favours the distinction
between natures on line 11, but we can no longer appeal to the title
itself to confirm that preference. Identifying the Son by his eternal
relation would no more exclude a human intellect than reporting his
words as man would establish one. The title supplies neither
`mind(word)` nor `!mind(word)`.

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
paraphrases Mason’s notes, which the offline reader omits. Neither Elias’s own text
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
both answers about healing are **OPEN**.

Suppose instead that Trial withholds the affirmation drawn from §21.
With the objection alone, assumption falls from BOTH to OPPOSED,
yet healing still goes from **OPEN** to **OPPOSED**. With both mind
moves removed, healing stays **OPEN** before and after the maxim.
The [remaining premises](#when-can-the-answers-reveal-the-application)
explain the difference. The objection completes the maxim’s argument
against healing even when no one has affirmed a human mind. Merely
declining to draw that affirmation from §15 cannot do the same work.

## Two objections, one clash

Suppose Reader reports a clash over healing. Such a clash arises
when Reader grants the application of the maxim and
the hope of healing, then entertains the objection that the Word
left out the mind. But an objector could accept the need for complete
humanity and challenge the hope itself. Could we tell from the clash
which objection the speaker raised?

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
function A → ⊥, where ⊥ is empty. In the dialogue the two signs
of the mind claim can stand together, as they do in the Author trial
below. In the constructive argument a witness of A, meaning a proof
of A, would give the function A → ⊥ exactly what it needs to produce
an element of the empty type. That is impossible.

That difference lets us argue against omission. Given a maxim m of
type ¬A → ¬H and a witness h of H, we can turn any proposed refutation
n of A into a refutation m(n) of H. Applying it to h gives m(n)(h)
of type ⊥. We have refuted any proposed refutation of A. This is
the double negation **¬¬A** proved by `cannotOmit`.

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
the unit type, which has a single element. Ignoring the unit argument
turns any proof of ¬¬A into a maxim, so uniform recovery yields A.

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
proposed sign before adding it. A question (`?`) leaves the premises
unchanged. Between `push` and `pop` the speaker can try an objection
without keeping it. The name Author identifies the voice that accepts
the editor’s reading of the letter.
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

## Who suffered?

The reader who supplied the hope of healing can now put a similar
question to the editor. When Author affirms in
[line 18](../../sources/12-gregory/dialogue.txt#L18) that the Word
suffered in the flesh, where did the claim about an event come from?
This time the editor has included it among the letter’s premises.

In the [triangle of agreements](../research/agreement-topology.md#what-the-editor-can-change),
that decision gives Gregory and Cyril a common starting point.
The other two sides of the triangle join each writer to the Second
Council of Constantinople. Cyril and the council share the claim
that the Word was crucified. Gregory and the council share both the
title Mother of God for Mary and the affirmation of a human mind.
Either agreement completes a triangle. Withhold the event from
Gregory and both cycles in the study break at the same point.

For `Gregory101`, [gregory-passion](../../sources/catalog.json#L175-L190),
“Contrast of flesh and divinity”, the catalog transcribes *παθητὸν σαρκί, ἀπαθῆ θεότητι*.
Its gloss is “Capable of suffering in flesh, impassible in divinity.”
Both adjectives describe a capacity or its absence. Neither names
the one described. The editor supplies the Word as the subject and
understands flesh to mean his humanity. Even if our reader accepts
both decisions, the question of what happened remains. To answer it
we would need to see how the wider letter attributes suffering to
the Word. The [case notes](../../sources/12-gregory/README.md)
refer to an earlier discussion of the passion but supply no further
wording for it. The linked letter and extract remain unconsulted.

We can see what such evidence would look like in
[Cyril12, Anathema 12, object of the required confession](../../sources/catalog.json#L126-L140).
In *τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ* the participle *παθόντα*
attributes suffering to the Word of God by name. The catalog gloss
begins “The Word of God having suffered in flesh”. The editor
takes the content of the confession Cyril requires as a premise of
his argument. That is an editorial decision, but the event is
already there in the confession.

Returning to Gregory’s adjectives, our reader can reserve judgment
about the event in the flesh while keeping the denial
`!suffered(word,divine)`. If being impassible means being incapable
of suffering, it rules out any suffering in the divine nature. Being capable of suffering in the
flesh gives no corresponding assurance that it happened. A reader
who wishes to record only capacities would withhold both claims
about events, since the vocabulary has no predicate for capacity to
suffer. Either choice leaves the Marian title intact.

Can Gregory’s other writings help us separate the identity of the
sufferer from the question of what happened? Return to the new Adam
in [Oration 30 §1](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L160).
The phrase continues with *θεῷ παθητῷ κατὰ τῆς ἁμαρτίας*
(“to God capable of suffering against sin”). Here the adjective
agrees with “God”. Even if we identify this God with the Son, naming
him tells us who can suffer without implying that it is by virtue
of his divinity that he can suffer.

[Mason’s footnote](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
goes further. In his reading the divine person suffered by virtue
of the nature he assumed, while the Godhead itself remained free
from suffering. His [note on the continuation](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L179-L182)
helps explain how he gets from a capacity to a deed. Mason takes
the action against sin to mean overcoming sin by suffering. If the
suffering is the means of victory, the whole phrase evokes an event
that the adjective by itself leaves undecided.

For an event in Gregory’s own argument, the decisive turn comes in
[§5](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L578-L589).
Gregory rejects the suggestion that the divinity recoiled from the
sufferer. In explaining whose abandonment the psalm voices, he speaks
of **our** rescue *τοῖς τοῦ ἀπαθοῦς πάθεσιν* (“by the sufferings of
the impassible one”). Gregory presents the sufferings as the means
by which the rescue took place. In [§6](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L592-L597)
the language of learning obedience *ἐξ ὧν ἔπαθεν* (“from what he suffered”)
likewise presupposes suffering.

When Gregory returns to obedience in [§16](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1932-L1938),
he places such expressions *περὶ τὸ πάσχον* (“about that which
suffers”), in contrast to the immutable nature, the nature that
cannot change. Our reader might locate the experience in the nature
capable of suffering and still hesitate to name the Word as sufferer.
The strongest reason to take that further step lies in the grammar
of §5. In the phrase about our rescue, the Greek genitive tells us
whose sufferings they were. The paradox is that Gregory attributes
them to the very one he calls impassible. That supports a personal
reading of the oration without supplying the missing words of
Letter 101.

### How much of the letter must we cite?

Even if the wider letter warrants the event, a reader who cites
Gregory against a Christ without a human mind has yet to say where
Gregory affirms the Passion. The [mapping of Ep. CI](../../sources/12-gregory/case.json#L7-L16)
puts the mind beside the maxim in one passage and groups the Passion
with Mary’s title in another. On that division, the second passage
alone gives Gregory both his agreement with Cyril about suffering
and his agreement with Constantinople II about the title. To return
from the council to Gregory by way of the human mind, we must change
passages. The catalog excerpt quotes no Marian title. To establish
that the title and the event belong together in Gregory’s own
argument, we would need the wording that connects them.

We can check the effect of that choice while keeping the other 21
witnesses intact, including [553](../../sources/06-one-nature/case.json#L15-L34),
where mind, title and crucifixion come from different anathemas.
For each comparison, join witnesses whenever their common premises
prove either suffering in the flesh or the claim named in the second
column. Three witnesses fill a triangle only if all three share such
a proof. We count independent circuits that cannot be filled even
by combining triangles from across the collection, working modulo
two. The middle count tracks how many independent circuits from the
split reading survive when both passages become one witness.

| Event in Gregory | Second claim | Separate passages | Image | Whole letter |
| --- | --- | --- | --- | --- |
| Granted | Human mind | 0 | 0 | 1 |
| Granted | Marian title | 1 | 1 | 1 |
| Withheld | Human mind | 0 | 0 | 0 |
| Withheld | Marian title | 0 | 0 | 0 |

Why does only one of the two circuits in the whole letter require
the passages to be joined? The [merger theorem](../research/agreement-topology.md#which-loops-survive-a-merger)
lets us follow the proofs that each witness connects. Cyril already
links direct testimony of suffering to the argument from crucifixion,
and the council links that argument to the human mind. Joining the
passages closes this path by putting direct testimony and mind
together for the first time. For the title the corresponding link
was there all along. In neither case does joining the passages give
Gregory a new conclusion. His five premises are already closed under
the rules, and each belongs to one of the two passages.

Withholding only the event breaks both circuits, but we can still
test the difference between one citation and two. In the
[mapping of Constantinople III](../../sources/07-wills/case.json#L8-L15)
(`681`, “Exposition, following the five synods”), a single passage
supplies both mind and title. Neither of Gregory’s passages does.
This contrast survives even on the cautious reading of *παθητὸν*.
It concerns the local mappings. The [linked Exposition](https://www.papalencyclicals.net/councils/ecum06.htm)
was not consulted, and the division of the letter establishes no
literary boundary in Gregory’s argument.

### Can another passage restore the agreement?

Suppose our reader keeps the denial of divine suffering but withholds
the claim that the Word suffered in his humanity. The
[Chalcedon study](05-chalcedon.md#does-the-word-suffer-in-the-divine-respect)
offers a way to reach that conclusion from a different premise. In
[Oration 29 §20](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2324-L2326)
the Son who restores by the tree of life is also the one of whom
Gregory says *προσπήγνυται* (“he is nailed fast”). Our reader takes
the nailing on the tree to be the crucifixion of the Word in his
humanity. Call this premise K, `crucified(word,human)`. The editor’s
rule [`cross`](../../casaubon/corpus.py#L72-L73) says that crucifixion
in the flesh entails suffering in the flesh, so K suffices for P,
`suffered(word,human)`. The reader has now combined two works.
Neither `oration-29` nor `oration-30` is a registered document.

The table keeps the mind, maxim and Marian title throughout. The
first two answers in each row belong to the reader alone. For the
last two, keep only the **direct grants in common** with
[Cyril12, Anathema XII](../../sources/04-ephesus/case.json#L53-L60)
or [553, Anathema 10](../../sources/06-one-nature/case.json#L31-L34)
and ask whether those premises suffice for P. These comparisons
use the local mappings and all registered rules. The linked editions
of the anathemas were not consulted.

| Reading | Human suffering | Divine suffering | P with Cyril12 | P with 553 |
| --- | --- | --- | --- | --- |
| Registered letter | SUPPORTED | OPPOSED | SUPPORTED | OPEN |
| Capacities only | OPEN | OPEN | OPEN | OPEN |
| Retain divine denial alone | OPEN | OPPOSED | OPEN | OPEN |
| Retain denial and add K from Oration 29 | SUPPORTED | OPPOSED | SUPPORTED | SUPPORTED |

Read down the first column of answers. Our reader loses the
affirmation of suffering on returning to the adjectives and recovers
it by way of the cross. Even the comparison with Cyril gives the
same answer in the first and last rows. Cyril grants both P and K,
so he can share either starting point. In the first row the two
witnesses share P directly. In the last they can reason together
from K.

The council reveals the change because its selected clauses grant
only K of the two. In the first row the council and Gregory can each
establish P, yet they have no common proof of it. In the last row
all three witnesses can start from crucifixion. Pooling the premises
would hide this difference, since the council brings K to every
pool. The inference still needs the reader’s assent. If the last
reader declines `cross`, both common proofs disappear and the reader’s
own question about suffering in the flesh returns to OPEN.

The [result on pooling](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
applies once we hold K fixed. Compare two readers who **both** accept
K and `cross`, only one of whom also grants P directly. They have the
same *closure*, the full set of claims they can derive, and adding
any further premises to both preserves that equality. The first and
last rows of the table agree on suffering but have different closures,
since only the last establishes crucifixion. Bringing in Oration 29
changes what our reader can share with the council. It cannot settle
whether the letter itself gives Gregory and Cyril a common assertion
of the Passion.

In a fresh session with no documents, commitments or readings, the
following reduction omits the three fixed grants, which occur in
neither route to P. The first two questions give OPEN and OPPOSED.
The last gives SUPPORTED by `cross`.

```dialogue
Voice - suffered(word,divine)
Voice ? suffered(word,human)
Voice ? suffered(word,divine)
Voice + crucified(word,human)
Voice ? suffered(word,human)
```

The extracts from the orations follow Arthur James Mason’s 1899 editions of
*De Filio* in Open Greek and Latin, First1KGreek
[Oration 29](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml)
and [Oration 30](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The English glosses of the orations are tentative local renderings.
Spaces replace line and page breaks, omitting notes from the reading
text. The [wording test](../../tests/test_grounds_wording.py) checks
these phrases and comparisons. [Answer 136](../../agda/Sessions.agda#L1865-L1873)
checks the registered attribution in Author’s context alone.

```sh
python3.12 -B -m casaubon catalog --document Gregory101 'παθητὸν'
python3.12 -B -m casaubon.patristics oration-30 5
python3.12 -B -m casaubon.patristics oration-30 6
python3.12 -B -m casaubon.patristics oration-30 16
python3.12 -B -m casaubon.patristics oration-29 20
python3.12 -B -m unittest tests.test_grounds_wording
```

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
python3.12 -B -m unittest tests.test_warrant_scope_Gregory101
```

The [original certificates](../../agda/Sessions.agda#L1773-L1863)
cover Reader’s question about the mind, the clash over healing, the
restoration after discharge and Author’s answers from the letter.
[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share their inputs. Agda checks each verdict against its emitted
context.

The [Python test](../../tests/test_study_12.py) replays the three
blocks for Reader and Author. The [Oration 30 test](../../tests/test_context_12.py)
checks the excerpts and both editorial notes against the XML and replays
Trial with both mind moves, each alone and neither. Trial lies outside
the checked-in session certificates.

The replays can neither verify the constructive theorem nor establish
the historical attribution. The reader still has to judge whether
the maxim applies to each faculty and whether the letter attributes
an actual Passion to the Word. In each case the dialogue shows what
depends on that judgment. The evidence for it must come from the passage.
