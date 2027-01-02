# What do the four exclusions qualify? · Parallel edition, v1

The Catholic–Assyrian declaration of 1994 expressly excludes confusion and
division. Why, then, does the reference edition leave open whether the union
rules out fusion and division? To see what depends on the editor’s choice of
premises, we can first compare two Greek formulas in which the same four
qualifications appear without the verb they modify.

Each of the three extracts received two readings, for six separate masked
model calls in all. Agreement between these readings cannot establish human
consensus. Only local extracts and editorial accounts were consulted. The index
credits the linked editions.

## Recognizing Christ in two natures

Both Greek extracts lack a speaker, subject and governing verb.
For Chalcedon **E01-1** translates *ἐν δύο φύσεσιν* as “in two natures”.
**E01-2** adds that the formula may take the two for granted. I prefer
the first account of the fragment alone. The numeral is explicit, but
without a governing clause we cannot tell whether the speaker assumes
the count or insists on it. The four adverbs give, in order,
*ἀσυγχύτως* (without confusion), *ἀτρέπτως* (without change),
*ἀδιαιρέτως* (without division) and *ἀχωρίστως* (without separation).
None tells us whether someone is quoting the whole formula to reject it.

The [packet](passages.json#L2-L10) supplies Christ and recognition in
its editorial note. A separate [catalog extract](../catalog.json#L156-L174)
from Early Church Texts continues with *γνωριζόμενον*,
“recognized”. That word supports attaching all four qualifications to
recognition. The [final confession](../05-chalcedon/README.md) identifies
the one Son acknowledged in this way. Together these favor the council’s
own confession over the objection imagined by both calls. The participle
alone could still occur inside a quotation.

At Constantinople III the same opening leads to *ἀσυγχύτως, ἀτρέπτως,
ἀχωρίστως, ἀδιαιρέτως*. Separation now precedes division. **E02-1**
leaves room for a speaker to qualify the formula as well as reject it.
**E02-2** distinguishes assuming two natures within a quotation from
endorsing them outside it. I would keep that distinction even though
the [Exposition’s locator](passages.json#L11-L19) places the words in
the recognition of Christ in two natures and the council’s
[local mapping](../07-wills/case.json#L8-L15) affirms the count.
Those are grounds for preferring an affirmative reading here. They
cannot supply the missing Greek clause. For either council, attribution,
quotation boundaries or a governing negation could reverse that judgment.

Printing both lists in Chalcedon’s order would hide the transposition
without changing the exclusions. A more serious loss of context would
be to identify E02 with the [later recurrence of this vocabulary](README.md)
where willing and acting are at issue. The [later mapping](../07-wills/case.json#L16-L21)
counts two natural wills and two operations, affirms concord and denies
opposition. In the [local account](../07-wills/README.md) the human will
follows the divine.

## When the sentence supplies its own verb

In **E03** the Catholic–Assyrian declaration supplies the whole sentence.

> His divinity and his humanity are united in one person, without confusion or change, without division or separation.

The two pairs follow Chalcedon’s order, but both modify “are united
in one person”.
**E03-1** takes the union as asserted by the voice in the sentence.
**E03-2** also treats the two possessives as taking his divinity and
humanity for granted. I favor the second account of the grammar because
the sentence presents these as already his and tells us how they belong
together. It gives no exact count of natures.

The paragraph opening “Our Lord Jesus Christ is true God” in the
[locator](passages.json#L20-L28) supplies a likely antecedent for “His”.
That opening and the declaration’s own affirmative wording favor a joint
avowal over the reported formula both calls envisage. A preceding
attribution or subsequent repudiation could still show otherwise.

## Passage index and the cost of harmonizing

The two Greek links credit the same collection of conciliar definitions.
For each passage the table shows what the reference editor grants directly
about subjects, natures, union and the four exclusions. The last column
asks what follows from each document separately under the
[rule for `united`](../../casaubon/corpus.py#L74-L75). This narrower test
requires `union` together with denials of fusion and division.

| Packet | Edition and locator | Mapping | Selected direct grants | `united` |
| --- | --- | --- | --- | --- |
| [E01](passages.json#L2-L10) | [Definition, recognition in two natures](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14) | [`451`](../05-chalcedon/case.json) | `count(subjects,one)`, `count(natures,two)`, `union`, `!fusion`, `!changed`, `!divided`, `!separated` | SUPPORTED |
| [E02](passages.json#L11-L19) | [Exposition following the five synods, recognition in two natures](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14) | [`681`](../07-wills/case.json) | `count(subjects,one)`, `count(natures,two)`, `union` | OPEN |
| [E03](passages.json#L20-L28) | [Common Christological Declaration, paragraph beginning Our Lord Jesus Christ is true God](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html) | [`1994`](../04-ephesus/case.json) | `count(subjects,one)`, `union` | OPEN |

The two OPEN answers conceal a difference about counting. Constantinople
shares Chalcedon’s two natures, while the declaration counts only the
person. All three mappings count one subject, yet only Chalcedon
supplies the four denials. As the
[Chalcedon study](../../docs/studies/05-chalcedon.md#how-much-agreement-depends-on-the-count)
shows, no rule concludes any of them. A missing denial (`!`) therefore
cannot be recovered by counting. OPEN means that neither `united` nor
its denial follows here, leaving the historical statements untouched.

One could extend Chalcedon’s four denials to E02 and E03.
That would make both open answers SUPPORTED. Adding just `!fusion`
and `!divided` does as much, while adding only `!changed` and
`!separated` leaves both answers OPEN. I would keep the four glosses
side by side and the extra premises optional. The same answer can
conceal which qualifications we kept and what they originally governed.
