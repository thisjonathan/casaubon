# Nicaea I and Arius · Before what?

Whose assertion is **οὐκ ἦν**, “he was not”? The two excerpts let us
compare what is said about existence before begetting. Neither excerpt
identifies the voice that endorses it. The contrast between affirmation
and rejection depends on how we read the close of the letter and the
frame of the anathema.

The [local catalog](../../sources/catalog.json) supplies the transcriptions,
English glosses and reading notes. The glosses and mappings are editorial.
Edition links record provenance. No external edition or variant was consulted.

<a id="read-the-letter-in-two-steps"></a>

## Two points of reference in the letter

For `Arius`, the [case mapping](../../sources/01-nicaea/case.json#L19-L28)
uses *Church History* I.4, close of letter. The [case notes](../../sources/01-nicaea/README.md)
distinguish Arius’s own account here from his earlier report of an opponent’s
teaching. Both excerpts come from the letter to Eusebius of Nicomedia,
[Urkunde 1, Theodoret column](https://www.fourthcentury.com/urkunde-1/)
(GCS 44, pp. 25–26).

**[arius-ages](../../sources/catalog.json#L3) · §3, Arius states his own position**

> ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων
>
> He came to be before times and before ages.

A reader might take priority to the ages to exclude any beginning.
Yet “came to be” in the gloss allows a beginning before the ages.
The grant `beforeages(word)` leaves the kind of priority undecided.
In §4 the point of reference shifts to the Son’s own generation.

**[arius-before](../../sources/catalog.json#L18) · §4, opening clause**

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

The mapping takes the first alternative, “begotten.” On this reading
Arius affirms an absence, so `priorabsence(word)` takes a positive sign.
The negative force of οὐκ is already in the predicate. Reading §3 as
excluding any beginning would put it in tension with §4.

Treating “created” as a separate assertion would also support
`created(word)`, which stays open here. The catalog flags variant
wording in another Greek column but supplies no second transcription.

<a id="read-the-quoted-proposition-in-its-frame"></a>

## The voice in the anathema

**[nicaea-before](../../sources/catalog.json#L65) · Closing anathemas, second reported proposition**
([Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/))

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

The Nicene excerpt has πρὶν γεννηθῆναι where the letter has πρὶν γεννηθῇ
and a series of alternatives. The common ending supports a comparison
of claims. It cannot establish that the council quoted this letter verbatim.

In isolation, **πρὶν γεννηθῆναι οὐκ ἦν** gives the quoted position,
`priorabsence(word)`. Attributing it to the council would make the two
witnesses agree. Treating it simply as a report would leave the council’s
position open on this evidence alone. The [catalog note](../../sources/catalog.json#L73)
identifies what the excerpt omits. The council condemns the proposition
it quotes. On that evidence [`325`, Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
grants **`!priorabsence(word)`** directly.

## How much does each frame supply?

The [attribution study](../research/attribution.md) starts with a known
clash. If each side supplies at most one sign, one named answer then
locates both signs. Here we start a step earlier. **Do the excerpts
even establish a clash?** Neither contains a speech tag identifying
the speaker or the words of condemnation. The local evidence for those
boundaries comes from the case note and catalog description. Neither
record transcribes the surrounding Greek frame. Even the full Nicene
clause occurs in a [rhetorical question in Athanasius, I §12](../laws/Conversation.md#does-the-speaker-endorse-the-quotation).
An exact match there would still miss the speaker’s challenge.

In the **Excerpt** trials a reader supplies the Son as the subject
(`word`), takes οὐκ to negate existence and selects begetting as the
point of comparison. This gives a question, `priorabsence(word)`.
The reader reports the content without assigning either sign to a
witness. These trials start empty. The other rows retain all grants
outside the disputed pair of signs. Both documents grant
`begotten(word,father)`. The letter also has `beforeages(word)`, and the council retains
`!created(word)`, `sameessence(word,father)` and `god(word)`.

* **Undivided list** accepts that Arius speaks for himself at the close
  of I.4. An editor might still hesitate to extract a claim about
  begetting alone from the whole series governed by πρὶν. If these
  are alternative descriptions of a single beginning, extracting one
  risks losing the qualification supplied by the others. The registered
  reading singles out the first member because it explicitly names
  begetting. It needs no independent assertion of creation.
* **Exclusion only** accepts the catalog’s identification of a condemned
  quotation. A cautious editor could record the exclusion as an act
  of the council while withholding a doctrinal sign. The registered
  reading goes further because the note identifies this very proposition
  as the object of condemnation. It represents rejection by a denial.
  The οὐκ inside the quotation does no work in choosing that sign.
* **Assent stress test** replaces the denial with affirmation, treating
  the quoted voice as the council’s own. This contradicts the local
  framing note. It tests the cost of losing the quotation boundary.

The [assessment](../research/observations.md#a-family-of-mappings-for-augustine)
closes each named assignment separately with no phrase readings.
The [offline test](../../tests/test_foundations_attribution.py) checks
these predictions against `assess`.

| Document | Assignment | Verdict on prior absence |
| --- | --- | --- |
| `Arius` | Excerpt | OPEN |
| `Arius` | Undivided list | OPEN |
| `Arius` | Registered | SUPPORTED |
| `325` | Excerpt | OPEN |
| `325` | Exclusion only | OPEN |
| `325` | Registered | OPPOSED |
| `325` | Assent stress test | SUPPORTED |

An OPEN answer cannot tell whether the reader missed the frame or
recognized it and withheld a grant. Comparing each cautious reading
with its registered counterpart, **only the two questions about prior
absence** (affirmative and negative) change verdict. Neither sign
occurs as a premise or conclusion of a [ground rule](../../casaubon/corpus.py#L65-L101).
Consequently changing just those grants leaves exactly the same rules
enabled initially and after each round of closure. No rule restores a
missing sign. This argument applies to any claim isolated in this way.
It fails for `god(word)`. In a hypothetical copy of `325` augmented with
`born(word,mary,human)`, withholding divinity changes `theotokos(mary)`
from SUPPORTED to OPEN through the loss of a premise of `title`.

The [Agda result on repeated grants](../laws/Conversation.md#does-the-speaker-endorse-the-quotation)
explains why adding an affirmation already supplied locally by another
voice can leave every pooled verdict unchanged. Withholding the only
grant of a sign here falls outside that hypothesis. Neither result
identifies who spoke in §4 or supplies the missing Greek frame of §2.

## What does Athanasius hear in “before”?

In [*Against the Arians* I, §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L508-L530),
whose words are **οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ** (“the Son was not before
he was begotten”)? Just before them Athanasius writes **γράφοντες εἰρήκατε**
(“you said in writing”). The plural “you” addresses his opponents.
He attributes the words to them without endorsing them or identifying
this sentence as a quotation from Arius’s letter.

The page turns in mid-sentence. Still in §11, **ταὐτόν ἐστι λέγειν ὑμᾶς**
(“it amounts to your saying the same thing”) introduces a second formula,
**ἦν ποτε ὅτε οὐκ ἦν** (“there once was when he was not”). Athanasius
argues that both formulas imply time before the Word. Yet if the Son
came to be before times and ages, as Arius says in §3, a reader might
take “before” in §4 to mark an order of origin without an elapsed interval.
That reading can still grant `priorabsence(word)`. The predicate records
absence before generation but cannot decide whether time preceded the Son.

The report shares πρὶν γεννηθῇ with the letter, puts the negative first
and names the Son. Within §11 a search for οὐκ ἦν finds seven occurrences.
The whole Nicene clause finds none. A short match leaves the speaker
undecided, while the longer search misses a comparison Athanasius makes
explicitly. The [reader guide](../../sources/_texts/first1k/README.md)
lists `arians-1` as an edition key. It adds no document or grant to case 01.

```sh
python3.12 -B -m casaubon.patristics arians-1 11
```

The [XML header](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L6-L64)
attributes *Oratio I contra Arianos* to Athanasius. William Bright’s
printed edition dates to 1884 and the digital publication to 2018.
Neither dates the oration. The short Greek excerpts here are unchanged
from [Open Greek and Latin, First1KGreek, I §11](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml#L508-L530)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The English renderings here are tentative local glosses.

<a id="compare-the-two-languages-of-the-profession"></a>

## What the profession contributes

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

“Begotten” and “Born” differ in the glosses. Both records link the same
two grants under [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Reading making as creation gives `!created(word)`. Reading the substance
clause as shared essence gives `sameessence(word,father)`. The Latin rendering
adds no independent vote. Neither grant yields the denial of prior absence
by any rule in this fragment.

The wider profession also grants `god(word)` and `begotten(word,father)`.
Neither short record links the latter, yet it is precisely where the
letter and the council agree. Both attribute begetting to the Father.
They divide over what can be said of the Son before he was begotten.

<a id="try-the-two-questions-side-by-side"></a>

## Reproduction

From the repository root, the search returns `arius-before` and
`nicaea-before`. The [canonical dialogue](../../sources/01-nicaea/dialogue.txt)
has eight judgments. Its final question about two natural wills stays
`OPEN` even after pooling the conflicting grants.

```sh
python3.12 -B -m casaubon catalog --case 01 'οὐκ ἦν'
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py --common Arius 325
python3.12 -B -m unittest tests.test_foundations_attribution
```

For each block below, start a fresh [session](../dialogues/README.md)
with `python3.12 -B dialogue.py` at the root and paste the block.
The invented speakers begin without documents, commitments or readings.
Comments give expected responses. On `+` and `-` the verdict precedes
the commitment. `OPEN` means neither sign follows in the current fragment.

### Hypothetical trial of the quotation

With no documents, `~` reports the proposition. The two branches then
test assent and denial separately. Each `pop` restores the context after
the report.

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

This hypothetical reader already accepts `325`. Reporting the proposition
from §11 leaves the council’s denial unopposed. What changes if the reader
also affirms it?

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

The `+` turn first gives the prior verdict `OPPOSED`, then reports the
new conflict, `BOTH`. Only the invented reader supplies the affirmation.
It disappears at `pop`. In the canonical pool below the affirmation
comes from the letter itself.

### The two documents side by side

Keeping only the document choices and the three prior absence questions
from the original dialogue gives this reduction. From an empty session
the registered readings give SUPPORTED, OPPOSED and BOTH in order.

```plaintext
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
Reader&Defender ? priorabsence(word)
```

The [person names](../../casaubon/corpus.py#L12-L27) are `word` for the Son
and `father` for the Father, with the recipient first in `begotten`.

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

The letter supplies both claims directly. The council opposes prior
absence while leaving existence before the ages open. In the hypothetical
trial at the end, priority alone yields neither sign of prior absence.
A rule excluding a beginning on that basis would change the last answer
to `OPPOSED`.

The `--common` comparison intersects separate closures and returns only
`begotten(word,father)`. The pooled question temporarily combines grants
and finds both signs of prior absence. Neither reader alone gives that answer.

### Hypothetical trial of κτισθῇ

In [arius-before](../../sources/catalog.json#L18) (§4, opening clause),
κτισθῇ (“created”) appears among the alternatives after “before.”
The editorial mapping isolates “begotten” and grants `priorabsence(word)`.
What changes if Reader also takes κτισθῇ as an independent assertion
that the Son was created? Keep both documents fixed and give Reader
that extra premise only between `push` and `pop`.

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

The `OPEN` on `+` describes Reader’s position before committing.
Pooling then brings Reader’s assumption together with the direct denial
`!created(word)` from `325`, Profession §1. After `pop`, only the denial
remains in the pool. Reader again has neither sign in the Arius fragment.
This Python computation tests the consequence of a hypothetical reading.
It neither establishes that Arius made the assertion nor extends the
checked-in Agda certificates.

### What the certificates check

[Sessions.agda](../../agda/Sessions.agda#L8) records the canonical judgments.
For [answer 5](../../agda/Sessions.agda#L57-L66), the signed denial comes
from `325`. A separate constructive proof maps any derivation of the
affirmation in that context to the empty type.

The [proof note on changing the sign of a question](../../agda/README.md#changing-the-sign-of-a-question)
tests a different explanation for the change of verdict. With `325`
fixed, asking about `!priorabsence(word)` exchanges the two obligations.
Defender moves from `OPPOSED` to `SUPPORTED` with exactly the same evidence.
Moving from Reader to Defender on the original question changes the evidence.

Forward closure and backward certificate search share inputs.
The [Agda check](../../agda/README.md#what-the-check-establishes) covers
emitted contexts. The extended examples above run in Python. Neither
check settles the historical interpretation.
