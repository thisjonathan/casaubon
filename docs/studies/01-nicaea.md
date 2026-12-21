# Nicaea I and Arius · Before what?

At the close of Arius’s letter to Eusebius of Nicomedia, a clause
about the Son’s begetting ends with **οὐκ ἦν**, “he was not”. The same
words close a clause in the anathemas of Nicaea. Whose assertion is it?
If we attribute the words in each case to the writer, Arius and the
council appear to agree on the very point at issue. Neither excerpt
alone tells us who endorses the claim. On the reading defended here,
Arius speaks for himself, while the council reports the claim in order
to condemn it.

That leaves a difficulty in Arius’s own account. How can he place
the Son before the ages and still say that the Son lacked existence
before he was begotten? The answer turns on what comes after *before*.
A beginning prior to the ages would still be a beginning. The two
witnesses divide over the Son’s existence before his own generation.

The [local catalog](../../sources/catalog.json) supplies the transcriptions,
English glosses and reading notes for the letter and creed. Both the
glosses and the mapping of passages to claims are editorial. The edition
links record provenance only. No external edition or variant was consulted.

<a id="read-the-letter-in-two-steps"></a>

## Two points of reference in the letter

The [case mapping](../../sources/01-nicaea/case.json#L19-L28) locates
both passages under `Arius` at the close of the letter in *Church History*
I.4. Earlier in the letter Arius reports an opponent’s teaching, but
by the close, according to the [case notes](../../sources/01-nicaea/README.md),
he is giving his own account. The catalog follows the letter to Eusebius
of Nicomedia in [Urkunde 1, Theodoret column](https://www.fourthcentury.com/urkunde-1/)
(GCS 44, pp. 25–26).

**[arius-ages](../../sources/catalog.json#L3) · §3, Arius states his own position**

> ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων
>
> He came to be before times and before ages.

If the Son precedes even the ages, we might suppose that he can have
had no beginning. Yet the gloss “came to be” allows us to read the
clause as placing his beginning before the ages. What the two readings
share is the Son’s priority to the ages. Casaubon records that much
as `beforeages(word)`, leaving the kind of priority undecided. In §4
the point of reference shifts to the Son’s own generation.

**[arius-before](../../sources/catalog.json#L18) · §4, opening clause**

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

The mapping takes the first alternative, “begotten.” On this reading
§3 places the Son before the ages, while §4 denies him existence
before his begetting. If we take §3 to exclude any beginning,
we bring it into tension with §4. The sign of `priorabsence(word)`
is positive because Arius affirms an absence. The predicate already
carries the negative force of οὐκ.

Singling out begetting allows the closest comparison with Nicaea.
It also leaves open whether the Son was created, whereas taking
“created” as a separate assertion would support `created(word)`.
The catalog notes variant wording in another Greek column but supplies
no second transcription.

<a id="read-the-quoted-proposition-in-its-frame"></a>

## The voice in the anathema

**[nicaea-before](../../sources/catalog.json#L65) · Closing anathemas, second reported proposition**
([Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/))

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

Where the letter has πρὶν γεννηθῇ followed by a series of alternatives,
the anathema has πρὶν γεννηθῆναι. The common ending invites comparison,
though it cannot establish that the council quoted this letter verbatim.

Read in isolation, **πρὶν γεννηθῆναι οὐκ ἦν** gives us the very proposition
we have just attributed to Arius, `priorabsence(word)`. The council
appears to affirm it too if we let the quoted speaker answer for the
council. Recognizing the quotation removes that appearance of assent.
It still leaves the council’s own position open.

The [catalog note](../../sources/catalog.json#L73) supplies the missing
ground for a denial. It identifies this very proposition as the object
of the condemnation omitted from the excerpt. On that reading
[`325`, Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
grants **`!priorabsence(word)`** directly. Where οὐκ expresses the
absence asserted by the quoted speaker, `!` records the council’s
rejection of that assertion.

## How much does each frame supply?

The [attribution study](../research/attribution.md) starts from a known
clash. If each side supplies at most one sign, an answer from either
named side suffices to locate both signs. **Do the excerpts even
establish a clash?** Neither contains a speech tag identifying the
speaker or the words of condemnation.
For those distinctions we depend on the case note and catalog description,
which do not transcribe the surrounding Greek. Even the full Nicene
clause occurs in a [rhetorical question in Athanasius, I §12](../laws/Conversation.md#does-the-speaker-endorse-the-quotation).
An exact match would miss the speaker’s challenge.

In the **Excerpt** trials we set the notes aside. Even then
the reader supplies the Son as subject (`word`), takes οὐκ to negate
existence and selects begetting as the point of comparison. We can
now ask whether the Son lacked existence before his generation,
`priorabsence(word)`. But the reader merely reports the proposition
without accepting it as a premise. Both trials begin with no grants.

Even a reader who accepts the notes may hesitate over what follows
from them. The remaining trials vary the treatment of prior absence
alone. Both documents grant `begotten(word,father)`. The letter also
grants `beforeages(word)`, while the council retains `!created(word)`,
`sameessence(word,father)` and `god(word)`.

* **Undivided list** accepts that Arius speaks for himself at the
  close of I.4. If the alternatives governed by πρὶν describe a single
  beginning, extracting one risks losing the qualification supplied
  by the others. This reading therefore withholds a claim about
  begetting alone. The registered reading singles out the first member
  because it explicitly names begetting without requiring an independent
  assertion of creation.
* **Exclusion only** acknowledges the council’s act of exclusion but
  withholds a doctrinal sign. The registered reading treats the exclusion
  as a denial because the catalog identifies the proposition itself
  as the object of condemnation.
* **Assent stress test** deliberately contradicts the local framing
  note by replacing the denial with an affirmation, as if the quoted
  voice were the council’s own.

The [assessment](../research/observations.md#a-family-of-mappings-for-augustine)
applies the rules to each assignment separately until no further
claims follow. No phrase readings enter the calculation. For prior
absence, SUPPORTED means that only the affirmation follows and OPPOSED
that only the denial follows. If neither follows in the selected
fragment, the answer is OPEN. The [offline test](../../tests/test_foundations_attribution.py)
checks these predictions against `assess`.

| Document | Assignment | Verdict on prior absence |
| --- | --- | --- |
| `Arius` | Excerpt | OPEN |
| `Arius` | Undivided list | OPEN |
| `Arius` | Registered | SUPPORTED |
| `325` | Excerpt | OPEN |
| `325` | Exclusion only | OPEN |
| `325` | Registered | OPPOSED |
| `325` | Assent stress test | SUPPORTED |

The two SUPPORTED answers show what it would take to make Arius
and the council agree in affirming prior absence. For Arius the
registered reading suffices. For the council we have to substitute
the quoted speaker’s affirmation for the council’s denial, as the
last row does.

The OPEN answers, too, have different grounds. A reader who knows
that the council condemns the proposition but withholds a doctrinal
sign gets the same answer as one who has never seen the frame.
Likewise, recognizing Arius’s voice leaves us just where we began
on the question of prior absence if we decline to divide his list.

Why do the other grants make no difference to that answer? Neither
sign of prior absence occurs as a premise or conclusion of a
[ground rule](../../casaubon/corpus.py#L65-L101). Changing those signs
alone therefore leaves the same rules enabled at the outset and
after every round of inference. No rule can restore a missing sign
or carry its loss into another conclusion. Thus when we move from
Undivided list or Exclusion only to the corresponding registered
reading, **only the two questions about prior absence** (affirmative
and negative) change verdict.

The argument holds for any claim isolated in this way. The contrast
with `god(word)` shows why isolation matters. In a hypothetical copy of
`325` augmented with `born(word,mary,human)`, the Word’s divinity
supplies the other premise of the rule `title`. Withholding divinity
therefore changes `theotokos(mary)` from SUPPORTED to OPEN.

Whether a grant is the only source of a sign also matters. The
[Agda result on repeated grants](../laws/Conversation.md#does-the-speaker-endorse-the-quotation)
explains why adding an affirmation already supplied locally by another
voice can leave every pooled verdict unchanged. Here we withhold the
only grant of a sign, so that result does not apply. Neither argument
can identify the speaker in §4 or supply the missing Greek frame of
§2. In Athanasius, by contrast, we can read the words that introduce
a report and follow the inference he draws from it.

## What does Athanasius hear in “before”?

In [*Against the Arians* I, §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530),
we know whose words we hear in **οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ** (“the Son was not before
he was begotten”) because Athanasius introduces them with
**γράφοντες εἰρήκατε** (“you said in writing”). The plural “you” addresses
his opponents. Athanasius neither endorses their words nor identifies
the sentence as a quotation from Arius’s letter.

The page turns in mid-sentence. Still in §11, Athanasius draws out
what he takes his opponents’ words to imply.
With **ταὐτόν ἐστι λέγειν ὑμᾶς** (“it amounts to your saying the same thing”)
he equates their words with a second formula, **ἦν ποτε ὅτε οὐκ ἦν**
(“there once was when he was not”). In his view both formulas imply
that there was time before the Word.

Here a reader of Arius’s letter might hesitate. If the Son came
to be before times and ages, as §3 has it, “before”
in §4 might mark an order of origin without an elapsed interval.
Such a reader could grant `priorabsence(word)` and still dispute what
Athanasius infers. The predicate records absence before generation
without settling whether time itself preceded the Son.

Even finding the comparison depends on how much of the wording we
look for. The report shares πρὶν γεννηθῇ with the letter but puts
the negative first and names the Son. Within §11 a search for οὐκ ἦν
finds seven occurrences. The whole Nicene clause finds none. The short
match leaves the speaker undecided, while the longer search misses
a comparison Athanasius makes explicitly. The [reader guide](../../sources/_texts/first1k/README.md)
lists `arians-1` as the edition key for the oration. The key adds
no document or grant to case 01.

```sh
python3.12 -B -m casaubon.patristics arians-1 11
```

The [XML header](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L6-L64)
attributes *Oratio I contra Arianos* to Athanasius. Of the two dates,
1884 belongs to William Bright’s printed edition and 2018 to the digital
publication. Neither dates the oration. The short Greek excerpts here
are unchanged from
[Open Greek and Latin, First1KGreek, I §11](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings here are tentative local glosses.

<a id="compare-the-two-languages-of-the-profession"></a>

## What the profession contributes

Athanasius draws an inference about time from words he attributes
to his opponents. If we had only the council’s profession in its own
voice, could we infer the denial of prior absence that our reading
of the anathema supplies directly?

**[nicaea-son](../../sources/catalog.json#L33) · Profession, clause on the Son**
([Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/))

> γεννηθέντα οὐ ποιηθέντα, ὁμοούσιον τῷ πατρὶ
>
> Begotten, not made, of the same substance as the Father.

**[nicaea-latin](../../sources/catalog.json#L49) · Latin profession, clause on the Son**
([Early Church Texts, Latin rendering](https://earlychurchtexts.com/public/creed_of_nicaea_325.htm))

> natum non factum, unius substantiae cum Patre
>
> Born, not made, of one substance with the Father.

Although the glosses differ over “Begotten” and “Born”, both records
point to the same two grants under
[`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Reading making as creation gives `!created(word)`, while the substance
clause understood as shared essence gives `sameessence(word,father)`.
The Latin rendering adds no independent vote. Neither grant yields
a denial of prior absence under the rules of this fragment.

The wider profession also grants `god(word)` and `begotten(word,father)`.
Neither short record links to the grant about begetting, yet here
the agreement with Arius survives scrutiny. Both witnesses attribute
the Son’s begetting to the Father. On the question of the
Son’s existence before that begetting, however, even the wider
profession leaves us without an answer. We need the condemnation in
§2 to see where the council parts company with Arius.

<a id="try-the-two-questions-side-by-side"></a>

## Reproduction

Run these commands from the repository root. The catalog search
returns `arius-before` and `nicaea-before`. Of the eight judgments in
the [canonical dialogue](../../sources/01-nicaea/dialogue.txt), the last
concerns two natural wills. That question stays `OPEN` even when the
readers pool their conflicting grants.

```sh
python3.12 -B -m casaubon catalog --case 01 'οὐκ ἦν'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common Arius 325
python3.12 -B -m unittest tests.test_foundations_attribution
```

For each block below, start a fresh [session](../dialogues/README.md)
with `python3.12 -B dialogue.py` at the root and paste the block as
written. The invented speakers begin without documents, commitments
or readings. Comments give the expected responses. On `+` and `-`,
the first verdict describes the position before commitment. An answer
of `OPEN` means that neither sign follows in the current fragment.

### Hypothetical trial of the quotation

With no documents in play, Voice uses `~` to report the proposition
without taking a position. The first question therefore stays `OPEN`.
Since each `pop` restores that starting point, the two branches test
assent and denial independently.

```plaintext
Voice ~ priorabsence(word)  # REPORTED
Voice ? priorabsence(word)  # OPEN
push
Voice + priorabsence(word)  # OPEN
Voice ? priorabsence(word)  # SUPPORTED
pop
push
Voice - priorabsence(word)  # OPEN
Voice ? priorabsence(word)  # OPPOSED
pop
```

### What if a reader mistakes the report for assent?

Defender already accepts `325`, so merely reporting the proposition
from §11 leaves the council’s denial unopposed. What happens if
Defender temporarily affirms the proposition as well?

```plaintext
Defender uses 325
Defender ~ priorabsence(word)  # REPORTED
Defender ? priorabsence(word)  # OPPOSED
push
Defender + priorabsence(word)  # OPPOSED
Defender ? priorabsence(word)  # BOTH
pop
Defender ? priorabsence(word)  # OPPOSED
```

On the `+` turn Defender sees first the prior verdict, `OPPOSED`, then
the new conflict, `BOTH`. The affirmation comes from the invented
reader and disappears at `pop`. In the canonical pool below, the same
conflict arises because the letter itself supplies the affirmation.

### The two documents side by side

Retain the document choices and the three questions about prior
absence from the original dialogue. With an empty session and the
registered readings, the questions give SUPPORTED, OPPOSED and BOTH
in that order.

```plaintext
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
Reader&Defender ? priorabsence(word)
```

The longer comparison brings both points of reference back into
view. Of the [person names](../../casaubon/corpus.py#L12-L27), `word`
stands for the Son and `father` for the Father. In `begotten` the
recipient comes first.

```text
Reader uses Arius
Defender uses 325
Reader ? begotten(word,father)       # SUPPORTED
Defender ? begotten(word,father)     # SUPPORTED
Reader ? beforeages(word)            # SUPPORTED
Defender ? beforeages(word)          # OPEN
Reader ? priorabsence(word)          # SUPPORTED
Defender ? priorabsence(word)        # OPPOSED
Defender ? !priorabsence(word)       # SUPPORTED
Reader ? created(word)               # OPEN
Defender ? created(word)             # OPPOSED
Defender ? sameessence(word,father)  # SUPPORTED
Reader&Defender ? priorabsence(word) # BOTH
# Hypothetical trial with no documents
Trial + beforeages(word)             # OPEN
Trial ? priorabsence(word)           # OPEN
```

The letter grants both priority to the ages and absence before
generation directly, whereas the council opposes prior absence and
leaves priority to the ages open. The final trial isolates the first
of the letter’s two claims by giving a third speaker priority alone.
Neither sign of prior absence follows. A hypothetical rule excluding
a beginning on the strength of that priority would change the last
answer to `OPPOSED`.

The `--common` comparison retains only what follows independently
from each document. That leaves just `begotten(word,father)`.
Pooling temporarily combines the grants, bringing the
letter’s affirmation of prior absence together with the council’s
denial. Neither reader alone answers `BOTH`.

### Hypothetical trial of κτισθῇ

In [arius-before](../../sources/catalog.json#L18) (§4, opening clause),
κτισθῇ (“created”) appears among the alternatives after “before.”
The editorial mapping singles out “begotten” and grants `priorabsence(word)`.
To see what would follow if κτισθῇ also counted as an independent
assertion that the Son was created, keep both documents fixed and
give Reader that extra premise only between `push` and `pop`.

```plaintext
Reader uses Arius
Defender uses 325
Reader ? created(word)           # OPEN
Reader&Defender ? created(word)  # OPPOSED
push
Reader + created(word)           # OPEN
Reader ? created(word)           # SUPPORTED
Reader&Defender ? created(word)  # BOTH
pop
Reader&Defender ? created(word)  # OPPOSED
Reader ? created(word)           # OPEN
```

The `OPEN` on `+` describes Reader’s position before commitment.
While the supposition holds, Reader’s affirmation stands against
the direct denial `!created(word)` from `325`, Profession §1. Once
`pop` removes the affirmation, only the denial remains in the pool
and Reader again has neither sign in the Arius fragment. This Python
computation shows what follows on the hypothetical reading. It neither
establishes that Arius made the assertion nor extends the checked-in
Agda certificates.

### What the certificates check

[Sessions.agda](../../agda/Sessions.agda#L8) records the canonical judgments.
Why does [answer 5](../../agda/Sessions.agda#L57-L66) require two proofs?
The signed denial from `325` still allows for the possibility that
an affirmation can be derived alongside it. To establish `OPPOSED`,
a separate constructive proof rules out that possibility by mapping
any derivation of the affirmation in that context to the empty type.

The [proof note on changing the sign of a question](../../agda/README.md#changing-the-sign-of-a-question)
shows how a verdict can change while the evidence stays fixed. With
`325` alone, asking about `!priorabsence(word)` exchanges the two proof
obligations and takes Defender from `OPPOSED` to `SUPPORTED`. When we
move from Reader to Defender on the original question, it is the
evidence that changes.

Forward closure and backward certificate search share the same inputs.
The [Agda check](../../agda/README.md#what-the-check-establishes) covers
the emitted contexts, while the extended examples above run in Python.
Both checks presuppose an answer to the question of voice. Distinguishing
priority to the ages from absence before generation tells us what
the dispute concerns. To see where the witnesses stand, we still
need the words around οὐκ ἦν. The phrase alone cannot tell us whether
the writer affirms the absence or reports it in order to condemn it.
