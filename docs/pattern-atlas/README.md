# Trace the fourth witness

From the repository root, choose a new output file in an existing directory.

```sh
python3.12 -B -m casaubon.pattern_atlas --output patterns.html
```

The command writes the page in a private subdirectory beside the destination.
Once the file closes, a hard link gives the complete page its requested name.
The filesystem must support hard links. If another writer claims the name
first, publication fails and the other file remains intact. Cleanup removes
only the private subdirectory and its contents, so even a replacement made
during cleanup survives. Other writers can still change the destination
after publication.

If writing or closing fails, the command reports the path and reason and
exits with status 2. The same name is available for a retry unless another
writer has taken it. A cleanup error also returns status 2 and identifies
the temporary directory that may remain. The message includes the original
export error or says `published` if the hard link already succeeded.

Open the UTF-8 file in a browser with JavaScript enabled. It contains the diagrams,
tables and all twelve comparisons. It needs no network or server.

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
   gives both projections and the core image. Below the checker, **Projections
   and retraction** lists all nine original assignments and **Directed edges**
   lists every arrow. Look up both endpoints of a folded arrow in the Image column.

## Check a custom map

On a fresh page, press Tab six times to reach **Target image**. The
**Product → core** trial starts with the retraction shown in the diagrams.
All four facts hold. The diagrams keep this original map for comparison.

1. Press Home to send `(a,b)` to `(a,a)`. Both gold rows fail. For example,
   `E((a,b), (c,c))` maps to `E((a,a), (c,c))`, absent from the core.
   Two source facts count separately even when their images coincide.
2. Press Shift+Tab twice to reach **Trial**. Press Home and then Up.
   The trial stays the same, so both failures remain.
3. Tab to **Source vertex**, press Down to inspect `(a,c)`, then Tab
   and End to change its image. No fact involves this vertex. The verdict
   still reports both failures because it checks the whole map.
4. Press Shift+Tab, Up, Tab, Down to repair the witness. All four facts
   hold even with the isolated vertex moved. Tab to **Reset map** and
   press Enter to restore every initial image.

Gold marks the selected assignment and every fact involving that vertex.
Each bracketed name fixes its image. Tab skips **Target image** when
there is only one legal choice. If PageDown scrolls a focused selector out
of view, Home, End, Up or Down brings it back into view. These keys keep
edits when the selection stays put.

On a fresh page at 320 × 800 pixels, press Tab four times, then PageDown
and immediately `r`. Once scrolling stops, **Trial** should still have
visible focus with **Rooted loop** selected. Press Up to choose **Person
and text**, then Tab twice to **Target image**. Press PageDown and
immediately type `2`. The selector should be in view with `0 → 2` and
the missing image `R(0, 1) → R(2, 1)` in the verdict.

Waiting for PageDown to finish before typing should give the same result.
Native type-ahead matching depends on the browser. A selection change
checks visibility immediately and again when the browser reports
`scrollend`. A new keypress, wheel movement, pointer press or loss of focus
cancels the pending check, so another PageDown can scroll away. Typing
without changing the selection may leave the page scrolled.

Tracing another pair preserves edits. Changing alignment or arrow mode
restarts the product trial. Switching trials starts a fresh map. The two
smaller examples are independent of the diagrams.

* **Person and text** uses the [sorted example](../explore/README.md#specify-sorts).
  Person 0 can go to 0 or 2. Text 1 must go to 1. Initially `S(1, 0)`
  fails. Choose 2 for person 0 and `S(1, 2)` succeeds, but `R(2, 1)`
  fails. Both facts use the same person.
* **Rooted loop** uses the graph with edges `(0,1)` and `(1,1)` from the
  [two-vertex family](../../tests/test_countermodels.py). Both sides name
  0 as root. Change 1 to 0 and the loop `E(1, 1)` becomes `E(0, 0)`.
  Both positions use the same assignment.

Each edit checks one hypothetical homomorphism on a built-in example with
at most nine vertices and six binary facts per side. Unnamed vertices may
move even if the original retraction fixes them. There is no search,
truncation, file import or saved state. A missing tuple rejects this map
alone. It supplies no signed denial or dialogue judgment. Edits receive
no Agda certificate.

## Scope and checks

The [fork and chain](../../casaubon/explore.py) use one sort, three constants and a
binary relation `E`, without apartness. Maps preserve constants and edges.
The product pairs assignments uniquely. The retraction and inclusion preserve
existence of solutions to primitive positive patterns. Different assignments
can merge in the core. The atlas shows the retraction returned by the search.
See [the pattern guide](../patterns/README.md) for the argument and other
signatures.

Run `python3.12 -B -m unittest tests.test_pattern_atlas tests.test_pattern_inspect`
to compare the embedded
data with the models and check escaping and exclusive file creation. For a
browser check at 320 and 1280 pixels wide, repeat the steps above, confirm
visible focus and compare each highlighted vertex with the selected table
row. Scroll to the edge table and verify that solid product arrows match
the core edges.
