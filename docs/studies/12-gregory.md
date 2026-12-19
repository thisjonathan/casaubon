# Case 12 · Does healing establish that the Word took a human mind?

If you grant Gregory’s maxim and add that the intellect is healed, the
dialogue leaves `mind(word)` **OPEN**. Load the letter instead and the
answer is **SUPPORTED**. Which words account for the difference?

## Read the maxim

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

From the repository root, follow the phrase to its grant and then query
the wider fragment.

```sh
python3.12 -B -m casaubon catalog --document Gregory101 'ἀπρόσληπτον'
python3.12 -B -m casaubon source Gregory101 'mind(word)'
python3.12 -B -m casaubon source Gregory101 'healed(intellect)'
python3.12 -B -m casaubon run 12
```

1. **Maxim.** The catalog links just `requires(intellect)`. Specializing
   the maxim to this faculty is an editorial choice. The [healing rule](../../casaubon/corpus.py#L63-L67)
   needs that grant **and** `!mind(word)` to infer `!healed(intellect)`.
   It has no reverse step from healing to assumption.
2. **Express affirmation.** At [Ep. CI, against a Christ without a human mind](../../sources/12-gregory/case.json#L8-L11)
   the case also grants `mind(word)` directly. The notes attribute this
   position to Gregory in the surrounding argument. The catalog supplies
   no separate Greek quotation for that affirmation.
3. **Hypothetical denial.** The reader can try `!mind(word)` as an objection.
   Neither this denial nor either sign of healing belongs to the letter’s
   grants. In the [typed vocabulary](../../casaubon/corpus.py#L12-L36),
   `mind` takes a Person (`word`), while `requires` and `healed` take a
   Faculty (`intellect`).

## Replay the argument

The [original dialogue](../../sources/12-gregory/dialogue.txt#L1-L19)
starts without documents, commitments or lexical readings. For each block
below start a fresh `python3.12 -B dialogue.py` at the root and paste the
lines. Comments give the first response, omitting the
`BEFORE COMMITMENT` prefix on `+` and `-`. Those moves check the proposed
sign **before** adding it. [OPEN](../dialogues/README.md#what-the-results-mean)
means neither sign follows in the current fragment.

Keep original lines 3–13 and 15–17. The fresh session already has no
shared documents. Reader supplies healing hypothetically. Author selects
the full mapped fragment.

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

The missing premise at the first rule check matters. Silence about a mind
cannot supply its denial. Adding the denial immediately reports a clash
on healing. Reader retains the positive premise and derives the negative
one. The second rule check therefore also reports `BOTH  !healed(intellect)`.
After `pop` only the positive report of healing survives.

The original ends with two more `SUPPORTED` answers. Author’s
`suffered(word,human)` comes from [Ep. CI, attribution of the passion and the Marian title](../../sources/12-gregory/case.json#L12-L16).
The [catalog note](../../sources/catalog.json#L175-L190) distinguishes
capacity from the stronger event attribution in the mapping.
`Reader&Author ? mind(word)` pools their grants for one question.
Author supplies the proof. Intersecting the separate conclusions would
omit it because Reader still lacks it.

## What if the denial meets an affirmation?

In this **hypothetical** variation, put the objection in the same context
as the letter. The name Author identifies a dialogue voice. The added
objection is ours.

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

## Change the meaning of negation

In [Reports](../../agda/Healing.agda#L9-L46), `undecided` rules out
derivations of both signs of the mind claim in Reader’s initial trial.
That proof of absence cannot serve as the signed denial. The constructor
`denyMind` supplies it in the extended trial. `conflict` pairs the two
healing proofs, and `author` uses the letter directly.

In [Constructive](../../agda/Healing.agda#L48-L65), let A mean that the
Word assumed the human intellect and H that it is healed. Now ¬A means
a function A → ⊥, where ⊥ is empty. Given the maxim m of type ¬A → ¬H
and a witness h of H, a proposed n of type ¬A yields m(n)(h) of type ⊥.
Thus `cannotOmit` gives **¬¬A**. In the second dialogue the two signs
of A can stand together. Here a witness of A and a function A → ⊥
would yield an inhabitant of the empty type.

A decision for A suffices to recover A by `recover`. Recovering A uniformly
for arbitrary A and H is [equivalent to double-negation elimination](../../agda/Healing.agda#L67-L82).
One direction applies elimination to ¬¬A. In the other, take H to be the
unit type and turn any proof of ¬¬A into a maxim by ignoring the unit
argument. This comparison leaves Gregory’s own logical commitments open.

The [original certificates](../../agda/Sessions.agda#L1773-L1863)
cover the mind question, clash, restoration and letter answers.
[Forward closure and backward search](../../agda/README.md#what-the-check-establishes)
share inputs. Agda checks the emitted contexts. The [Python test](../../tests/test_study_12.py)
replays both blocks, including the new variation. It cannot verify the
constructive theorem or the historical attribution.
