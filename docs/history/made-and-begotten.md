# Does “he created me” make Wisdom a creature?

Wisdom says *Κύριος ἔκτισέ με* (“the Lord created me”). Surely
she could say in the next breath *κτίσμα εἰμὶ* (“I am a creature”).
Yet twice in successive chapters of *Against the Arians* II,
Athanasius quotes the second sentence only to deny that Wisdom
said it. Even if we can [identify the speaker](countervoice.md)
and agree she speaks about herself, must she be describing her origin?

## What follows “me”?

In [II §44](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1944-L1981)
Athanasius quotes Proverbs (the marginal note gives “Prov. viii. 22.”).
An angel, he allows, could say “he created me” as one of the things
God made. But he takes the speaker to be God’s Wisdom, through whom
God made all things. To speak as the angel could, Wisdom would have
to count herself among her own works. Athanasius therefore asks how
“he created” could contradict *ἐγέννησε* (“he begot”).

Yet if the Lord created **me**, surely it was I who came into
existence. At the end of §44 Athanasius points to the purpose
given in the verse,
*εἰς ἔργα αὐτοῦ* (“for his works”). He expressly excludes
*εἰς τὸ εἶναί με ἔκτισεν* (“he created me so that I might exist”).
The two purposes could coincide. The Lord might have brought Wisdom
into existence precisely to carry out his works.

What else could have come into being? A few lines earlier Athanasius
reads another proverb, *Ἡ Σοφία ᾠκοδόμησεν ἑαυτῇ οἶκον* (“Wisdom
built herself a house”), as a parallel to “he created.” The builder
is there before the house. Athanasius identifies the house with our
human body and pairs its building with John’s account of the Word
becoming flesh. On this reading Wisdom can say “me” because it was
she who took on the body. What came into being was the house.

A search for an explicit declaration of creaturehood brings us
back to the two passages where Athanasius refuses the paraphrase.
Where §44 has
*οὐχ ὅτι ‘κτίσμα εἰμὶ* (“not that ‘I am a creature’”),
[II §45](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1984-L1997)
names the Word speaking through Solomon and resumes *οὐκ εἶπε, ‘κτίσμα εἰμὶ*
(“he did not say ‘I am a creature’”).

Athanasius readily concedes
*πάντως τὸ κτίσμα κτίζεται* (“a creature is certainly created”).
The reader who takes “he created me” to mean “I am a creature”
reverses that inference. In the next clause the subject changes to
*ἡ δὲ τοῦ ‘ἔκτισεʼ μόνη λέξις*
(“but the expression ‘he created’ alone”), and certainty gives way to
*οὐ πάντως* (“not necessarily”). The verb need not tell us what
the Word is by nature or how the Father begot him. That leaves
room for the reading about the body without proving it.

## Where would a contradiction arise?

Casaubon writes `created(word)` for the claim that the Word, God’s
Son, was created. The [predicate](../../casaubon/corpus.py#L23-L24)
takes only a person. It cannot specify “with respect to the body”
or describe the range of a Greek verb. Affirming it on the strength
of “he created me” would settle the question of origin in advance.
Withholding it supplies no denial.

The catalog reads *οὐ ποιηθέντα* (“not made”) in the
[Greek profession at Nicaea, nicaea-son](../../sources/catalog.json#L33-L47)
([Urkunde 24, Greek after Dossetti](https://www.fourthcentury.com/urkunde-24/))
as a direct denial of creation, `!created(word)`. The
[wider profession, `325`, §1](../../sources/01-nicaea/case.json#L8-L13)
separately affirms that the Father begot the Son, `begotten(word,father)`.

A reader who accepts the creed can report `created(word)` without
changing the [council’s certified answer](../../agda/Sessions.agda#L68-L76),
`OPPOSED`. Endorsing the report adds an affirmation alongside the
denial (`BOTH`). Begetting stays `SUPPORTED` because, as in the
[case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply),
no [rule](../../casaubon/corpus.py#L63-L101) uses or yields either
sign of `created(word)`. The clash arises only when the reader
accepts “I am a creature” as the sense of Wisdom’s words.

## Reading offline

From the repository root the first two commands open the chapters.
The edition key `arians-2` supplies no grants. The search returns both
passages across the local collection without reaching its limit.
The last command opens a fresh dialogue with no initial grants or
readings. The hypothetical exchange below has no certificate here.

```sh
python3.12 -B -m casaubon.patristics arians-2 44
python3.12 -B -m casaubon.patristics arians-2 45
python3.12 -B -m casaubon.patristics --concordance 'κτίσμα εἰμὶ' --width 64 --limit 3
python3.12 -B dialogue.py
```

Here `~` reports, `?` asks and `+` shows the prior verdict before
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
editions or an independent biblical text.
