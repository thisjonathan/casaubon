# Trace the fourth witness

The creed of 381 says the Spirit proceeds from the Father. Draw an
arrow from the Father to the Spirit and another to the Son to make
a fork. Compare the first arrow with the last step of an imagined
chain. If both end at `c`, do their sources share a name too?

Choose a new filename in an existing directory on a filesystem that
supports hard links. From the repository root, run

```sh
python3.12 -B -m casaubon.pattern_atlas --output patterns.html
```

Open the UTF-8 file in a browser with JavaScript enabled. All twelve
comparisons, diagrams and tables work without a network or server.

## Follow one pair

Start with immediate arrows and the alignment `a, b, c`. Follow the
gold highlights from **Fork** and **Chain** to **Product**. The Father
(`a`) points to `c` in the fork and `b` points to `c` in the chain.
Together they give `(a,b) → (c,c)`. Look for the names in brackets.
Only `(a,a)`, `(b,b)` and `(c,c)` carry one.

Fold the product down as far as the names and arrows allow.
The two solid arrows survive in **Core**. One runs
from `(a,a)` to `(b,b)`. The other forces us to keep `(a,b)` because
it alone points to `(c,c)`. Of the 9 vertices, 4 survive. The fourth
records two answers to the same question without adding a person to
the creed.

Keep an eye on `(a,b)` as you try two ways to get down to 3 vertices.

1. Tab to **Arrows in each input** and press Down. Reachability counts
   the chain’s two steps as a shortcut from `a` to `c` before the arrows
   are paired. Now `(a,a)` points to `(c,c)`, so `(a,b)` folds onto `(a,a)`.
2. Press Up to restore immediate arrows, then Shift+Tab to the alignment.
   Use Up or Down to choose `b, a, c`. The entries give the chain positions
   for the fork names in order. In **Chain**, `b [a]` means position `b`
   carries the name `a`. This time `(a,b)` survives as `(a,b) [a]`.
   The sources now share a name even though neither diagram gained an arrow.

Tab to **Trace product vertex** or click a product node. The status line
shows both projections (the two input positions) and the core image.
Home and End choose the first and last options in each selector.
Below the checker, **Directed edges** lists every arrow. Pick a dashed
product arrow and look up both endpoints in the Image column of
**Projections and retraction**, which lists all nine assignments.
The two images give the solid arrow it folds onto.

## Check a custom map

Could `(a,a)` replace the witness under the original settings?
On a fresh page, press Tab six times to reach **Target image**.
The **Product → core** trial starts with all four facts intact.
The diagrams keep the original fold (retraction) for comparison.

1. Press Home to send `(a,b)` to `(a,a)`. Both gold rows fail. The arrows
   from `(a,b)` end at `(b,c)` and `(c,c)`, both mapped to `(c,c)`.
   So `E((a,b), (c,c))` and its companion both give `E((a,a), (c,c))`,
   the very arrow missing from the core. Each source fact counts separately.
2. Press Shift+Tab twice to reach **Trial**. Press Home and then Up.
   The trial stays the same, so both failures remain.
3. Tab to **Source vertex**, press Down to inspect `(a,c)`, then Tab
   and End to change its image. No fact involves this vertex. The verdict
   still reports both failures because it checks the whole map.
4. Press Shift+Tab, Up, Tab, Down to repair the witness. All four facts
   hold even with the isolated vertex moved. Tab to **Reset map** and
   press Enter to restore every initial image.

Gold marks the selected assignment and every fact involving that vertex.
Bracketed names fix images, and Tab skips **Target image** whenever
only one choice is legal. Tracing another pair keeps your edits, while
changing alignment or arrow mode restarts the product trial.

Switching trials starts a fresh map. The two smaller examples show
why a choice must hold everywhere the same vertex occurs. Both work
independently of the diagrams.

* **Person and text** uses the [sorted example](../explore/README.md#specify-sorts).
  Person 0 can go to 0 or 2. Text 1 must go to 1. Initially `S(1, 0)`
  fails. Choose 2 for person 0 and `S(1, 2)` succeeds, but `R(2, 1)`
  fails.
* **Rooted loop** uses the graph with edges `(0,1)` and `(1,1)` from the
  [two-vertex family](../../tests/test_countermodels.py). Both sides name
  0 as root. Change 1 to 0 and the loop `E(1, 1)` becomes `E(0, 0)`.

Each edit checks one hypothetical homomorphism on a built-in example with
at most nine vertices and six binary facts per side. Unnamed vertices may
move even if the original retraction fixes them. There is no search,
truncation, file import or saved state. A missing tuple rejects this map
alone. It supplies no signed denial or dialogue judgment. Edits receive
no Agda certificate.

## Scope and checks

The [fork and chain](../../casaubon/explore.py) use one sort, three constants and a
binary relation `E`, without apartness. Maps preserve constants and edges.
The atlas shows the retraction found by the search. The product pairs
assignments uniquely. Even when the fold merges assignments, retraction
and inclusion preserve the existence of solutions to primitive positive
patterns. See [the pattern guide](../patterns/README.md) for the argument
and other signatures.

The command writes the page in a private subdirectory beside the
destination, then publishes the closed file by hard link. If another
writer takes the name first, publication fails and leaves that file
intact. Writers can still replace the published file, even during
cleanup, which removes only the private directory and its contents.

Write or close errors report the path and reason (status 2). Retry
with the same name unless another writer took it. Cleanup errors also
return status 2, naming the temporary directory that may remain and
reporting the original export error or `published` if the link succeeded.

Run `python3.12 -B -m unittest tests.test_pattern_atlas tests.test_pattern_inspect`
to compare the embedded data with the models and check escaping and
exclusive file creation. At 320 and 1280 pixels wide, repeat the steps
above, confirm visible focus and compare each highlight with the selected
table row. Check the solid product arrows against the core edges in the
edge table. If PageDown scrolls a focused selector out of view, Home,
End, Up or Down brings it back. Edits survive unchanged selections.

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
