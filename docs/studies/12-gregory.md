# Case 12 · Does healing establish that the Word took a human mind?

In Letter 101 to Cledonius, Gregory of Nazianzus confronts the
objection that Christ could be human without a human mind. His maxim
about healing seems to offer a short answer. If what the Word left
unassumed remains unhealed, and the human intellect has been healed,
must the Word have taken a human mind?

In Casaubon’s dialogue a reader who grants both premises still lacks
a signed proof that the Word took a human mind. The force of the maxim
appears when we let the objection stand. If the Word left the intellect
out, then on this reading the intellect itself remains unhealed, in
direct conflict with what the reader grants. In the mapping of Letter 101,
the wider argument supplies the affirmation of a human mind. Elsewhere
Gregory gives us independent grounds for that affirmation in his account
of what the Son became.

<a id="read-the-maxim"></a>

## The maxim and the letter

**Gregory101 · Gregory of Nazianzus, Letter 101 to Cledonius**  
[gregory-healing](../../sources/catalog.json#L191-L205) · Maxim following the objection about a mindless human  
[Early Church Texts · extract from PG 37, cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)

> Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον

The local catalog gloss reads “For what is unassumed is unhealed.”
The [case notes](../../sources/12-gregory/README.md#L5-L21) place these
words in an argument that runs from the objection about a mindless
human through the example of half of Adam to the distinction between
soul and intellect in Ep. CI. The transcription, gloss and account
of the argument here come from the local records. The edition above and
[the linked letter](https://www.newadvent.org/fathers/3103a.htm) were
not consulted.

The catalog assigns the maxim a single premise, or grant,
`requires(intellect)`. Healing the intellect presupposes its assumption.
In the [typed vocabulary](../../casaubon/corpus.py#L12-L36), both
`requires` and `healed` concern a Faculty (`intellect`), whereas
`mind` concerns a Person (`word`). The
[healing rule](../../casaubon/corpus.py#L63-L67) connects the two.
Given the application of the maxim and a signed denial that the Word
took a human mind, `!mind(word)`, it yields `!healed(intellect)`.
There is no reverse step from healing to assumption.

Where, then, does the affirmation enter? The mapping of
[Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11)
grants `mind(word)` alongside `requires(intellect)`. The case notes
attribute the affirmation to Gregory’s surrounding argument, for which
the catalog gives no separate Greek quotation. Neither the objection
nor either sign of healing belongs to the letter’s grants. Even the
choice to speak of the intellect’s healing calls for explanation.

### Does “what is unassumed” range over each faculty?

The pair *ἀπρόσληπτον, ἀθεράπευτον* describes the same “what” on
both sides of the catalog gloss. The excerpt names neither a faculty
nor the one who assumes it. On a **distributive** reading, whatever
component of humanity the Word leaves out would itself remain unhealed.
The objection about a mindless human gives us reason to single out the
intellect, especially since the case notes distinguish it from the soul.
Taking the Word as subject and the intellect as one such component
gives the editor R, `requires(intellect)`.

A reader concerned with **the whole** might take the example of half
of Adam to establish the need for complete humanity. On this account
the distinction between soul and intellect explains why a soul alone
would leave something out. Such a reader could affirm A,
`mind(word)`, on the surrounding argument. Does it also warrant
speaking of the intellect’s own healing? The more sharply Gregory
distinguishes the intellect from the soul, the more natural that
further step may seem. The local excerpt lacks the surrounding Greek
needed to settle the scope.

There is a loss in recording either reading. Since the only Faculty
is `intellect`, R looks the same whether the editor accepts a principle
about every component or just this instance. A general maxim left
unapplied has no formula here, and both `requires(human)` and
`healed(human)` are ill-typed because `human` is a Nature. Withholding
R therefore records neither a denial of the maxim nor a proof about
the whole.

The first two rows isolate the clause with and without the application.
The last two retain A, comparing the reading concerned with the whole
to the registered **first passage** of Ep. CI. The
[`assess` comparison](../research/observations.md#a-family-of-mappings-for-augustine)
starts with all the grants shown for each row and derives their
consequences separately under the same rules. Two hypothetical additions
bring out the difference between the readings. M is the objection
`!mind(word)`, and H is Reader’s hope that the intellect has been
healed, `healed(intellect)`.

Each answer records which signs follow in this fragment. For the
questions in the table, **SUPPORTED** means the affirmation alone
follows and **OPPOSED** the denial alone. Where neither follows the
answer is **OPEN**. Where both follow it is **BOTH**.

| Reading | Grants | Mind | Healing | Mind after objection | Healing after objection | Healing with objection and hope |
| --- | --- | --- | --- | --- | --- | --- |
| Clause | ∅ | OPEN | OPEN | OPPOSED | OPEN | SUPPORTED |
| Application | R | OPEN | OPEN | OPPOSED | OPPOSED | BOTH |
| Whole | A | SUPPORTED | OPEN | BOTH | OPEN | SUPPORTED |
| Passage | A R | SUPPORTED | OPEN | BOTH | OPPOSED | BOTH |

Whole and Passage initially agree on both questions. Even under
objection they agree that there are grounds on both sides of the mind
question. Their difference emerges over healing. Passage includes R,
so the objection yields a denial of healing. Adding Reader’s hope
therefore produces a clash in Passage and an unopposed affirmation
in Whole. Clause and Application differ in just the same way without
A. With hope alone the mind verdict stays unchanged in every row.
Even on the distributive reading, the affirmation enters with the
wider passage.

### When can the answers reveal the application?

The [account of remaining premises](../research/theory.md#constructing-the-classes-without-a-table-of-partners)
explains both pairs of rows. It asks what further grants would complete
a proof of each sign we observe. Here we observe only the verdicts on
mind and healing. Asking about R itself would distinguish the assignments
immediately.

For any common background of direct signed grants lacking R, adding R
changes the healing verdict **exactly when M is present and a direct
denial of healing is absent**. It never changes the mind verdict.
The reason lies in the conclusions of the registered rules. No rule
supplies R, M, A or H, and there are just two minimal sets of grants
that establish `!healed(intellect)`. One consists of the denial itself.
The other consists of R and M.

Once the denial is granted directly, no later additions common to the
two readings can reveal the difference through these verdicts. In the
absence of that denial, M completes a proof only on the side with R.
H determines whether the change is from OPEN to OPPOSED or from
SUPPORTED to BOTH. This is an instance of the general argument about
observations under extensions.

Reader’s hope can therefore drop out of the exchange altogether.
In a fresh `python3.12 -B dialogue.py` session without documents,
commitments or readings, lines 3, 8 and 10 of the
[original](../../sources/12-gregory/dialogue.txt) isolate the two
premises needed to deny healing.

~~~dialogue
Reader + requires(intellect)
Reader - mind(word)
Reader ? healed(intellect)
~~~

The answer is OPPOSED. Either commitment by itself leaves healing
OPEN. Keeping only the objection gives the Clause trial. We can thus
see what the objection costs without assuming that the intellect has
been healed. For independent evidence that the Word did take a human
mind, we can turn to Gregory’s account of the Son.

## Does Oration 30 give the same argument?

**§1** Gregory begins by distinguishing the sayings we attribute to
Christ. He assigns the higher sayings *τῇ θεότητι* (“to the divinity”)
and the more human ones *τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ* (“to the new Adam for our sake”).
This distinction helps explain how the letter’s mapping can keep one
subject in `suffered(word,human)` and `!suffered(word,divine)` while
varying the respect. By itself it cannot establish that an event
occurred. A similar difficulty arises when the saying concerns what
the Son knows.

**§15** Ignorance of the last day might seem particularly good
evidence for a human mind. Yet *Δέκατον αὐτοῖς* (“tenth for them”)
introduces the opponents’ objection. Gregory’s reply turns on a change
of verb in *γινώσκει μέν, ὡς θεός, ἀγνοεῖν δέ φησιν, ὡς ἄνθρωπος*
(“he knows as God, but says he does not know as man”). He adds a condition,
*ἄν τις τὸ φαινόμενον χωρίσῃ τοῦ νοουμένου* (“if one distinguishes
what appears from what is understood”). At the close of §15 he assigns
the ignorance *τῷ ἀνθρωπίνῳ, μὴ τῷ θείῳ* (“to the human, not the divine”).

That closing contrast favours the reading preferred in
[Mason’s editorial footnote on line 11](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L1820-L1834).
On this account the condition distinguishes the Lord’s human nature as
what is seen from his divine nature as what is unseen. Mason reports
that Elias reads it this way too. To infer a human mind we would still
have to understand the ignorance as a limitation of a human intellect
the Son assumed. The verb “says” leaves room to ask whether the saying
describes such a limitation.

The note’s alternative distinguishes the appearance of the saying from
its meaning. What sounds to a casual reader like an assertion of
absolute ignorance turns out, on closer attention to “as man”, to be
qualified. On this reading the condition tells us how to hear the
saying without specifying which faculties the Son assumed. Neither
reading alone warrants `mind(word)`.

**§21** When Gregory explains the name “man”, the evidence changes.
He includes *σῶμα, ψυχή, νοῦς* (“body, soul, mind”) in what the Son
became, sin excepted. Here we have an independent reason to grant
`mind(word)`. Yet the very sentence that names the mind also speaks
of the whole. The Son joins to himself *τὸ κατακριθὲν ὅλον* (“the whole that was condemned”)
to release it from condemnation.

A reader might hear the letter’s maxim here already. If the mind too
came under death, how could it be left out of that union? The list
tells us that the Son included it. To infer that **any faculty left
unassumed would remain unhealed** requires us both to understand
release from condemnation as healing and to make union necessary for
each faculty. On that reading we would have grounds for adding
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

The oration enters the dialogue only through a reader’s interpretation.
The name `oration-30` is an [offline reader key](../../sources/_texts/first1k/README.md)
and supplies no document grants.

```sh
python3.12 -B -m casaubon.patristics oration-30 1
python3.12 -B -m casaubon.patristics oration-30 15
python3.12 -B -m casaubon.patristics oration-30 21
```

In a fresh `python3.12 -B dialogue.py` session with no documents, grants
or readings, the voice Trial provisionally accepts the §21 reading
that the Son took a human mind. Trial then entertains the same
hypothetical objection as Reader, leaving the conditional aside until
after the first question about healing.

```dialogue
Trial + mind(word)
Trial - mind(word)
Trial ? healed(intellect)
Trial + requires(intellect)
Trial ? healed(intellect)
```

Although the two claims about the mind give **BOTH** on assumption,
healing stays **OPEN** until the application of the maxim makes it
**OPPOSED**. Without the second move both answers about healing are
**OPEN**. Even where the Greek names the mind, the conditional still
needs the objection to yield a denial of healing.

## Two objections, one clash

If all we knew was that Reader had grounds both to affirm healing
and to deny it, could we recover the objection? Reader grants the
application of the maxim and, hypothetically, the healing of the
intellect. In the original trial the objector disputes the completeness
of the humanity assumed. An objector who accepts the demand for complete
assumption could instead dispute whether the intellect was healed,
challenging Reader’s second premise directly.

| Hypothetical addition to Reader | Healing | Human mind | Ground for denying healing |
| --- | --- | --- | --- |
| None | SUPPORTED | OPEN | None |
| Denial of assumption | BOTH | OPPOSED | Maxim and objection |
| Denial of healing | BOTH | OPEN | Direct grant |
| Both denials | BOTH | OPPOSED | Direct grant and an available rule |

The middle rows agree on healing. Only in the first of them does the
objector have to say anything about Christ’s mind. In the other, the
two signs of healing are already present in the grants, leaving the
question of assumption OPEN. The last row gives the same two verdicts
as the trial with the objection to assumption alone. What has changed
is the number of ways to establish the denial of healing.

The [Healing proof note](../laws/Healing.md) asks exactly when the
negative half of the clash warrants a denial of assumption. For any
fixed grants in this calculus, [`invert` and `necessary`](../../agda/Healing.agda#L84-L104)
give a necessary and sufficient condition. **Every local grant denying
healing must yield a derivation denying assumption in that context.**
A proof by the healing rule already contains the objection. The only
other way to deny healing is by a local grant, to which any proposed
reverse inference must also apply. Neither positive healing nor the
maxim is a separate premise of this reverse inference.

In the original trial there is no local denial of healing, so the
rule must account for it. In the
[direct counterfactual](../../agda/Healing.agda#L106-L118),
`directConflict` establishes the clash while `noDenial` rules out the
objection to assumption. The last row shows why excluding all direct
denials would be too strong. There the objection is available even
though the [interpreter](../../casaubon/dialogue.py#L112-L134) still
displays the direct grant. Recovering a premise cannot tell us which
proof a speaker used.

Reader might have hoped to do more than recover the objection. If
denying assumption leads to a clash over healing, why can we not
dismiss the objection and affirm that the Word took a human mind?

<a id="change-the-meaning-of-negation"></a>

## What changes with constructive negation?

The dialogue keeps a denial distinct from a proof that affirmation is
impossible. In [Reports](../../agda/Healing.agda#L9-L46), `undecided`
excludes proofs of either sign of the mind claim in Reader’s initial
context. We can therefore prove that Reader cannot derive the
affirmation there, yet Reader still lacks a signed denial. In the
trial `denyMind` supplies that denial and `conflict` pairs the two
proofs about healing. In the letter `author` uses the direct
affirmation.

In [Constructive](../../agda/Healing.agda#L48-L65), A means assumption
of the human intellect and H its healing. Here a negation ¬A is a
function A → ⊥, where ⊥ is empty. A witness of A and such a function
would produce an inhabitant of ⊥, whereas the two signed reports about
the mind can stand together in the Author trial below. This difference
allows a constructive argument against omission. Given a maxim m of type
¬A → ¬H and a witness h of H, any n of type ¬A yields m(n)(h) of type
⊥. Thus `cannotOmit` gives **¬¬A**.

Could A and H simply mean affirmative derivability in Reader’s initial
context? [`noConstructiveMaxim`](../../agda/Healing.agda#L120-L124)
rules this out for the proposed maxim. On that interpretation we
already have a proof that A is impossible and a witness of H. Applying
m would produce ⊥ before anyone had raised an objection. Reader can
grant the signed maxim even in a context where no such function exists.

With the constructive maxim in hand, what would close the distance
from ¬¬A to A? A decision for A suffices by `recover`. For this particular
A and H the [exact condition](../laws/Healing.md#what-if-healing-means-just-the-healing-of-the-intellect)
for recovery from **any** constructive maxim and healing is
`H → Stable A`, where stability means ¬¬A → A. Given h, the condition
supplies the stability needed to eliminate the double negation above.
Conversely, given h and d of type ¬¬A, we can form a maxim sending n
and any healing witness to d(n). Recovery with this maxim and h yields
A. Even stability of affirmative derivability in Reader cannot supply
the missing constructive maxim
([`noSignedRecovery`](../../agda/Healing.agda#L125-L170)).

Recovering A uniformly for arbitrary A and H is
[equivalent to double-negation elimination](../../agda/Healing.agda#L67-L82).
One direction applies elimination to ¬¬A. In the other, H is the unit
type. Ignoring the unit argument turns any proof of ¬¬A into a maxim,
so uniform recovery yields A.

Gregory’s own logical commitments remain open. We need no decision
about a general principle of logic to locate the affirmation of a
human mind in the letter. The wider argument supplies it directly in
the mapping, just as the list in the oration gives us reason to affirm
it independently. The conditional explains what would be at stake in
leaving the mind out.

## Replay the argument

From the repository root, the catalog search identifies the grant
attached to the maxim. The two source queries ask about the wider
letter and return `SUPPORTED` and `OPEN` respectively. The final
command replays the original dialogue.

```sh
python3.12 -B -m casaubon catalog --document Gregory101 'ἀπρόσληπτον'
python3.12 -B -m casaubon source Gregory101 'mind(word)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
python3.12 -B -m casaubon run 12
```

The [original dialogue](../../sources/12-gregory/dialogue.txt#L1-L19)
and each replay begin without documents, commitments or lexical readings.
For each block, including the reduced exchange and Trial above, start
a fresh `python3.12 -B dialogue.py` at the root. Comments give first
responses, omitting `BEFORE COMMITMENT` on `+` and `-`. These moves
check the proposed sign before adding it.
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

The first rule check stops because Reader has yet to deny assumption.
Once Reader does so, the clash over healing appears immediately, before
the second rule check reports `BOTH  !healed(intellect)`. After `pop`
only the positive report of healing survives. Author starts from the
letter and can affirm the mind while leaving healing open.

The original ends with two more `SUPPORTED` answers. Author’s
`suffered(word,human)` comes from [Ep. CI, attribution of the passion and the Marian title](../../sources/12-gregory/case.json#L12-L16).
The [catalog note](../../sources/catalog.json#L175-L190) distinguishes
capacity from the stronger event attribution in the mapping. The final
query `Reader&Author ? mind(word)` pools the two voices’ grants for
one question. Author supplies the proof. Intersecting their separate
conclusions would omit it because Reader still lacks it.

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

Before commitment the direct denial is `OPPOSED` because Reader
already affirms healing. The two pairs of questions reproduce the last
two rows of the table. Although adding the denial of assumption leaves
the healing verdict unchanged, the final rule check now shows a second
route to the same denial.

### What if the denial meets an affirmation?

Here the objection meets the letter’s own affirmation. Author names
the dialogue voice who entertains this counterfactual.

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

The immediate clash has moved from healing to the mind. The letter’s
affirmation can coexist with the denial that activates the rule, but
without Reader’s extra premise only the negative sign of healing
follows. Neither clash settles the unrelated creation question.

The [NoMind trial in case 11](11-counterpositions.md#index-by-signed-objection)
shows why the clash over the mind can arise independently of Gregory’s
maxim. There the objection meets the affirmation from `382` or `451`
in separate pools. Each gives `BOTH` on the mind without invoking healing.

## Verification

The [mapping test](../../tests/test_foundations_gregory.py) checks
the first table by comparing `assess` with independent rounds of rule
application. It also replays the reduction and both deletions. Across
the 16 subsets of A, H, M and a direct denial of healing, adding R
changes four healing verdicts and no mind verdicts. Those four are
precisely the cases in which the objection is present and the denial
of healing has yet to be granted directly.

```sh
python3.12 -B -m unittest tests.test_foundations_gregory
```

The [original certificates](../../agda/Sessions.agda#L1773-L1863)
cover the mind question, clash, restoration and letter answers.
[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts. The
[Python test](../../tests/test_study_12.py) replays the three blocks
for Reader and Author, while the [Oration 30 test](../../tests/test_context_12.py)
checks the excerpts against the XML and replays Trial with and without
the objection. Trial lies outside the checked-in session certificates.
The replays cannot verify the constructive theorem or establish the
historical attribution. Whether Gregory’s words warrant the application
to each faculty remains a question for the reader of the passage.
