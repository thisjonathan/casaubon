# Case 12 · Does healing establish that the Word took a human mind?

Could the Word, God’s Son, have taken a human body and soul without
taking a human mind? In Letter 101 to Cledonius, Gregory of Nazianzus
answers the objection with a maxim about healing. Whatever the Word
leaves out when he becomes human remains unhealed. If that holds for
each part of us, leaving out the mind would cost us the hope that
our very power of thought has been healed.

Suppose we go further and grant that the intellect has been healed.
Can we now conclude that the Word took a human mind? In Casaubon’s
dialogue the reader supplies the premise about healing. Even with
that premise, the maxim gives the reader no rule for affirming a
human mind. What the reader can show, on applying the maxim to the
intellect, is that accepting the objection would mean denying the
very healing just affirmed. The rules leave it open which claim to
give up.

Gregory’s own answer is easier to find. The case notes trace his
affirmation of a human mind to the wider argument of the letter.
In Oration 30 we can even read the list in which Gregory names
the mind among the things the Son took as his own. What work does
the maxim do if we already have that affirmation?

<a id="read-the-maxim"></a>

## The maxim and the letter

**Gregory101 · Gregory of Nazianzus, Letter 101 to Cledonius**  
[gregory-healing](../../sources/catalog.json#L191-L205) · Maxim following the objection about a mindless human  
[Early Church Texts · extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)

> Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον

The local catalog gives the gloss “For what is unassumed is unhealed.”
The opening word of the gloss renders *γὰρ*. Gregory is giving a
reason, but the words quoted here never mention the mind. According to the
[case notes](../../sources/12-gregory/README.md#L5-L21), the argument
in Letter 101 (Ep. CI) leads from the objection about a mindless human
through the example of half of Adam to the distinction between soul
and intellect. The notes also report that Gregory explicitly affirms
a human mind. The catalog gives no separate Greek quotation for that
affirmation. Neither the edition above nor
[the linked letter](https://www.newadvent.org/fathers/3103a.htm) was
consulted.

That difference in the evidence is easy to miss in the editor’s entry for
[Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11).
A speaker who accepts the passage receives two starting premises, or
*grants*, under the same reference. The editor takes `mind(word)`,
the affirmation that the Word took a human mind, from the wider
argument. Only `requires(intellect)` is attached to the maxim itself.
It records the editor’s decision to apply the maxim to the intellect.
If the Word failed to assume this faculty, that is, to take it as
his own, it would remain unhealed.

The [typed vocabulary](../../casaubon/corpus.py#L12-L36) lets us ask
one question about a person (`word`) and another about a faculty
(`intellect`). The [healing rule](../../casaubon/corpus.py#L63-L67)
connects them. Suppose the speaker called Reader accepts the application
and denies that the Word took a human mind, `!mind(word)`. Reader can
then deny that the intellect was healed, `!healed(intellect)`. The
exclamation mark records an explicit denial. No rule takes us back
from an affirmation of healing to an affirmation of assumption.

The editor leaves the objection and both answers about healing out
of Gregory’s entry. Even applying the maxim to the intellect
requires a choice about how to read the Greek.

### Does “what is unassumed” range over each faculty?

The two terms *ἀπρόσληπτον, ἀθεράπευτον* describe the same “what”
in the catalog gloss. Whatever is left out is itself what goes
unhealed. The excerpt names neither a faculty nor the one who
assumes it. Does the wording allow us to single out one faculty?

On a **distributive** reading, we can take each component of humanity
in turn. The objection about a mindless human gives us reason to
single out the intellect. The more sharply Gregory distinguishes
intellect from soul, the more natural it seems to ask what would
become of the intellect if the Word took the soul but left the
intellect out. Taking the Word as the one who assumes and applying
the maxim to this faculty gives the editor R, `requires(intellect)`.

A reader concerned with **the whole** can give the distinction between
soul and intellect a different role. If the example of half of Adam
shows why the Word had to take our humanity in full, the distinction
explains why even a body with a soul would fall short without a mind.
That reader can affirm A, `mind(word)`, while withholding R. What
remains in doubt is whether we can speak of the intellect’s healing
separately. The local excerpt gives too little of the surrounding
Greek to settle the scope.

Some of that difference disappears in the formal language. Since
`intellect` is the only Faculty, R looks the same whether the editor
accepts a principle about every component or just this instance.
There is no formula here for a general maxim left unapplied. Nor can
we substitute humanity as a whole for the intellect. Both
`requires(human)` and `healed(human)` are ill-typed because `human`
is a Nature. Withholding R therefore records neither a denial of the
maxim nor a proof about the whole.

Imagine two readers who agree that the Word took a human mind.
How could we tell whether either applies the maxim to the intellect?
The **Whole** row gives the affirmation alone (A). **Passage** adds
the application (R), completing the registered **first passage** of
Ep. CI. For comparison, **Clause** and **Application** differ over R
without drawing on the wider affirmation. The empty set ∅ means
the clause has supplied no grant in this vocabulary.

The [`assess` comparison](../research/observations.md#a-family-of-mappings-for-augustine)
follows each row separately. After the initial questions about mind
and healing, Reader raises the objection M, `!mind(word)`, then adds
the hope H, `healed(intellect)`, in the last column. **SUPPORTED**
means that only the affirmation follows from the evidence and rules
at that point, **OPPOSED** that only the denial follows. **OPEN**
means neither follows and **BOTH** means both do.

| Reading | Grants | Mind | Healing | Mind after objection | Healing after objection | Healing with objection and hope |
| --- | --- | --- | --- | --- | --- | --- |
| Clause | ∅ | OPEN | OPEN | OPPOSED | OPEN | SUPPORTED |
| Application | R | OPEN | OPEN | OPPOSED | OPPOSED | BOTH |
| Whole | A | SUPPORTED | OPEN | BOTH | OPEN | SUPPORTED |
| Passage | A R | SUPPORTED | OPEN | BOTH | OPPOSED | BOTH |

Even the objection fails to distinguish Whole from Passage if we
keep asking about the mind. Both readers now have Gregory’s affirmation
and the objector’s denial. Ask instead what happens to the intellect.
Only the reader who applied the maxim can say that it goes unhealed.
For that reader the hope of healing meets a denial already in force.
For the other it stands unopposed.

Clause and Application part company at exactly the same point,
although neither grants A. Adding hope alone leaves the mind verdict
unchanged in every row.

### When can the answers reveal the application?

We could simply ask whether Reader grants R. To find out when the
answers about mind and healing alone can tell us, the
[account of remaining premises](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
suggests looking for what each possible proof still needs.

Start with any set of direct grants, affirmative or negative, that
omits R. No registered rule concludes R, M, A or H, so adding R
cannot change the mind verdict or supply a hope of healing. There
are just two minimal ways to establish `!healed(intellect)`. Reader
can grant it directly or supply R and M together. Adding R therefore
changes the healing verdict **exactly when M is present and a direct
denial of healing is absent**.

A direct denial in both readings hides the difference permanently
from these questions. Whatever we add to both, each already has the
conclusion R could help prove. Otherwise M completes the proof only
for the reader with R. The verdict changes from OPEN to OPPOSED
unless H is present, in which case it changes from SUPPORTED to BOTH.

To isolate the role of hope, keep just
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
Hope makes the denial a source of conflict, but the argument for
the denial is complete without it. Where, then, might we find
positive evidence for the mind?

## Does Oration 30 give the same argument?

**§1** In Oration 30 Gregory has to explain how the same Son can be
spoken of in ways that seem incompatible. He distinguishes two kinds
of sayings about Christ.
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
ignorance where closer attention to “as man” reveals a qualification.
The condition would then tell us how to hear the saying without
specifying which faculties the Son assumed. Neither reading alone warrants `mind(word)`.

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

**§21** When Gregory explains the name “man”, we no longer have
to infer a faculty from what the Son says about the last day.
In listing what the Son became, sin excepted, Gregory names
*σῶμα, ψυχή, νοῦς* (“body, soul, mind”). By giving mind its own
place beside soul, he supplies independent grounds for `mind(word)`.
When he describes what the Son joins to himself to release it from
condemnation, he speaks in the very same sentence of
*τὸ κατακριθὲν ὅλον* (“the whole that was condemned”).

If the mind too came under death, how could it be left out of that
union? A reader might hear the letter’s maxim here. Yet Gregory can
name each part to show how fully the Son shared our humanity while
still speaking of the whole as released from condemnation. To conclude
that **any faculty left unassumed would remain unhealed**, we would
have to understand release from condemnation as healing and take
union to be necessary for the healing of each faculty. Only with
those further steps would this passage support `requires(intellect)`.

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

Trial’s two claims about the mind already give **BOTH**, yet healing
stays **OPEN** until the maxim makes it **OPPOSED**. Which of the
two claims did the work? Remove the affirmation drawn from §21 and
the mind verdict falls to OPPOSED, but healing still goes from OPEN
to OPPOSED. Remove the objection instead and both answers about
healing are OPEN, just as they are when both mind moves are removed.

The objection supplies the [remaining premise](#when-can-the-answers-reveal-the-application)
the maxim needs. A reader who hesitates to infer a mind from §15
has supplied no such denial.

## Two objections, one clash

Suppose we hear only that Reader has grounds both to affirm and to
deny healing. Can we infer that someone objected to Christ having a
human mind? Even someone who accepts the need for complete humanity
could challenge the hope of healing itself. To compare the objections,
start each time with Reader’s application of the maxim and hope of
healing.

| Hypothetical addition to Reader | Healing | Human mind | Ground for denying healing |
| --- | --- | --- | --- |
| None | SUPPORTED | OPEN | None |
| Denial of assumption | BOTH | OPPOSED | Maxim and objection |
| Denial of healing | BOTH | OPEN | Direct grant |
| Both denials | BOTH | OPPOSED | Direct grant and an available rule |

The middle rows give the same clash over healing. In the original
trial we can trace the denial back to the objection about the mind
because only the healing rule could have produced it. In the
[direct counterfactual](../../agda/Healing.agda#L106-L118) Reader
denies healing outright. Here `directConflict` establishes the clash
while `noDenial` rules out any derivation of the objection.

The last row shows why excluding all direct denials would go too far.
Although the [interpreter](../../casaubon/dialogue.py#L112-L134)
displays the direct grant, the objection is still among Reader’s
premises. We can tell what evidence was available without knowing
which proof the speaker used.

For fixed grants, the [Healing proof note](../laws/Healing.md)
shows exactly when we can infer a denial of assumption from a denial
of healing. We must be able to derive the objection whenever the
speaker denies healing directly. That condition suffices because the
only other route already requires the objection. Neither the maxim
nor an affirmation of healing is needed as a separate premise
([`invert` and `necessary`](../../agda/Healing.agda#L84-L104)).

The hope of healing gives Reader a reason to question the objection itself.
If it forces us to deny the very healing we have granted, can we
reject the objection and affirm that the Word took a human mind?

<a id="change-the-meaning-of-negation"></a>

## What changes with constructive negation?

In the original trial, withdrawing the objection removes the denial
of healing. It gives Reader no new grounds for affirming a human mind.
As `undecided` shows in [Reports](../../agda/Healing.agda#L9-L46),
the maxim and the hope of healing support neither answer about the
mind. Reader must add the denial as a separate premise, `denyMind`,
to produce the clash over healing in `conflict`. The Author trial
below admits that same denial alongside the affirmation that
`author` draws from the wider letter.

Suppose instead that denying a claim means showing how any proof
of it would lead to an impossibility. In [Constructive](../../agda/Healing.agda#L48-L65),
A says that the Word assumed a human intellect and H that the intellect
is healed. A refutation of A, written ¬A, is a function A → ⊥. It
takes a proof of A and must return an element of ⊥, which has none.
A proof and a refutation can no longer coexist.

The maxim now turns a refutation of assumption into a refutation
of healing. Write m for this function (¬A → ¬H). Given a proof h
of healing, we can rule out any proposed refutation n of assumption,
since applying m(n) to h would give the impossibility m(n)(h).
What we have proved is that **no refutation of A can stand**.
This is the double negation ¬¬A in `cannotOmit`.

A proof of A itself would take one more step. If we can decide A,
producing either a proof or a refutation, only the proof remains
possible (`recover`). More generally, the ability to pass from ¬¬A
to A is called *stability* (¬¬A → A). With healing in hand, stability
takes us from the result of `cannotOmit` to A. For fixed A and H,
`H → Stable A` is the
[exact condition](../laws/Healing.md#what-if-healing-means-just-the-healing-of-the-intellect)
for recovering A from **any** constructive maxim and proof of healing.

Conversely, suppose we can recover A this way. Given h and a proof
d of ¬¬A, we can construct a maxim ourselves. Any refutation n of A
already leads to the impossibility d(n), whatever proof of healing
we offer. Using this maxim and h to recover A gives us stability
whenever we have healing.

Recovery for *every* A and H is [equivalent to double-negation elimination](../../agda/Healing.agda#L67-L82),
which allows that last step for any A. To see why uniform recovery
implies this principle, take H to be the unit type. Its single
element supplies h in the preceding argument, whatever A may be.

Why can’t Reader use this argument? Try taking A to mean that
**Reader can prove** the mind claim from the initial grants, and H
that Reader can prove healing from them. Now `undecided` gives us a
refutation of A, while Reader’s own grant proves H. A constructive
maxim would refute H at once, before anyone raised the objection.
So no such function exists ([`noConstructiveMaxim`](../../agda/Healing.agda#L120-L124)).

The missing step comes before stability even enters the argument.
Indeed, A is stable here because any proof of ¬¬A would contradict
our refutation of A. Even so, Reader’s signed grant of the maxim
cannot supply the missing function
([`noSignedRecovery`](../../agda/Healing.agda#L125-L170)).

We can leave Gregory’s own logic undecided. In Oration 30 §21 he
names the mind alongside the soul, so we need no argument from
healing to learn what he thought the Word assumed. On the distributive
reading of Letter 101, the maxim explains what we would lose if the
Word had left the mind out. Our power of thought would remain unhealed.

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

The reader supplied the hope of healing. Who supplied the claim in
[line 18](../../sources/12-gregory/dialogue.txt#L18) that the Word
suffered in the flesh? This time the editor counts the event among
the premises of Letter 101. On that reading Gregory agrees with
Cyril of Alexandria about the Passion, Christ’s suffering on the
cross. Here too we need to ask how much the quoted words establish.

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

The two halves of Gregory’s phrase have unequal force. If impassible
means incapable of suffering, we can retain `!suffered(word,divine)`
while reserving judgment about the event in the flesh. Being able
to suffer gives no assurance that he suffered. A reader
who wishes to record only capacities would withhold both claims
about events, since the vocabulary has no predicate for capacity to
suffer. Either choice leaves Mary’s title Mother of God intact.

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

The [triangle of agreements](../research/agreement-topology.md#what-the-editor-can-change)
shows what hangs on the editor’s decision. Gregory and Cyril agree
that the Word suffered. Cyril and the Second Council of Constantinople
agree that the Word was crucified. To complete the circuit from the
council back to Gregory we can cite either the human mind or Mary’s
title. Withhold the event from Gregory and both routes break at the
same point.

The [mapping of Ep. CI](../../sources/12-gregory/case.json#L7-L16)
puts the mind beside the maxim in one passage and groups the Passion
with Mary’s title in another. The second passage alone would take
us from Cyril through Gregory to the council by way of the title.
To make the same journey by way of the mind we must change passages.
The catalog excerpt quotes no Marian title. To establish that the
title and the event belong together in Gregory’s own argument, we
would need the wording that connects them.

We can check the effect of that choice while keeping the other 21
witnesses intact, including [553](../../sources/06-one-nature/case.json#L15-L34),
where mind, title and crucifixion come from different anathemas.
For each comparison, join witnesses whenever their common premises
prove either suffering in the flesh or the claim named in the second
column. Three witnesses fill a triangle only if all three share such
a proof. We count independent circuits that cannot be filled even
by combining triangles from across the collection. We work modulo
two, so a side traced twice cancels out. The middle count, Image,
tells us how many independent circuits from the split reading
survive when both passages become one witness.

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

The replays check the consequences of a reading. They cannot verify
the constructive theorem or decide whether the letter attributes an
actual Passion to the Word. Even a reader persuaded by the list in
Oration 30 that Christ took a human mind can still ask whether the
maxim applies to each faculty separately.
