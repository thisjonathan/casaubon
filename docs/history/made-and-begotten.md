# Does “he created me” make Wisdom a creature?

Twice in successive chapters of *Against the Arians* II we can read
*κτίσμα εἰμὶ* (“I am a creature”). Neither time will Athanasius allow
Wisdom to say it. Yet he insists that she speaks about herself when
she says *Κύριος ἔκτισέ με* (“the Lord created me”). Even if we can
[identify the speaker](countervoice.md), how much have we learned
about what she claims to be?

## What follows “me”?

In [II §44](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1944-L1981)
Athanasius introduces the words as written in Proverbs. The marginal
note “Prov. viii. 22.” supplies the verse number. An angel, he allows,
could speak as one of the things made. But if the speaker is God’s
Wisdom, through whom all such things were made, counting herself among
them would put the maker on both sides of the distinction. On that
understanding of the speaker, he asks how “he created” could contradict
*ἐγέννησε* (“he begot”).

The first person gives a rival reading real force. If the Lord created
**me**, surely it was I who came into existence. At the end of §44
Athanasius compares two purposes. The quotation gives
*εἰς ἔργα αὐτοῦ* (“for his works”). The version he expressly excludes,
*εἰς τὸ εἶναί με ἔκτισεν* (“he created me so that I might exist”),
makes the speaker’s very existence the purpose. The first purpose alone
hardly rules out the second.

The missing step comes a few lines earlier. Athanasius reads another
proverb, *Ἡ Σοφία ᾠκοδόμησεν ἑαυτῇ οἶκον* (“Wisdom built herself a
house”), as a parallel to “he created.” He identifies the house with
our body and pairs its building with John’s account of the Word
becoming flesh. The builder can tell of acquiring a house without
giving an account of her own origin.

Could we avoid this difficulty by searching for an explicit declaration
of creaturehood instead of the verb? Where §44 has
*οὐχ ὅτι ‘κτίσμα εἰμὶ* (“not that ‘I am a creature’”),
[II §45](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L1984-L1997)
names the Word speaking through Solomon and resumes *οὐκ εἶπε, ‘κτίσμα εἰμὶ*
(“he did not say ‘I am a creature’”). Both matches give us a paraphrase
Athanasius refuses.

His own assertion runs in one direction only. He concedes
*πάντως τὸ κτίσμα κτίζεται* (“a creature is certainly created”).
In the next clause the subject changes to *ἡ δὲ τοῦ ‘ἔκτισεʼ μόνη λέξις*
(“but the expression ‘he created’ alone”), and certainty gives way to
*οὐ πάντως* (“not necessarily”). The verb need not signify essence or
generation. That leaves room for the reading about the body without
proving it.

## Where would a contradiction arise?

Casaubon asks whether the Word is created, `created(word)`. Its
[predicate](../../casaubon/corpus.py#L23-L24) takes a person alone.
There is nowhere to specify “with respect to the body” or to assert
something about the range of a Greek verb. To enter an affirmation
here would settle the disputed passage in favour of the reading
about coming into existence. Even declining that inference supplies
no denial by itself.

An actual denial comes from a separate editorial choice. In the
[Greek profession at Nicaea, nicaea-son](../../sources/catalog.json#L33-L47)
([Urkunde 24, Greek after Dossetti](https://www.fourthcentury.com/urkunde-24/)),
the catalog takes *οὐ ποιηθέντα* (“not made”) to exclude creation.
Hence [`325`, Profession §1](../../sources/01-nicaea/case.json#L8-L13)
grants `!created(word)` directly, alongside `begotten(word,father)`.
Begetting does no work in proving the denial. The
[case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply)
applies here too, since neither sign of creation of the Word occurs
in a [rule](../../casaubon/corpus.py#L63-L101).

Suppose a reader of the profession first reports the disputed claim
and then accepts it. The report leaves the answer `OPPOSED`, the
[certified answer for the council alone](../../agda/Sessions.agda#L68-L76).
After the commitment the answer is `BOTH`. The clash comes from the
reader’s extra premise. The answer about begetting remains `SUPPORTED`
throughout. This hypothetical exchange has no certificate here, and
`arians-2` is an edition key with no grants.

## Reading offline

From the repository root the first two commands open the chapters.
The search returns both passages across the local collection without
reaching its limit. The last command opens a fresh dialogue for the
trial below, with no initial grants or readings.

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
