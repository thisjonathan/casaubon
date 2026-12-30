# Constantinople III and Cairo · Whose “one will”?

*υἱὸν δέ, τοῦτ᾿ ἔστι τὴν τοῦ πατρὸς βούλησιν* — “the Son, that is,
the Father’s will”. A reader who cites [Constantine’s letter to
Nicomedia](../history/facsimiles/gelasius-1918-193.jpg) for one personal
will in Christ can point to a singular noun that names the Son himself.
But to ask how many wills the Son **has** is already to change his
place in the sentence. Constantine has told us whose will the Son **is**.

The distinction matters even when we know who acts. In the local
summary of the *Exposition of faith* at Constantinople III, Christ’s
human will follows his divine will. The one person exercises two
natural faculties, the capacities to will that belong to his human
and divine natures. Their agreement might invite us to speak of
“one will”, yet following already distinguishes the two.

Casaubon’s dialogue asks what a reader can establish from the
selected clauses. “One will” is **AMBIGUOUS** until we say what
we count. The council’s two exclude one natural will (**OPPOSED**)
but leave one personal will undecided (**OPEN**). Keeping the
personal question fixed brings out what a second text contributes.
On the local reading of §8, the Cairo agreement of 2014 attributes
one personal will to the acting subject (**SUPPORTED**) while
retaining a will for each nature.

## From a phrase to a count

The temptation to carry a number from one claim to another arises
even when the wording tells us exactly what to count. Consider the
phrase from Chalcedon’s Definition transcribed in the catalog entry
[chalcedon-natures](../../sources/catalog.json#L156-L174),
key `451`, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Its local gloss reads

> Recognized in two natures without confusion, change, division or separation.

In *ἐν δύο φύσεσιν* the numeral counts natures. The editor accordingly
records `count(natures,two)` and takes each of the four adverbs as a
constraint on the union. These five premises, or grants, give us no
count of wills and no distinction between the later senses of “will”
at issue here. Even the wider fragment `451` in the
[Chalcedon study](05-chalcedon.md), which adds one subject and union
among other grants, leaves both `count(naturalwills,two)` and
`count(personalwills,one)` **OPEN**. In this fragment neither claim
can be affirmed or denied on the available premises.

Suppose each nature has a will. Could the two natures share one?
The [proof note on natural faculties](../../agda/README.md#what-forces-two-natural-wills)
shows what would rule that out. If we could tell from a will alone
which nature it belongs to, a shared will would have to give us two
different answers. The wills would therefore have to be distinct.
Even with this extra premise we have counted only natural faculties.
For a personal count it might seem more promising to start with a
passage in which the word “will” itself designates a person.

## Whose will at Nicomedia?

Constantine writes to the church at Nicomedia. Both XML headers
name Athanasius of Alexandria under
*De decretis Nicaenae synodi (Chapters 41 and 42)*, but the [salutations](../history/nicomedia.md)
identify the sender. A reader citing the opening words of this study
as Athanasius’s own confession would need evidence of his assent.

The [Greek XML](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml)
(`decrees-grc` 1.1) runs from “υἱὸν δέ, τοῦτ᾿” straight to
“τὴν τοῦ πατρὸς βούλησιν”. At the right edge of
[page 193, line 1](../history/facsimiles/gelasius-1918-193.jpg)
I read *ἔστι*. With it, *τοῦτ᾿ ἔστι* introduces the phrase on line 2
as an explanation of “Son”. The [Latin translation](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml)
(`decrees-lat` 1.1, Latin line 1) has the same construction in
“filium autem, hoc est voluntatem patris”. We can now read “that is”
in the Greek itself. Restoring the verb leaves *τοῦ πατρὸς* intact.
It is still the Father whose will the phrase names.

Suppose a reader, B, takes “the Son is the Father’s will” to warrant
“the Son has one personal will”. In this hypothetical dialogue the
readers share only the council fragment `681`. Neither the Greek nor
the Latin supplies a premise. B first reports the proposed personal
count (`~`), which leaves it **OPEN**, then accepts it (`+`). B’s
own commitment is the sole reason the personal count becomes
**SUPPORTED**, while one natural will remains **OPPOSED** throughout.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.1
python3.12 -B -m casaubon.patristics decrees-lat 1.1
python3.12 -B dialogue.py <<'END'
use 681
B ~ count(personalwills,one)
B ? count(personalwills,one)
B + count(personalwills,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
END
```

## Does one agent imply one operation?

In 1.1 Constantine calls the Son the Father’s will. By 1.2 the will
itself is the grammatical subject of two verbs of action. If both
verbs describe what one agent does, perhaps we can count one
operation. In the council comparison an operation means a natural
principle of action, the power by which the agent acts.

| Passage | How the Son comes forth | Subject | Coordinated verbs |
| --- | --- | --- | --- |
| [`decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L141-L148) | “ἀμερίστῳ προελεύσει” | “ἡ γὰρ βούλησις” | “πράττει τε καὶ διοικεῖ” |
| [`decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L125-L132) | “individua proeessione” | “Voluntas enim” | “et agit et administrat” |

I read the phrases as “by an undivided coming forth”, “for the will”
and “both acts and governs”. The Latin keeps the same subject for
both verbs across a description of the different kinds of care each
thing needs. The pairing thus survives translation.

On one attractive reading, governing tells us how the will acts.
Diverse as the objects of its care may be, a single subject carries
on one sustained activity. The preceding reference to indivisibility
seems to favour this reading, but “undivided” qualifies the coming
forth. Even if the verbs describe a single undertaking,
we still need a reason to believe that it draws on exactly one natural
principle of action. Counting the verbs would no more settle the matter
than counting their subject.

The [case mapping](../../sources/07-wills/case.json#L8-L21) grants one
subject and two natural operations. A fresh hypothetical trial begins
with only `681` shared and no readings or commitments. On turn 5 B
alone accepts `count(operations,one)`. By asking the same questions
before and after that turn we can follow the effect on operations
and on each count of wills separately. Neither Nicomedia text
supplies any of the grants.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.2
python3.12 -B -m casaubon.patristics decrees-lat 1.2
python3.12 -B dialogue.py <<'OPERATIONS'
use 681
B ? count(operations,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
B + count(operations,one)
B ? count(operations,one)
B ? count(personalwills,one)
B ? count(naturalwills,one)
OPERATIONS
```

B’s affirmation changes the answer for one operation from **OPPOSED**
to **BOTH**, meaning that the reader now has grounds for an affirmation
and its denial. The council’s count of two still rules out one by
`operationsTwoExcludesOne`. Since B’s count of one in turn rules out
two, the conflict extends to both counts of operations.

Neither count of wills changes. One personal will stays **OPEN** in
this fragment, while one natural will remains **OPPOSED** on the
strength of a separate grant of two and the rule
`naturalwillsTwoExcludesOne`. [Agda answer 63](../../agda/Sessions.agda#L835-L846)
checks the original opposition to one operation under `681`. The added
commitment and its consequences belong to the Python trial.

## Whose command does creation receive?

In 1.2 the will acts and governs even as it stays fixed. The
[Greek XML, `decrees-grc` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L146-L148)
leaves us with a dative article followed by a possessive genitive.

```grc
ἡ γὰρ βούλησις ὁμοῦ καὶ τῷ
>αὐτῆς ἐμπέπηγε
```

Across [Greek lines 10–11](../history/facsimiles/gelasius-1918-193.jpg)
I read *τῷ οἰκητηρίῳ αὐτῆς ἐμπέπηγε*. With the noun at the end of
line 10 restored, *τῷ* introduces the dwelling and *αὐτῆς* tells
us whose it is. The will is “fixed in its own dwelling”, as in
[Latin lines 8–9, `decrees-lat` 1.2](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L130-L132),
“in habitaculo suo simul fixa est”.

Since Greek lines 8–9 describe the Son as always in the Father,
a reader might identify the dwelling with the Father. Yet *αὐτῆς*
relates the dwelling to the will without naming the dwelling’s
referent. The analogy needs only the simultaneity expressed by
*ὁμοῦ* and Latin *simul*. Just as a will can govern things beyond
its dwelling while remaining there, the Son can come forth to order
creation while remaining in the Father. What the will has in this
image is a dwelling. We still have no count of faculties in the Son.

Constantine next asks whether anything stands between Father and
Son. His answer, “nothing”, makes it all the more important to see
what passes to creation. In
[`decrees-grc` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L151-L152)
the subject of *παρείληφε* (“has received”) is

```grc
αὕτη γὰρ ἡ τῶν
πραγμάτων συμπλήρωσις
```

I take this to mean “for this fullness of things”.
Creation receives the will’s command, as in
[`decrees-lat` 1.3](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-lat1.xml#L134-L139),
“rerum plenitudo sensu accepit voluntatis praeceptum”.
Compare the two successive breaks in the
[Greek XML](../../sources/_texts/first1k/tlg2035.tlg003.1st1K-grc1.xml#L150-L155).

```grc
παρείληφε τὸ τῆς βουλήσεως πρόσ-
 >ταγμα, οὐχὶ δὲ μερισθεῖσαν ἐκ τῆς τοῦ πατρὸς οὐσίας τὴν
>διέστησεν.
```

Greek lines 14–15 divide *πρόσ- / ταγμα* just as Latin lines 11–12
divide *prae- / ceptum*. Both halves survive in each language,
though the Latin XML joins them. At the next Greek break no amount
of joining will supply the object. Where the XML goes from the
article *τὴν* to the verb, [lines 15–16](../history/facsimiles/gelasius-1918-193.jpg)
read *τὴν βούλησιν διέστησεν*. What creation received was the
command, and what it did **not** separate was the will.

The Latin names the object *voluntatem* in “non autem divisam ex patris substantia voluntatem separavit”.
With the printed *μερισθεῖσαν*, “divided” agrees with the will,
as *divisam* does in Latin. The [apparatus](../history/textual-limits.md)
cites that Latin form and records *μερισθεῖσα*, which could describe
the recipient instead. The object stays the same either way.
Denying the act of separation need not deny division separately.

Whose will issued the command? *τῆς βουλήσεως* qualifies the command,
while *τοῦ πατρὸς* now qualifies substance. Reading the will as the
Son of 1.1 is a contextual inference, favoured by the question about
Father and Son. Even on that reading, the singular identifies the
source of the command without counting the Son’s faculties.

A reader who took the single commanding will to exhaust Christ’s
natural wills would therefore be supplying a premise. This hypothetical
trial isolates its effect with only `681` shared and no initial readings
or commitments.

```sh
python3.12 -B -m casaubon.patristics decrees-grc 1.3
python3.12 -B -m casaubon.patristics decrees-lat 1.3
python3.12 -B dialogue.py <<'NATURAL'
use 681
B ~ count(naturalwills,one)
B ? count(naturalwills,one)
B ? count(personalwills,one)
B + count(naturalwills,one)
B ? count(naturalwills,one)
B ? count(personalwills,one)
NATURAL
```

Reporting one natural will leaves it **OPPOSED**. When B accepts it
on turn 5, the dialogue prints two conflicts. One natural will becomes
**BOTH** because B now affirms what the council’s count of two excludes
by `naturalwillsTwoExcludesOne`. The exclusion works in reverse as well.
Although B retains the council’s direct grant of two from `681`,
`naturalwillsOneExcludesTwo` derives its denial from B’s commitment
to one. Hence `count(naturalwills,two)` is also **BOTH**.

The personal question remains **OPEN** throughout. To see why this
trial differs from the one at 1.1, omit the `B +` line in each.
Both sessions now end alike, with one personal will **OPEN** and
one natural will **OPPOSED**. At 1.1 B supplied an answer where the
council fragment gave none. Here B contradicted an answer it already
gave. The difference turns on which claim B accepted, and neither
trial gives us independent evidence for that claim. For that we need
to see what the documents in the dialogue actually contribute.

### Editions for the Nicomedia passages

The [reader guide](../../sources/_texts/first1k/README.md) identifies
Loeschke and Heinemann’s *Gelasius Kirchengeschichte* (1918). The XML
publication statements date to 2016. Neither date belongs to the address.
The [manifest](../../sources/_texts/first1k/editions.json) supplies the revision
for these short excerpts from Open Greek and Latin’s First1KGreek
[Greek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-grc1.xml)
and [Latin](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml)
texts, 1.1–1.3, p. 193, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The two Greek snippets in 1.1 omit the intervening line break and `>`
marker. The table extracts separate phrases without intervening text.
The Greek blocks retain line breaks and display `&gt;` as `>`.
The command excerpt in 1.3 omits the XML line tag. The Latin dwelling
excerpt joins two lines with a space. Spelling is unchanged, including Latin
*proeessione*. The print reads *processione*.
I compared the Greek and the separately numbered Latin below it
on the [local page image](../history/facsimiles/gelasius-1918-193.jpg)
([scan credit](https://archive.org/download/gelasiuskircheng28gelauoft/page/193.jpg)).
The print quotations join lines and omit quotation marks at the
left margin. The Nicomedia glosses are my own. The XML and its printed source
give us one edition. I have not collated the manuscripts.

## What each document contributes

At Nicomedia we could ask whose will or whose command the Greek
wording described. For the two documents in case 07 the catalog
contains neither a transcription nor a gloss of the relevant passages.
Here our evidence consists of the
[local summaries](../../sources/07-wills/README.md#L5-L14)
and their [editorial mapping](../../sources/07-wills/case.json).
“One will” and “two wills” are English
[dialogue phrases](../../casaubon/dialogue.py#L39-L57).
I have not consulted the editions identified by the external links.

**`681` · [Constantinople III (680–681)](https://www.papalencyclicals.net/councils/ecum06.htm).**
In the local account of the *Exposition of faith*, just after the summary
of the five synods (earlier councils), the human will follows the
divine. To read agreement as identity of natural will would contradict
the explicit count of two. Because *follows* distinguishes the
human will from the divine, the council can affirm agreement and
deny opposition without surrendering that count.

The tables record the editor’s reading as signed grants, premises
that either affirm a claim or deny it.
The mark `!` signals a denial, so `!opposition` says the wills do
not conflict.

| Local locator | Relevant direct signed grants |
| --- | --- |
| [Exposition, following the five synods](../../sources/07-wills/case.json#L8-L15) | `count(subjects,one)`, `count(natures,two)`, `union` |
| [Exposition, natural volitions and action](../../sources/07-wills/case.json#L16-L21) | `count(naturalwills,two)`, `count(operations,two)`, `concord`, `!opposition` |

**`2014` · [Anglican–Oriental Orthodox Agreed Statement on Christology, Cairo revision, §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5).**
The local summary of §8 assigns each nature its own will and energy,
its power to act. When the summary speaks of one personal will, it
attributes that will to the acting subject, the person who exercises
those powers.

| Local locator | Direct signed grants |
| --- | --- |
| [§§4–5, union and distinction](../../sources/07-wills/case.json#L28-L33) | `union`, `!fusion`, `!separated`, `!divided` |
| [§8, natural faculties and personal will](../../sources/07-wills/case.json#L34-L39) | `count(subjects,one)`, `count(naturalwills,two)`, `count(operations,two)`, `count(personalwills,one)` |

The parallel between the passages on action is close. Each grants
two natural wills and two operations, and both documents grant one
subject. If the number of subjects fixed the number of personal wills,
the first passage of `681` would already settle the question. Cairo
would merely repeat the result. But the
[exact count rule](../../casaubon/corpus.py#L94-L101) excludes other
numbers only for the same thing counted. No rule carries a count from
subjects to wills. What distinguishes §8 is the direct attribution of
one personal will.

### What can the editor leave implicit?

Perhaps the council leaves one personal will implicit in much the
same way that a confession of the Word’s human birth might leave
Mary’s title implicit. The [passage following the five synods](../../sources/07-wills/case.json#L8-L15)
offers a way to test that analogy. Alongside the counts selected
above, the editor credits the Word with a human mind and divinity
and calls Mary *Theotokos*, Mother of God. Could a reader recover
the title if the editor omitted it?

The [least basis argument](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable)
asks which claims have no way of following from the full set of
conclusions by a final rule. Each such claim must be granted directly.
All ten grants of `681` meet that test. In particular, the editor’s
[rule for the title](../../casaubon/corpus.py#L68-L78) requires both
that the Word is God and that Mary bore him in his humanity. The
second attribution is missing even after we draw every inference.
Withholding the title therefore costs the council fragment a conclusion.

How often does another witness lose a point of agreement with the
council as a result? The [calculation](../../tests/test_warrant_warrant_681.py)
withdraws one grant at a time and counts each of the other 21 witnesses
once if the comparison changes. In the first count we let each witness
draw its own conclusions, including denials, and keep those reached by
both. In the second we draw conclusions only from grants they share.

| Council record | Grant withheld | Witnesses losing a shared conclusion | Witnesses losing a conclusion from shared grants |
| --- | --- | ---: | ---: |
| Registered | `god(word)` | 7 | 7 |
| Registered | `theotokos(mary)` | 5 | 3 |
| Hypothetical human birth | `theotokos(mary)` | 0 | 1 |

The Word’s divinity gives the unique maximum by either measure.
All seven witnesses that affirm it grant it directly. Mary’s title
shows why the counts can differ. Of the five witnesses that affirm
it, only `1994`, `553` and `Gregory101` grant it directly. In the
mappings of [Cyril’s second letter at Ephesus (`431`)](../../sources/04-ephesus/case.json#L8-L15)
and [Chalcedon (`451`)](../../sources/05-chalcedon/case.json#L11-L25),
the child Mary bore in his humanity is identified with the Word.
Together with his divinity this yields the title. Neither witness
shared that argument with `681` even before the omission. The
[indexed excerpt from Cyril](../../sources/catalog.json#L96-L108)
only denies that the Word’s divinity began from Mary. The positive
argument depends on the wider mapping.

Suppose the earlier confession itself attributes human birth from
Mary to the Word. Add just this **hypothetical** premise,
`born(word,mary,human)`, to both versions of `681`. Now omitting
the title preserves every conclusion, yet the discrepancy reverses.
The [declaration of 1994](../../sources/04-ephesus/case.json) and
[Constantinople II](../../sources/06-one-nature/case.json) share both
premises needed to recover it. [Gregory’s Letter 101](../../sources/12-gregory/case.json)
shares the title but supplies neither premise in this selection.
Gregory alone loses a common proof. As in the
[comparison with Cyril’s account of suffering](../research/theory.md#when-is-a-particular-comparison-safe),
an inference available to one witness can disappear when we restrict
ourselves to what both grant.

To adopt the wider reading we would need wording that identifies
the Word as the one born of Mary according to his humanity. Even
that reading would leave the personal count **OPEN**. For the title
we could specify a missing premise for an existing rule. To infer
one personal will from one subject we would need to justify the
rule itself.

### What would we miss if we omitted the personal will from §8?

A reader interested only in Cairo’s agreements with other witnesses
could omit the very claim that answers B’s question. Keep the single
acting subject in §8 but withhold the attribution of one personal
will. Cairo alone now leaves one personal will **OPEN** while still
affirming two natural wills and ruling out one. Yet every comparison
with the other 21 fragments stays intact. None of them supplies the
personal count or either of the denials it yields.

The [withdrawal test](../../tests/test_warrant_warrant_2014.py)
gives a different result for the subject of that same clause.
Five witnesses (`431`, `451`, `553`, `681` and `1994`) agree with
Cairo on one subject. Each comparison loses three signs when we
omit that count from Cairo, since we also lose the grounds for denying
two and three subjects. That makes 15 losses across five comparisons.
Withholding union changes 6 comparisons but costs only 8 shared signs.
The same five witnesses and Vincent of Lérins all grant union, but
only `451` and `553` also share the denials of fusion and division
needed for the editor’s further inference to
[`united`](../../casaubon/corpus.py#L74-L75). Union reaches the most
witnesses. Counting each lost affirmation or denial separately gives
first place to one subject.

The entire advantage of union turns on *uniendo se homini*, “uniting
himself to humanity”, in the [local excerpt](../../sources/catalog.json#L286-L300)
from [Vincent’s *Commonitorium* XIV](https://thelatinlibrary.com/vicentius.html)
(`Vincent14`, analogy of soul and flesh). The verb gives good grounds
for saying that the Word unites himself to humanity. A reader might
still hesitate to identify that act with the union confessed in
Cairo §§4–5 without seeing how the two passages describe the resulting
relation. On the registered reading, omitting union from Cairo leaves
only the denial of confusion in common with Vincent. If we withhold
the comparison on union from Vincent’s side throughout, retaining
*non confundendo*, union and one subject tie at five witnesses each.
Neither reading changes Cairo’s answer about personal will.

Why do the two ways of comparing witnesses agree here when they
diverged over Mary’s title? None of Cairo’s eight grants occurs as
the conclusion of a rule, so none can be recovered after withdrawal.
For agreement we need a further fact. If we draw our premises from
the 46 signs granted directly anywhere in the collection, each of
Cairo’s 17 conclusions has just one minimal set of premises. By the
[least support argument](../research/common-ground.md#why-do-all-the-denials-survive),
any two records that establish such a conclusion must share those
premises. Even if we retain only part of Cairo, every conclusion
reached independently on both sides can therefore be proved from
their common grants. A reader looking for two such agreements in
the council may still have to cite two different passages.

### How much of the *Exposition* must we cite?

Cairo §8 brings the acting subject and the two natural wills into
one passage. Where could a reader point in the *Exposition* for
the same two counts? The passage on natural volitions gives the
second. For the first we have to turn back to the passage following
the five synods. A reader who takes the subject of the earlier
confession to govern the later account of willing has good reason
to cite the two together. To credit the later passage alone with
both counts we would need to see how its wording identifies the
one who wills. The local summary does not settle that question.

Does any single proof require us to read across that break?
Under the [registered rules](../../casaubon/corpus.py) the earlier passage yields ten
affirmations and denials and the later eight, with none in common.
Together they yield precisely those eighteen. Even a second route
to an old conclusion could have required both passages, but each
conclusion has just one minimal set of premises, a single grant.
We can always give one citation **per answer**. We cannot keep
that citation fixed across the counts of subjects and natural wills.

The distinction changes the [three-way comparison with Chalcedon](../research/agreement-topology.md#what-survives-every-exact-presentation).
Keep Cairo intact. Its §§4–5 and [Chalcedon’s final confession](../../sources/catalog.json#L156-L173)
reject division, while §8 and the later passage of the *Exposition*
count two natural wills. To close the circuit we need the earlier
passage instead. Like Chalcedon it counts two natures, which rules
out exactly one. Treating the council as one witness lets the reader
return to the starting point by a different agreement.

For each side the [calculation](../../tests/test_warrant_scope_681.py)
requires a proof from premises the two witnesses share. If any side
is missing, the circuit is **absent**. A complete
circuit is a **boundary** if triangles of shared proofs can fill it,
and **nonzero** if no collection of them can. The last two columns
count independent unfilled loops across the whole collection, with
23 witnesses when we split the council and 22 when we reunite it.

| Questions | Earlier passage | Later passage | Whole council | Loops before | Loops after |
| --- | --- | --- | --- | --- | --- |
| Three questions | absent | absent | nonzero | 0 | 1 |
| Add one subject | boundary | absent | boundary | 0 | 0 |

The two absences in the first row have opposite causes. The earlier
passage lacks the side to Cairo and the later lacks the side to
Chalcedon. This is an instance of the [merger theorem](../research/agreement-topology.md#which-loops-survive-a-merger).
Think of the proofs as points and join two when a witness supplies
both. Chalcedon connects the argument from two natures to the denial
of division, and Cairo connects that denial to the count of wills.
No single witness yet connects the ends of this path. Combining the
two passages adds exactly that connection, creating one loop.

Now keep the council whole and separate the Cairo passages. On the
editor’s reading, §8 alone supplies both will counts, two natural and
one personal. Indeed, for every conclusion from Cairo, each minimal
set of premises fits within a single passage. The difficulty comes
when we ask for one citation to sustain two agreements. With
Chalcedon’s [full confession](../../sources/05-chalcedon/case.json#L11-L25),
§§4–5 reject division and §8 counts one subject. Neither passage
supplies both agreements with Chalcedon.

The [same test](../../tests/test_warrant_scope_2014.py) explains why,
on the original three questions, the loop survives only when both
documents are whole. At Cairo we must move from the denial of division
in §§4–5 to the two natural wills in §8 to reach the council. At the
council we must move from those wills back to the two natures to
return to Chalcedon. Allowing each witness its own proof of an answer
leaves both breaks in the route exactly where they were.

A reader might object that an editor’s division of the *Exposition*
has no force within a continuous profession of faith. If the earlier
confession governs the later clauses, which part of it does the work?
In two hypothetical readings we let the later passage draw on one
earlier count at a time, leaving the earlier passage intact. We compare
the later passage with §8 alone for one subject and two natural wills,
then with Cairo as a whole and Chalcedon for the original circuit.

| Earlier count available in the later passage | Both counts with §8? | Circuit through the later passage | Loops among 23 witnesses |
| --- | --- | --- | --- |
| `count(subjects,one)` | yes | absent | 0 |
| `count(natures,two)` | no | nonzero | 1 |

Even if the later clauses unmistakably identified the one who wills,
that identification would supply no argument against a single nature.
Conversely, an appeal to the two natures would give the later passage
the very argument it needs to reach Chalcedon, while leaving us to
look elsewhere for the single subject. The two trials come apart
because the circuit tests the number of natures where the comparison
with §8 tests the number of subjects. To decide between these readings
we would need the transition into the clauses on willing. Does it refer
back to the person confessed, to the distinction of natures, or to both?
The local mapping records the counts separately and preserves no wording
of that transition.

We can also leave the passages as mapped and change the questions.
Once we ask about one subject as well, the earlier passage already
shares that answer with §8 and the [wider Chalcedonian confession](../../sources/05-chalcedon/case.json#L11-L25).
That single grant fills the triangle even before the merger. The
later passage still lacks a side to Chalcedon. Thus the choice of
citation matters even when both loop counts are zero. And the point
of agreement that fills the triangle concerns **who acts**. It leaves
us free to ask what each witness means by “one will”.

## Must the unit change between witnesses?

If we read “one will” as a claim about natural faculties throughout,
both witnesses reject it. If we read it as a claim about the person
throughout, the council fragment leaves the matter open and Cairo
affirms it. To get a rejection followed by an affirmation we have
to change what we count between documents.

The proof [OneWill.certified](../../agda/Separation.agda#L81-L115)
in the `OneWill` module of `Separation.agda` (lines 161–194) gives
the four separate answers for “one will”. The
[comparison of signs](../research/translation-loss.md#which-pairs-disappear)
also gives the answers for “two wills”. Each document contributes
all its own grants and no others, with no reader commitments. The
choice facing the editor is which answers to put side by side.

A **linked** comparison asks the same question of both documents.
An **independent** comparison lets the wording of each document
guide the choice of sense there. In either comparison we keep that
sense fixed within a document as we change the numeral from one
to two.

| 681 sense | Cairo sense | Admitted by | One in 681 | One in Cairo | Two in 681 | Two in Cairo |
| --- | --- | --- | --- | --- | --- | --- |
| natural | natural | Both | OPPOSED | OPPOSED | SUPPORTED | SUPPORTED |
| natural | personal | Independent only | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |
| personal | natural | Independent only | OPEN | OPPOSED | OPEN | SUPPORTED |
| personal | personal | Both | OPEN | SUPPORTED | OPEN | OPPOSED |

Look first at the second and fourth rows. Cairo gives exactly the
same answers in both, rejecting “two” and affirming “one” on the
personal reading. Only the second row sets that affirmation beside
the council’s support for two natural wills. The qualifiers in the
local accounts invite just this pairing, but it would be a mistake
to infer a disagreement. Cairo alone supports both counts.

The fourth row shows what the pairing obscures. When we ask about
the acting subject throughout, the council fragment neither affirms
nor denies the very claim that §8 affirms. The third row begins
with the same silence but passes over Cairo’s answer by turning
back to natural faculties.

### When can separate answers be combined?

For the apparent reversal to survive a linked comparison, some
reading would have to yield both replies. The set of readings on
which the council rejects the claim is {natural}, while the set on
which Cairo affirms it is {personal}. We can choose a member of
each set independently, but the sets have no member in common.

The same argument works for any list of questions under a shared
vocabulary. For each document we collect the senses that yield the
requested answers. Independent choices work exactly when each set
has a member, an instance of
[Independent.combine and project](../../agda/Observations.agda#L67-L79)
with the local condition “yields these answers”. A linked choice
works exactly when the sets intersect. Any sense in the intersection
works for every document, and any sense that works for every document
belongs to the intersection. The argument applies equally to the
[local ties](../research/observations.md#when-do-local-ties-combine)
in the observations guide.

We can lose sight of this difference even with all the evidence
before us. If we record only whether an affirmation follows for
“one will”, the council gives the same **no** for opposition and
silence. Both policies then yield just (no, no) and (no, yes).
Adding “two wills” restores the distinction even if we still record
only affirmations. The council affirms two only on the natural reading,
while Cairo’s affirmation of one already identifies the personal
reading. Together the observations recover both choices, hence all
four independent rows and just two linked rows.

### Would unity of agency suffice?

A reader might object that the council has already answered the
personal question in the fourth row. If one subject acts and the two
wills agree, why hesitate to count one personal will? Yet agreement
tells us how the two wills relate. We still need a premise that
fixes the personal count, and neither of the earlier passages
supplies it. Constantine’s singular designates
the Son as the Father’s will without saying how many he possesses,
while the numeral in *ἐν δύο φύσεσιν* counts natures.

The [offline test](../../tests/test_foundations_faculties.py) uses
[`assess`](../../casaubon/observations.py) to compare four ways of
assigning premises. **Council** and **Cairo** retain all the grants
the editor recorded for each document. In **Unity** a reader adds
just `count(personalwills,one)` to Council as a hypothetical
commitment. The personal answer becomes **SUPPORTED**, as in Cairo.

The more telling test runs in reverse. In **Withheld** we take away
only the personal count from Cairo. If naming the single subject
sufficed, we could recover the count from what remains. Instead the
answer becomes **OPEN**. All four versions still give **OPPOSED** for
one natural will. The test changes the premises without adding any
rule connecting the number of persons to the number of wills.

What would settle the point in the *Exposition* is wording that
counts the personal will of the single agent explicitly, beyond saying
that the human will follows the divine. For §8 the question is whether
“one” qualifies the will itself or only its bearer. The local summary
expressly favours the former. Withholding the count shows how much
depends on that reading, but we have no local transcription against
which to check the syntax of either passage. A proof about compatible
choices cannot decide which wording a witness used.

## Can refinement connect the two counts?

There is a subtler way to argue from two to one. We might count the
faculties separately because one is human and one divine, then group
them together because the same person exercises both. To see what
this would establish, we need to distinguish grouping the same things
differently from changing the things we count.

A finer way of grouping things **refines** a coarser one if anything
grouped together by the finer criterion stays together under the
coarser. For two counts of the same things **at one respect**, that
is, with the aspect under consideration held fixed,
[Relative.Refinement.injective](../../agda/Counting.agda)
shows why there can be no more coarse groups than fine ones.
Choose a representative of each coarse group, or class, and record
the fine class it belongs to. Two representatives in the same fine
class would already belong to the same coarse class. We thus have
an injection from coarse indices to fine ones, a map that sends
distinct classes to distinct classes.

Even the stronger comparison between powers of willing and acting in
[FacultyMap.factor and unique](../../agda/Independence.agda) starts
with something shared. Each nature picks out both a will and an
activity. Can we go directly from the will to the corresponding
activity? Exactly when any natures that share a will also share an
activity. Otherwise the same input would require two different
outputs. When the map exists, the pairings by nature fix all its
values.

Neither theorem tells us how to pair natural faculties with personal
wills. To use refinement here we would first have to explain what
connects the two ways of counting.

### Where does the common domain come from?

Suppose an editor proposes links between the bearers eligible for
two counts. Each count has a finite frame specifying what we count,
which bearers qualify, whom the claim concerns and in what respect.
Each link picks out a pair of classes, one in each frame. We want
those pairs to specify a surjection, a function that assigns each
source class one target class and reaches every target class.
For **exactly these pairs** to form its graph, two conditions are
necessary and sufficient.

1. **Every class on each side occurs in a link.**
2. **Links from the same source class end in the same target class.**

The common domain for refinement is now the **set of links**. We
can group the same links by the class of their source or by the
class of their target. Since (1) leaves no class unrepresented, the
groups on either reckoning correspond one to one with the original
classes on that side. By (2) each source group lies in a single
target group. This containment is precisely refinement on the links.

Sending each source group to the target group containing it gives
the unique function indicated by the pairs. Every target group
contains a link, so the function is onto and the target count cannot
exceed the source count. Conversely, the graph of a surjection covers
both sides and, being the graph of a function, satisfies (2). The
reduction to refinement is a prose argument. The Agda injection
applies once we have presented the two counts on links.

Linking each bearer to itself on a single domain recovers ordinary
refinement. Pairing the will and activity assigned to each nature
recovers the [activity question](../../agda/README.md#do-two-activities-require-two-wills).
There the model supplies sections, choices of a nature for each
will and each activity, so every class occurs. But a link for one
member of a class can hide the absence of a link for another.
A claim about **each nature** needs evidence for each bearer.

### What would the links mean in §8?

In this hypothetical [counting model](../research/theory.md#what-does-the-numeral-count),
the divine and human natures each index one faculty slot. We can keep
the slots distinct (`fine`) or group them together (`merged`). For
`agent` we begin instead with the acting subject, who indexes one
personal will by stipulation. The terms name the indices without
identifying a faculty with a nature or a will with a person.

```python
from casaubon.counting import Count, CountFrame
from casaubon.terms import Term

d, h, w = map(Term, ("divine", "human", "word"))
natural = CountFrame(Term("naturalwills"), w, "natural faculty", {d, h})
personal = CountFrame(Term("personalwills"), w, "acting subject", {w})
fine = Count(natural, [{d}, {h}])
merged = Count(natural, [{d, h}])
agent = Count(personal, [{w}])
assert fine.certifies([d, h]) and agent.certifies([w])
assert fine.refines(merged) and not merged.refines(fine)
```

Both `merged` and `agent` give us one. In `merged` we have counted
the two faculty slots as one natural will, in conflict with both
witnesses. In `agent` we have changed the bearer, so the personal
count can stand beside the two natural wills in `fine`. But the
two counts now belong to different frames, which is why
`fine.refines(agent)` raises `ValueError`. Even changing just the
respect or just the eligible set breaks frame equality.

Suppose the Word (the Son) exercises both faculties and every exercise by that
agent is referred to the same personal will. The links `(d, w)` and
`(h, w)` then send two classes onto one. The reverse links give one
input two distinct outputs, so no function respecting both can recover
the nature from the agent. Removing `(h, w)` exposes a subtler loss.
The remaining link covers the one class in `merged` but leaves the
human class in `fine` unrepresented. In either case an abstract
function to a singleton still exists. Its existence cannot establish
the missing human attribution.

The [local account of §8](../../sources/07-wills/README.md) warrants
a change of respect when it qualifies the will as personal and a
change of eligible bearers when it turns from each nature to the
single acting subject. A reader could accept both attributions
independently. To warrant the links as well, a passage would have
to ascribe the exercise of **both** faculties to that subject and
explain why identity of agent suffices for identity of personal will.

That last step matters for the *Exposition*. The human will’s
following the divine describes agreement, and two source classes
could still map onto two distinct targets, one apiece. To infer
one personal will for `681` from the links, we would need to show
that both faculties lead to the same personal class and that this
class exhausts the personal count. For the council the registered
answer remains **OPEN**, whereas Cairo supplies a count of one directly.

The [offline controls](../../tests/test_structure_counts.py) check the
pairs of classes and the closure of each document, the full set of
claims and denials that follow from its premises. The proposed
links constrain an editorial reading and add no signed grants or rules.

```sh
python3.12 -B -m unittest -v tests.test_structure_counts
```

## Replay the two readings

The dialogue separates two changes that the second row of the
comparison table made together. A and B deliberately share all
the grants of `681` while choosing their own readings.
This lets us vary the question while holding the evidence fixed.
Then B keeps the personal reading and adds `2014`. We can now see
the effect of new evidence on the very same question.

| Reader and evidence | Typed question | Result |
| --- | --- | --- |
| A before choosing | No typed question yet | **AMBIGUOUS** is a diagnostic. |
| A with `681` | `count(naturalwills,one)` | **OPPOSED**. Two natural wills yield the inferred denial `!count(naturalwills,one)`. |
| B with `681` | `count(personalwills,one)` | **OPEN**. Neither sign follows in this fragment. |
| B with `681` and `2014` | `count(personalwills,one)` | **SUPPORTED** directly by §8. B kept the same reading. |

Of the first two replies to A, only the second gives a reason to
deny a claim. Before A chooses a reading, the dialogue cannot even
tell which claim to test. B’s **OPEN** differs from both replies.
The personal question is precise, but the council fragment provides
no answer either way. That is why B can accept §8 without withdrawing
anything the two readers accepted together.

The intervening exchanges in
[lines 6–9](../../sources/07-wills/dialogue.txt#L6-L9) show why even
two answers of **OPPOSED** can call for different explanations.
A’s “two wills” means `count(naturalwills,two)` and gets support.
One operation is ruled out by a separate count of two. When A asks
instead about `opposition`, the question is whether the wills conflict.
The denial comes directly from `!opposition`, and `concord` has its
own positive grant.

### Reproduction

From the repository root, the first two queries check the wider
Chalcedon reading outside the dialogue. The catalog search returns no
excerpts. The remaining commands replay the [original dialogue](../../sources/07-wills/dialogue.txt#L2-L17),
compare the documents independently and check the table and rival reading.

```sh
python3.12 -B -m casaubon source 451 'count(naturalwills,two)'
python3.12 -B -m casaubon source 451 'count(personalwills,one)'
python3.12 -B -m casaubon catalog --case 07
python3.12 -B -m casaubon run 07
python3.12 -B dialogue.py --common 681 2014
python3.12 -B -m unittest -v tests.test_foundations_faculties
```

For the shorter replay, start `python3.12 -B dialogue.py` with no
documents, commitments or readings. Paste all three groups together.
The first retains original lines 2–5, 10–11 and 13–17. The last two
are hypothetical tests. Comments give expected replies.

```text
use 681
A ? one will                     # AMBIGUOUS
A read will natural
A ? one will                     # OPPOSED
B read will personal
B ? one will                     # OPEN
B uses 2014
B ? one will                     # SUPPORTED
B ? count(naturalwills,two)      # SUPPORTED
A&B ? count(personalwills,one)   # SUPPORTED
A&B ? count(naturalwills,two)    # SUPPORTED

A ? count(personalwills,one)     # OPEN
B ? two wills                    # OPPOSED

use none
B ? one will                     # SUPPORTED
B ? two wills                    # OPPOSED
B ? count(naturalwills,two)      # SUPPORTED
B ? count(naturalwills,one)      # OPPOSED
```

**Who can use Cairo?** The readers pool their premises for each
`A&B` question. The joint proof can draw on B’s §8, but the pool
lasts only for that turn. A alone still gets **OPEN** on the explicit
personal question. The [intersection of separate closures](../dialogues/README.md#choosing-the-documents)
asks what each document can establish on its own. Only signed
conclusions common to both survive, among them two natural wills.
One personal will drops out.

**Cairo alone.** The combined replay displays only `681` for two
natural wills because the [interpreter](../../casaubon/dialogue.py#L110-L131)
keeps one proof per sign. Removing the shared documents with `use none`
reveals the other warrant. B retains `2014` and the personal reading,
so B’s “two wills” asks `count(personalwills,two)`. Cairo’s one personal
will supplies a reason to deny two. When B asks explicitly about natural wills,
Cairo supports two and rules out one. Both positive counts are thus
available from Cairo alone.

## What the certificates cover

The difference between A’s **OPPOSED** and B’s **OPEN** rests on
two kinds of proof. In [answer 61](../../agda/Sessions.agda#L806-L821),
`proof-3` derives the signed denial of one natural will from the
count of two. A separate proof, `absent-1`, shows that any derivation
of the affirmation from these premises would lead to an impossibility.
In Agda this means mapping such a derivation to the empty type, a
type with no inhabitants. This is constructive negation of derivability.
For B’s **OPEN** in [answer 66](../../agda/Sessions.agda#L868-L885)
we need two such absence proofs, one for the affirmation and one for
the denial of the personal claim.

[Answer 67](../../agda/Sessions.agda#L887-L907) uses Cairo’s direct grant
of one personal will. The separate [cairo proof](../../agda/Conversation.agda#L70-L79) pairs
both positive counts from `2014` alone. The dialogue works forward
from the premises to all their consequences (the closure), while
the certificate search works backwards from a claim to its grounds.
Both use the same grants and rules. The
[Agda checks](../../agda/README.md#what-the-check-establishes) verify
each proof in its emitted context, the premises the software supplied
for that answer. The additional dialogue trials run in Python.

Return to the human will that follows the divine. Their agreement
is compatible with their distinction, and the council’s explicit
count of two rules out one natural will. The selected clauses also
tell us who wills. What they leave open is how many personal wills
to attribute to him. Cairo supplies one without disturbing the
natural count. Neither the proofs nor the silence of those clauses
tells us how the council would have answered had the question been
put in Cairo’s terms.
