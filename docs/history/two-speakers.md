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
When the excerpt at [1.4.28](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L492-L493)
opens *Ἀστερίου γὰρ εἰρηκότος* (“for since Asterius said”), Asterius
is the man whose claim the quoted writer disputes. That writer
distinguishes being founded before the age from coming to be before
the ages. On his reading, the wording of the proverb supports the
first expression. Asterius has used the second.

At [1.4.29](../../sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml#L495-L496)
Eusebius bridges a gap. With *προσθεὶς ἕτερα* (“having added other
things”) he passes over some of his opponent’s argument. With
*εἰς ἀνατροπὴν* (“to overturn”) he assigns it a purpose. The claim
under attack is *πρὸ τῶν αἰώνων γεγενῆσθαι τὸν υἱόν* (“that the Son came to be
before the ages”). Only then comes *ἐπιλέγει αὐτοῖς ῥήμασιν* (“he adds
in these very words”). The first person we hear, *ἀξιῶ* (“I ask”),
belongs to the writer Eusebius presents as Marcellus. He wants his
readers *πλείονας ἀποδείξεις προσθεῖναι* (“to add more proofs”).
The two writers thus both enlist their readers, though one invites
correction and the other asks for further arguments.

The appeal for proofs makes a larger polemic quite plausible. Perhaps
Eusebius accurately reports its conclusion. But a reader could reject
Asterius’s use of a verse while accepting his conclusion on other
grounds. The appeal never specifies the proposition to be overturned,
and the promise of exact wording points forward across the break.
We can attribute the request to Marcellus **as quoted by Eusebius**.
For the purpose of the intervening argument we depend on Eusebius’s
judgment. Even if “without any rejoinder” means that he forgoes a
point-by-point reply, his choice of introduction does argumentative
work. In [the discussion of the Son’s subsistence](../studies/11-counterpositions.md#does-marcellus-supply-collapses-premise)
the decisive comment comes after the excerpt.

## What would a denial cost?

Even granting Eusebius his summary leaves a difficulty. In
[case 01](../../sources/01-nicaea/README.md), `beforeages(word)` asks
whether the Word **existed** before the ages. Someone who denied that
the Son **came to be** then might hold that he already existed.
Counting the introduction as Marcellus’s denial of existence would
therefore require two decisions, one about the speaker and one about
the verb.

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
introduction and quotation together. In the XML the label “(Nr. 79)”
inside the quotation at 1.4.29 is editorial numbering. The Greek
excerpts are unchanged from the two local editions of Eusebius of
Caesarea, Erich Klostermann, *Eusebius Werke* 4 (1906), via Open Greek
and Latin’s [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse notes](../../sources/_texts/first1k/README.md#editions-and-reuse)).
The English glosses are my tentative renderings. I consulted only
the local files, without an independent copy of Marcellus’s argument.
