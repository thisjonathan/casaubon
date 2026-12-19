# Trace the fourth witness

From the repository root, choose a new output file in an existing directory.

```sh
python3 -B -m casaubon.pattern_atlas --output patterns.html
```

Open the UTF-8 file in a browser with JavaScript enabled. It contains the diagrams,
tables and all twelve comparisons. It needs no network or server. The command
refuses to replace an existing file.

## Follow one pair

1. Start with immediate arrows and the alignment `a, b, c`. The fork uses
   `a` to reach `c` and the chain uses `b`. The highlighted product vertex
   `(a,b)` therefore points to `(c,c)`. The other retained arrow runs from
   `(a,a)` to `(b,b)`. The 9 product vertices reduce to 4.
2. Tab to **Arrows in each input** and press Down. Reachability adds the
   chain shortcut before the product is formed. Now `(a,b)` maps to `(a,a)`,
   and 3 vertices remain.
3. Shift+Tab to the alignment. Choose any permutation with Up or Down.
   The entries give the chain positions for the fork names in order.
   For example, `b, a, c` fixes the name `a` at `(a,b)`. Brackets mark
   names, so the chain label `b [a]` means position `b` carries name `a`.
4. Tab to **Trace product vertex** or click a product node. Home and End
   choose the first and last options in each selector. The status line
   gives both projections and the core image. The first table lists all
   nine assignments and the second lists every directed edge. A folded
   arrow still has an image edge. Look up both endpoints in the Image column.

## Scope and checks

[The model](../../casaubon/explore.py) uses one sort, three constants and a
binary relation `E`, without apartness. Maps preserve constants and edges.
The product pairs assignments uniquely. The retraction and inclusion preserve
existence of solutions to primitive positive patterns. Different assignments
can merge in the core. The atlas shows the retraction returned by the search.
See [the pattern guide](../patterns/README.md) for the argument and other
signatures.

Run `python3 -B -m unittest tests.test_pattern_atlas` to compare the embedded
data with the models and check escaping and exclusive file creation. For a
browser check at 320 and 1280 pixels wide, repeat the steps above, confirm
visible focus and compare each highlighted vertex with the selected table
row. Scroll to the edge table and verify that solid product arrows match
the core edges.
