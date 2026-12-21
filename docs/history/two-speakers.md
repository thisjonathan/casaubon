# What does Eusebius leave to his readers?

Eusebius tells Flacillus that he let Marcellus refute himself. Yet
when he promises to give his opponent’s very words in *Against
Marcellus*, he has already told the reader what an argument he passed
over was meant to prove. How much of that argument can we recover
from the words he does give?

The salutation of the [Letter to Flacillus, 1](../../sources/_texts/first1k/tlg2018.tlg008.1st1K-grc1.xml#L130-L134)
names Eusebius and Flacillus as fellow ministers. Eusebius explains why
so long a work by Marcellus needed so short a reply. In the first two
books, he says, he proceeded *μόνῃ τῇ παραθέσει* (“by quotation alone”),
*δίχα πάσης ἀντιρρήσεως* (“without any rejoinder”). He now adds a
refutation in the three books at hand. Flacillus has a part in the
enterprise too. With *κρίνειας ἂν αὐτὸς ἐντυγχάνων* (“you might judge
for yourself as you read”), Eusebius invites him to assess the work
and make good any deficiencies.

## Where the quotation begins

Who is asking whom to judge in *Against Marcellus*? Eusebius identifies
the writer he is criticizing as *ὁ Μάρκελλος* in his comment at
[1.4.23](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L477-L478).
In the excerpt at [1.4.28](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L492-L493)
the opening *Ἀστερίου γὰρ εἰρηκότος* (“for since Asterius said”)
introduces a third voice. Marcellus reports Asterius’s claim
*πρὸ τῶν αἰώνων γεγενῆσθαι τὸν λόγον* (“that the Word came to be
before the ages”) and appeals against him to the wording of the
proverb. To be founded before the age, he insists, is one thing,
to come to be before the ages another.

That distinction alone would allow Marcellus to accept the conclusion
on other grounds while disputing Asterius’s use of the verse. Yet he
describes the result of Asterius’s reading in striking terms,
*μὴ μόνον αὐτὸν τοῦ πράγματος, ἀλλὰ καὶ τοῦ γράμματος διαμαρτεῖν*
(“that he errs not only in the substance of the matter but also
in the wording”). A dispute confined
to the wording would leave the first charge unexplained. The substance
at issue could still be the sense of the proverb. Even so, the charge
gives us reason to think that Marcellus objects to the teaching
Asterius draws from it.

At [1.4.29](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L495-L496)
Eusebius tells us how far he thinks that objection went. He passes
over what Marcellus added (*προσθεὶς ἕτερα*, “having added other
things”) but gives its purpose, *εἰς ἀνατροπὴν* (“to overturn”)
the claim *πρὸ τῶν αἰώνων γεγενῆσθαι τὸν υἱόν* (“that the Son came to be
before the ages”). The temporal phrase and verb recur exactly. Across
the quotation boundary the grammatical subject of the infinitive has
changed from the Word in the report of Asterius to the Son in
Eusebius’s summary.

Only now does Eusebius promise *ἐπιλέγει αὐτοῖς ῥήμασιν* (“he adds
in these very words”). With *ἀξιῶ* (“I ask”), Marcellus calls on his
readers *πλείονας ἀποδείξεις προσθεῖναι* (“to add more proofs”).
Where Eusebius invited Flacillus to correct his work, Marcellus
asks readers to extend his argument. We can attribute that request
to Marcellus **as quoted by Eusebius**. The charge against Asterius
lends weight to Eusebius’s account of the argument, but the request
never names the proposition to be overturned. We cannot recover the
missing steps or tell whether Marcellus himself made the change of
subject. Even if “without any rejoinder” means forgoing a point-by-point
reply, the introduction has already guided the reader’s judgment.

## What would a denial cost?

The [case 01 mapping](../../sources/01-nicaea/README.md) records
the Son’s existence before the ages in the close of
[Arius’s letter](../../sources/01-nicaea/case.json#L19-L27) as
`beforeages(word)`. Applying that convention here would let us
transfer a claim about the Son to the Word. Yet in
[the dispute over the Son’s subsistence](../studies/11-counterpositions.md#does-marcellus-supply-collapses-premise)
Marcellus can speak of the Word already being in the Father while
leaving open in what sense the Word was then Son. The exchange at
1.4.28–29 gives us no assurance that he would accept the substitution.

Even if we accept the summary as Marcellus’s position and take
both names to refer to the same subject here, the verb still matters.
Someone who denies that the Word **came to be** before the ages
could do so because the Word already **existed**. On that reading
the objection would support an affirmative answer to `beforeages(word)`.

In this hypothetical exchange A starts without documents, commitments
or assigned readings. The first question is `OPEN` because neither
sign follows in that empty context. The minus line supplies the
disputed denial directly, making the answer `OPPOSED`. Whether the
Word was once absent before generation remains `OPEN`. The change
measures what the reader supplied. Neither Greek work contributes a
registered premise. The [order of verdicts](../../agda/README.md#when-can-a-verdict-change)
allows this change as evidence grows. It cannot tell us whether
Marcellus would have granted the premise.

### Offline reading

From the repository root the first four commands reopen the passages.
The fifth starts the dialogue for the lines below.

```sh
python3.12 -B -m casaubon.patristics flacillus 1
python3.12 -B -m casaubon.patristics marcellus 1.4.23
python3.12 -B -m casaubon.patristics marcellus 1.4.28
python3.12 -B -m casaubon.patristics marcellus 1.4.29
python3.12 -B dialogue.py
```

```text
use none
A ? beforeages(word)
A - beforeages(word)
A ? beforeages(word)
A ? priorabsence(word)
```

The reader omits the salutation encoded as a heading and runs the
introduction and quotation together. The XML labels “(Nr. 15)” at
1.4.28 and “(Nr. 79)” at 1.4.29 are editorial numbering. The Greek
excerpts are unchanged from the two local editions of Eusebius of
Caesarea, Erich Klostermann, *Eusebius Werke* 4 (1906), via Open Greek
and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse notes](../../sources/_texts/first1k/README.md#editions-and-reuse)).
The English glosses are my tentative renderings. I consulted only
the local files, without an independent copy of Marcellus’s argument.
