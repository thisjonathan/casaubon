# From “Spirit of the Lord” to “Lord”

Why does Gregory of Nazianzus say “Lord” twice in four words?
In his [list of names in *Oration 31* §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2703-L2707),
*πνεῦμα κυρίου* (Spirit of the Lord) follows Spirit of God and Spirit
of Christ. We could go on collecting names of those to whom the Spirit
belongs. With *αὐτὸ κύριος* (itself Lord), Gregory turns the title back
on the Spirit. The neuter pronoun picks up the Spirit, while “Lord”
has moved from the genitive into the nominative. The person we have
been identifying by relation to another now bears the title.

Perhaps the two expressions stand together simply because Gregory
found them together. The [edition’s footnote](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2721-L2724)
refers both to 2 Corinthians 3.17. That reference belongs to the
apparatus. A common source could explain the proximity of the titles.
Whether Gregory means the second to carry an argument depends on
the question he brings to his collection.

At the [opening of §29](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2639-L2650)
Gregory claims scriptural warrant for *ἡ τοῦ πνεύματος θεότης* (the divinity
of the Spirit). He asks first what great things God can do that the
Spirit cannot, then what God is called that the Spirit is not. The
exception for unbegottenness and begetting preserves what belongs
distinctively to Father and Son. So the force of “itself Lord” depends
on a discrimination among names. Gregory can give the Spirit a divine
title without making the Spirit the Father.

The question about power gets its answer further down the same list.
After [*ἁγιάζον, οὐχ ἁγιαζόμενον*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2711-L2714)
(sanctifying, not being sanctified), Gregory describes the Spirit as
[*ἐνεργοῦν ὅσα θεός*](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2782-L2786)
(doing all that God does). The first contrast gives the Spirit the
active part in making holy. The second expression tells us whose
activity supplies the measure. Read together, the answers about title
and agency make a positive case for divinity. The explicit denial in
the first contrast concerns receiving sanctification. Nowhere in these
phrases does Gregory expressly deny that the Spirit is a creature, as
he does in [his argument from procession in §8](../studies/03-constantinople.md).
Neither the genitive nor its replacement here counts
[principles of procession](../studies/13-procession.md).

## What would an editor record?

An editor collecting attestations of “Lord” alone might reasonably
withhold an answer to “Does the speaker call the Spirit God?”
I would record an affirmation, `god(spirit)`, on the strength of the
announced subject and the comparison of works. This is a trial reading
of the argument as a whole. Casaubon has [no predicate](../../casaubon/corpus.py)
for bearing the title Lord or for sanctifying another.

Starting without documents or commitments, the first reading leaves
`god(spirit)` open. Granting my reading supports it, yet
`created(spirit)` remains `OPEN`. The [mapping of the synodal letter
of 382](../../sources/03-constantinople/case.json#L21-L31) gives us the
converse test. Its editors grant `!created(spirit)` directly, opposing
createdness while leaving `god(spirit)` open. The same fact explains
both outcomes. No [rule](../../casaubon/corpus.py#L62-L105) concludes
either sign of either claim, so each answer depends entirely on what
an editor or speaker grants directly. An open answer marks the
limits of the selected premises and says nothing against Gregory’s case.

## Reading and checking offline

The Greek excerpts are unchanged from Arthur James Mason’s 1899 edition
as transcribed in Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
[local edition and reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse)).
English renderings are my tentative glosses. I consulted the local XML,
without checking the printed pages, manuscripts or the biblical text
behind the note.

The reader key `oration-31` supplies no registered grant. In the separate
trial below, `+` reports the answer before recording A’s commitment.
The two letter queries use only `382`.

```sh
python3.12 -B -m casaubon.patristics oration-31 29
python3.12 -B dialogue.py <<'EOF'
A ? god(spirit)
A + god(spirit)
A ? god(spirit)
A ? created(spirit)
EOF
python3.12 -B -m casaubon source 382 'created(spirit)'
python3.12 -B -m casaubon source 382 'god(spirit)'
```
