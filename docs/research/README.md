# Research questions across the collection

[The type system](../language.md) · [Historical sequence](../history.md) · [Document keys](../../sources/README.md#reading-order)

How much of the collection would we need to recover the differences
between readings of *hypostasis*, *nature*, *will* and *suffering*?
Two fragments suffice. A selection that keeps working after the loss
of any one fragment needs five. The gap depends on a curious feature
of the model. Sometimes the only way to tell two readings apart is
that a text rules out one and leaves the other open.

## Investigations

| Question | Finding | Reproduction |
| --- | --- | --- |
| [Which witnesses distinguish the readings?](witnesses.md) | Two minimal pairs, but eighteen minimal selections that survive one loss. | [Exhaustive check](../../tests/test_research_witnesses.py) |
| [Can a third fragment distinguish two tied witnesses?](silent-pairs.md) | No split in 780 comparisons. | [Exhaustive check](../../tests/test_research_silent_pairs.py) |
| [Can three documents establish what every pair misses?](hidden-bridges.md) | All 177 minimal signed supports are singletons. | [Exhaustive check](../../tests/test_research_hidden_bridges.py) |

These studies ask questions about the collection as a whole. Each
identifies a domain, a way to test an alternative explanation and a
limit on what the result establishes. The [historical studies](../studies/README.md)
take individual passages as their starting points.
