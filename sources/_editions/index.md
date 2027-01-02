# Where does a premise come from? · Parallel edition, v1

At Constantinople in 553 the council calls Mary Mother of God while
recounting a birth. Only later does it defend the title. A reader
following a proof to the first passage could easily miss the reason
the council gives in the second.

The table lets us trace each premise, or **grant**, back to the words the
editor took to warrant it. The document key opens the local source note. The
next link locates the group of premises in the [parallel
reading](alternative.json), or the unchanged reference group for Chalcedon. For
five grants already in the reference cases a supplementary **warrant** explains
how the editor got from the words to the formula.

Each E number opens the excerpt, its edition URL, and a separate editorial
paraphrase of the context. The [edition credits](README.md) identify the texts
used in the packet. I consulted only the local records.

| Source note | Passage group | Editorial decision | Excerpt and edition |
| --- | --- | --- | --- |
| [553](../06-one-nature/README.md) | [Anathemas 2–3](alternative.json#L10-L27) | Add `theotokos(mary)` as presupposed | [E07](passages.json#L56-L64) Papal Encyclicals, 2 |
| [553](../06-one-nature/README.md) | [Anathema 6](alternative.json#L34-L42) | Keep `theotokos(mary)` as argued · [warrant](links.json#L23-L29) | [E10](passages.json#L83-L91) Azbyka, 6 |
| [Gregory101](../12-gregory/README.md) | [Ep. CI, passion and title](alternative.json#L117-L132) | Keep `theotokos(mary)` · [warrant](links.json#L2-L8) | [E04](passages.json#L29-L37) Apôtre, condition about Mary |
| [Gregory101](../12-gregory/README.md) | [Ep. CI, human mind](alternative.json#L113-L116) | Keep `mind(word)` · [warrant](links.json#L9-L15) | [E05](passages.json#L38-L46) Apôtre, before the healing maxim |
| [553](../06-one-nature/README.md) | [Anathemas 4–5](alternative.json#L28-L33) | Keep `mind(word)` · [warrant](links.json#L16-L22) | [E09](passages.json#L74-L82) Papal Encyclicals, 4 |
| [553](../06-one-nature/README.md) | [Anathemas 2–3](alternative.json#L10-L27) | Add `suffered(word,human)` as presupposed | [E08](passages.json#L65-L73) Papal Encyclicals, 3 |
| [553](../06-one-nature/README.md) | [Anathema 10](alternative.json#L49-L64) | Presuppose `crucified(word,human)` ([warrant](links.json#L30-L36)) and assert `god(word)` | [E11](passages.json#L92-L100) New Advent, 10 |
| [Gregory101](../12-gregory/README.md) | [Ep. CI, passion and title](alternative.json#L117-L132) | Decline to add `crucified(word,human)` | [E06](passages.json#L47-L55) Apôtre, worship |
| [Gregory101](../12-gregory/README.md) | [Ep. CI, passion and title](alternative.json#L117-L132) | Withhold `suffered(word,human)` and `!suffered(word,divine)` | [E12](passages.json#L101-L109) Early Church Texts via the [catalog](../catalog.json#L175-L190) |
| [451](../05-chalcedon/README.md) | [Definition, final confession](../05-chalcedon/case.json#L11-L25) | Retain all four exclusions | [E01](passages.json#L2-L10) Azbyka, two natures |
| [681](../07-wills/README.md) | [Exposition following the five synods](alternative.json#L71-L82) | Add all four exclusions | [E02](passages.json#L11-L19) Azbyka, two natures |
| [1994](../04-ephesus/README.md) | [Union and Marian titles](alternative.json#L95-L106) | Add all four exclusions | [E03](passages.json#L20-L28) Vatican, union in one person |

The [registry](../../casaubon/registry.py#L199-L207) keeps the first
granting locator for each signed claim. A [single-proof citation card](../../casaubon/citation_export.py#L65-L76)
uses that field. For the [registered council](../06-one-nature/case.json#L22-L24)
it gives Anathema 6. With the parallel document it would give Anathemas
2–3 alone. The [occurrence list](../../casaubon/registry.py#L43-L58)
preserves both, so the warrant at E10 stays attached to the defence.
The ordinary export reads the reference cases and catalog. It does
not load these five warrants.

In [Gregory’s letter](gregory.md), even the sign depends on who speaks.
At E04 `!theotokos(mary)` belongs to a hypothetical dissenter
(`quoted`, `grant: false`). The reported sanction supports attributing
the positive requirement to Gregory. Without that continuation we could
withhold assent. Likewise, the [council note](council.md) explains why
the phrase about an intellectual soul at E09 might belong to a rejected
account. Agreement with E05 on a human mind depends on two readings.

The [comparison](comparison.md) explains why E08 supplies directly
what the reference infers from E11, and why combining E06 with E12
would require identifying the crucified one and attaching “in flesh”
to his crucifixion. For the [last three passages](parallel.md),
the four exclusions are `!fusion`, `!changed`, `!divided` and `!separated`.
The editors apply them to union even where the order varies. The [later clause on wills](alternative.json#L83-L88)
remains separate.

Two other council groups carry over unchanged. For [Anathema 1](alternative.json#L6-L9)
and [Anathemas 7–8](alternative.json#L43-L48), the packet supplies no
separate excerpt. Compare the complete reference mappings for [553](../06-one-nature/case.json), [Gregory101](../12-gregory/case.json),
[681](../07-wills/case.json) and [1994](../04-ephesus/case.json).
Restoring any whole mapping reverses that document’s choices.
The [comparison of shared grounds](evidence.md) shows why two readings
can yield the same conclusion and still change whom we can cite together.
