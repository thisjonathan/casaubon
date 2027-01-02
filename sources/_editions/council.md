# Who suffered in the flesh?

*Constantinople II (553) · Parallel edition alongside v1*

Anathema 3 speaks of “the sufferings which he voluntarily underwent in the
flesh.” Why would a reader have to turn to Anathema 10 to establish that the
Word suffered? The [registered reading](../06-one-nature/case.json) of document
`553` takes Anathemas 2–3 to identify the subject and leaves the event to be
inferred elsewhere.

Yet in asking *who* suffered, the council may already take the event for
granted. Its use of Mary’s title gives us a way to examine that possibility.
There we can compare a passage in which the council assumes a claim with
another in which it defends the very same claim.

## Passage index

| Local extract | Locator in the cited edition | Registered group |
| --- | --- | --- |
| [E07](passages.json#L56-L64) | [Anathema 2, second birth](https://www.papalencyclicals.net/councils/ecum05.htm) | [Anathemas 2–3](../06-one-nature/case.json#L12-L15) |
| [E08](passages.json#L65-L73) | [Anathema 3, common subject of miracles and sufferings](https://www.papalencyclicals.net/councils/ecum05.htm) | [Anathemas 2–3](../06-one-nature/case.json#L12-L15) |
| [E09](passages.json#L74-L82) | [Anathema 4, union with human flesh](https://www.papalencyclicals.net/councils/ecum05.htm) | [Anathemas 4–5](../06-one-nature/case.json#L16-L21) |
| [E10](passages.json#L83-L91) | [Anathema 6, grounds of the title](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14) | [Anathema 6](../06-one-nature/case.json#L22-L24) |
| [E11](passages.json#L92-L100) | [Anathema 10, crucifixion](https://www.newadvent.org/fathers/3812.htm) | [Anathema 10](../06-one-nature/case.json#L31-L34) |

E07 and E08 share one group, so its two premises cannot by themselves
tell us which words warrant each. I distinguish the extracts from the
[editors’ paraphrases of their context](README.md). The English comes from
Papal Encyclicals for E07–E09 and New Advent for E11, the Greek from
the Azbyka collection for E10. I have not consulted the linked editions
or full canons. Readers 1 and 2 were separate model calls shown the
extracts without context. Their agreement tells us nothing about human
consensus.

## Calling Mary Mother of God

In **E07**, “Mary, mother of God and ever-virgin,” reader 1 finds
two descriptions in apposition without a finite verb. Reader 2 hears
a voice taking both titles for granted. I prefer reader 1 on the words alone.
Even a disputed formula could be quoted intact. Once the note places
Mary at the second birth, reader 2 better explains why her titles
accompany her name without argument. I would count this as a use of “mother of
God,” leaving the speaker’s endorsement provisional until we see the
governing sentence. V1 gives 2–3 the Word’s human birth from Mary
(`born(word,mary,human)`) and the identity of the child with the Word
(`sameperson(child,word)`). Neither title is a premise there.

In **E10** the title itself comes into question. Reader 1
identifies Θεοτόκον as the predicate of αὐτήν, “her.” Reader 2
translates it “God-bearer.” Both hear ὁμολογεῖ, “he confesses,”
but neither can identify the confessor or the woman from the extract.
A report of someone else’s confession would fit. The note instead
places the confession inside a refusal which the canon condemns.
What it requires is that Mary be confessed as God-bearer because the
very Word begotten of the Father was born of her. That reason favours
taking κυρίως καί κατά ἀλήθειαν, “properly and in truth,” with the
fitness of the title over the manner of confessing it. The excerpt alone
leaves the attachment undecided.

V1 accordingly grants `theotokos(mary)` directly at 6. Condemning a
refusal supplies evidence of what the council requires of others.
Treating that requirement as its own commitment is an editorial
judgment. The refusal belongs to the person censured. It gives us
neither a denial by the council nor a proof by double negation.

## What belongs to the one subject?

In **E08**, reader 1 attaches “which he voluntarily underwent” to
“sufferings” and rightly distinguishes willingness from seeking pain.
Reader 2 better captures the force of “the sufferings.” The event
is already in view when the relative clause describes how he bore it.
A quotation disputing his willingness remains possible without the
governing clause. Since the note locates the dispute in dividing the
worker of miracles from the sufferer, I favour one agent who willingly
suffers in his humanity. Identifying “he” with the Word depends on
the wider identification in 2–3. The pronoun supplies no name, and
v1 records no separate premise for willingness or suffering there.

The unity of the agent leaves a further question about his humanity.
In **E09**, reader 1 finds two coordinated adjectives modifying one
noun in “a rational and intellectual soul.” Reader 2 adds the decisive
caution that naming such a soul leaves its existence unsettled.
Even a denial could contain the phrase. Given the note’s dispute
about union with human flesh, I read the adjectives as specifying
what the Word assumed. They describe the soul’s powers without saying
how union occurs, the point under dispute. The governing clause could
still place them inside the rejected account. If “intellectual”
attributes a capacity to understand, and the Word assumes the soul
with that capacity, he has a human mind. That is the interpretation
behind `mind(word)` at 4–5. Withhold it and the question remains
OPEN within this fragment. No rule derives a mind from union alone.

## Why turn to the cross?

In **E11**, reader 1 attaches “in the flesh” to “was crucified,”
while reader 2 distinguishes that background event from the main
assertion that “our Lord Jesus Christ … is true God.” I accept both
because the relative clause qualifies the person of whom divinity
is predicated. Even “our” could belong to a quoted speaker. As in
6, the note identifies the target as refusal to confess this content,
which favours council endorsement over a quotation for rebuttal.

The excerpt names Jesus Christ. To call him the Word I must first
identify him with the child of 2–3. I favour that reading because
it lets the same person bear the human predicates of birth and
crucifixion alongside the divine title, consistent with 3’s refusal
to divide the subject. V1 builds that identification into both premises at 10,
`crucified(word,human)` and `god(word)`. “In the flesh” limits the
respect in which he suffered. It leaves suffering in the divine nature
undecided.

The [rules](../../casaubon/corpus.py#L68-L77) now explain the apparent
detour. Only `cross` yields `suffered(word,human)` here, since the
alternative `passion` needs a premise that the child suffered.
Counting E08 as direct evidence that the Word suffered would leave
every conclusion of the whole document intact. **Set aside 10** and
the difference appears. V1 now leaves the Word’s suffering OPEN,
while the direct reading of 3 still supports it.

Mary’s title survives either way at 6. Withhold just the title at 6
instead and `title` recovers it from the human birth in 2–3 and
divinity in 10. This is the [distinction between grounds and
consequences](../../docs/research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
in miniature. Recovering the title cannot recover the council’s
[reason for defending it](../../docs/research/catalog-sufficiency.md#when-can-a-reader-leave-out-the-explicit-title).
