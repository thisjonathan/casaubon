# Nicaea I and Arius · Before what?

Search for **οὐκ ἦν** from the repository root.

```sh
python3.12 -B -m casaubon catalog --case 01 'οὐκ ἦν'
```

Two passages end with the same words. Arius gives his own account in one.
The council reports a position it condemns in the other. To decide what to
ask, first identify what **before** refers to, then ask who accepts the claim.

The transcriptions and English glosses below come from the [local catalog](../../sources/catalog.json).
The glosses and mappings are editorial. The edition links identify the catalog's
sources. No external edition or variant was consulted for this guide.

## Read the letter in two steps

For `Arius`, the [case mapping](../../sources/01-nicaea/case.json#L19-L28)
uses *Church History* I.4, close of letter. The [case notes](../../sources/01-nicaea/README.md)
distinguish this passage from the earlier report of an opponent's teaching.
Both excerpts are from the letter to Eusebius of Nicomedia, [Urkunde 1,
Theodoret column](https://www.fourthcentury.com/urkunde-1/) (GCS 44, pp. 25–26).

**[arius-ages](../../sources/catalog.json#L3) · §3, Arius states his own position**

> ὑπέστη πρὸ χρόνων καὶ πρὸ αἰώνων
>
> He came to be before times and before ages.

Ask `beforeages(word)`. The Son exists before the ages. A reader might take
this priority to exclude any beginning. The model leaves the kind of priority
undecided. Now change the point of reference from the ages to generation.

**[arius-before](../../sources/catalog.json#L18) · §4, opening clause**

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

Ask `priorabsence(word)`. The proposition itself says that the Son was absent
before generation, so accepting it takes a **positive** sign. The mapping
selects the first alternative. Treating “created” as a separate assertion
would also support `created(word)`, which stays open here. The catalog flags
variant wording in another Greek column. It supplies no second transcription here.

## Compare the two languages of the profession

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

Compare “Begotten” with “Born.” Despite the difference in gloss, both records
point to the same two grants under [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13).
Reading making as creation gives `!created(word)`. Reading the substance
clause as shared essence gives `sameessence(word,father)`. The Latin rendering
adds no independent vote. The wider profession also grants `god(word)` and
`begotten(word,father)`. The latter is shared with the letter. Neither short
catalog record lists it among its two links.

## Read the quoted proposition in its frame

**[nicaea-before](../../sources/catalog.json#L65) · Closing anathemas, second reported proposition**
([Urkunde 24, Greek text after Dossetti](https://www.fourthcentury.com/urkunde-24/))

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

Taken as the council's own assertion, the isolated words would give the same
sign as Arius §4. The catalog note supplies the missing frame of condemnation.
[`325`, Closing anathemas §2](../../sources/01-nicaea/case.json#L14-L16)
therefore grants **`!priorabsence(word)`** directly. No inference from shared
essence or from the denial of making is needed.

## Try the two questions side by side

Run `python3.12 -B dialogue.py` from the root and paste this block into a fresh
[session](../dialogues/README.md). The readers are invented. Start with no
shared documents, commitments or readings. The formulas use the [person names](../../casaubon/corpus.py#L12-L27)
`word` for the Son and `father` for the Father, with the recipient first in
`begotten`. Comments give expected verdicts.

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

- **Separate readings.** The letter supplies both claims directly. The council
  opposes prior absence while leaving existence before the ages open. `OPEN`
  means neither sign follows from this fragment and its rules.
- **Agreement and conflict.** `python3.12 -B dialogue.py --common Arius 325`
  intersects separate closures and returns only `begotten(word,father)`.
  The pooled question temporarily combines grants and finds both signs of
  prior absence. Neither reader alone gives that answer.
- **Test the stronger reading.** The first trial verdict checks the empty
  context before `+` adds the assumption. The second shows that priority alone
  yields neither sign of prior absence. If priority entailed a denial of
  prior absence, the second answer would be `OPPOSED`.

The [canonical dialogue](../../sources/01-nicaea/dialogue.txt) has eight judgments.
[Sessions.agda](../../agda/Sessions.agda#L8) records their certificates.
For example, [answer 5](../../agda/Sessions.agda#L57-L66) needs both a derivation
of the signed denial and a separate constructive proof that any derivation of
the affirmation in that context leads to the empty type. The [Agda check](../../agda/README.md#what-the-check-establishes)
covers emitted contexts. The extended dialogue above runs in Python. Neither
check settles the historical interpretation.
