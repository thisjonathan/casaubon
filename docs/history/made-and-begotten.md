# Does “he created me” make Wisdom a creature?

At the end of *Against the Arians* II §44, Athanasius tells us
what Wisdom did **not** say before he repeats her words. She did
not say *κτίσμα εἰμὶ* (“I am a creature”). She said
*Κύριος ἔκτισέ με* (“the Lord created me”). We can agree with
Athanasius about the wording and still wonder whether “I am a creature”
gives the sense of what Wisdom said.

## What follows “me”?

In [II §44](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1944-L1981)
Athanasius quotes Proverbs (the marginal note gives “Prov. viii. 22.”)
and asks us to [identify the speaker](countervoice.md). An angel,
he allows, could say “he created me” as one of the things God made.
But he takes the speaker to be God’s Wisdom, through whom God made
all things. To speak as the angel could, Wisdom would have to count
herself among her own works. What sense can Athanasius give the
same words in Wisdom’s mouth?

At the opening of [II §45](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1984-L1997)
Athanasius identifies the speaker as the Word, God’s Son, speaking
through Solomon. Where §44 has
*οὐχ ὅτι ‘κτίσμα εἰμὶ* (“not that ‘I am a creature’”),
§45 resumes *οὐκ εἶπε, ‘κτίσμα εἰμὶ*
(“he did not say ‘I am a creature’”).

What can we infer from the words Wisdom did use? Athanasius grants that
*πάντως τὸ κτίσμα κτίζεται* (“a creature is certainly created”).
If we knew that Wisdom was a creature, we could infer that she
was created. To infer from her words alone that she is a creature,
we would need the converse. Anyone who can truly say “he created me”
would have to be a creature by nature.

In the next clause the subject changes from the creature to
*ἡ δὲ τοῦ ‘ἔκτισεʼ μόνη λέξις*
(“but the expression ‘he created’ alone”), and certainty gives way to
*οὐ πάντως* (“not necessarily”). The verb need not tell us what
the Word is by nature or how the Father begot him. For Athanasius
it can mean that something else came into being in connection with
the Word. We can now see why Athanasius asks in §44 how
“he created” could contradict *ἐγέννησε* (“he begot”).

If the verb alone leaves room for doubt, can we tell what came
into being from the rest of the verse? In §44 Athanasius points
to the purpose that Wisdom gives,
*εἰς ἔργα αὐτοῦ* (“for his works”). He expressly excludes
*εἰς τὸ εἶναί με ἔκτισεν* (“he created me so that I might exist”).
Yet a reader might object that if the Lord created **me**, surely
it was I who came into existence. The two purposes could coincide.
The Lord might have brought Wisdom into existence precisely to
carry out his works.

Athanasius finds his alternative a few lines earlier in §44. He
reads another proverb, *Ἡ Σοφία ᾠκοδόμησεν ἑαυτῇ οἶκον* (“Wisdom
built herself a house”), as a parallel to “he created.” Here Wisdom
is the builder, already there when the house comes into being.
Athanasius identifies the house with our human body and pairs its
building with John’s account of the Word becoming flesh. If the two
proverbs describe the same event, “me” still refers to Wisdom,
since she herself took on the body. What came into being was the
house. The verb alone leaves room for this reading without giving
us the parallel on which it depends.

## Where would a contradiction arise?

Would a reader who accepts the creed of Nicaea have to reject
Wisdom’s words? The catalog reads *οὐ ποιηθέντα* (“not made”) in the
[Greek profession at Nicaea, nicaea-son](../../sources/catalog.json#L33-L47)
([Urkunde 24, Greek after Dossetti](https://www.fourthcentury.com/urkunde-24/))
as a direct denial that the Word was created, `!created(word)`.

The corresponding affirmation in Casaubon, `created(word)`, says
that the Word himself was created. The [predicate](../../casaubon/corpus.py#L23-L24)
takes only a person. It cannot specify “with respect to the body”
or describe the range of a Greek verb. A reader who takes the verse
to describe Wisdom’s own origin can affirm `created(word)`. Following
the parallel with the house gives us reason to withhold that claim
but supplies no denial.

If we accept the creed, we can report `created(word)` without
changing the [council’s certified answer](../../agda/Sessions.agda#L68-L76),
`OPPOSED`. If we go on to endorse “I am a creature” as the sense of
Wisdom’s words, we add an affirmation alongside the denial (`BOTH`).

Does that clash extend to begetting? The
[wider profession, `325`, §1](../../sources/01-nicaea/case.json#L8-L13)
separately affirms that the Father begot the Son, `begotten(word,father)`.
That claim stays `SUPPORTED` because, as in the
[case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply),
no [rule](../../casaubon/corpus.py#L63-L101) uses or yields either
sign of `created(word)`.

## Reading offline

From the repository root, the first two commands open the chapters.
The edition key `arians-2` supplies no grants. The search for
*κτίσμα εἰμὶ* across the local collection returns both passages
without reaching its limit.
The last command opens a fresh dialogue with no initial grants or
readings. The hypothetical exchange below has no certificate here.

```sh
python3.12 -B -m casaubon.patristics arians-2 44
python3.12 -B -m casaubon.patristics arians-2 45
python3.12 -B -m casaubon.patristics --concordance 'κτίσμα εἰμὶ' --width 64 --limit 3
python3.12 -B dialogue.py
```

Here `~` reports, `?` asks, and `+` shows the prior verdict before
adding the claim.

```text
R uses 325
R ~ created(word)
R ? created(word)
R + created(word)
R ? created(word)
```

The excerpts follow William Bright (1884), II §§44–45,
[Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
Wording is unchanged, with line breaks joined and surrounding punctuation
omitted. The reader omits the marginal notes. English renderings are my
tentative local glosses. I consulted the local XML and catalog only
for the Greek, without checking the printed pages, manuscripts, external
editions, or an independent biblical text.
