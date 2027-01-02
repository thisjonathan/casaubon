# Trace the fourth witness

The creed of 381 says that the Spirit proceeds from the Father and that the Son
is begotten of the Father. For this comparison we set aside the difference
between procession and generation. We draw one arrow from the Father to the
Spirit and another from the Father to the Son. The two arrows form a fork.

What does that fork have in common with a chain of three positions? We can
begin by matching the Spirit with the end of the chain and giving both the name
`c`. Each has an arrow pointing to it. If we follow the arrows back one step,
can we still match the positions by name? The atlas lets us trace the two
arrows together.

Choose a new filename in an existing directory on a filesystem that
supports hard links. From the repository root, run

```sh
python3.12 -B -m casaubon.pattern_atlas --output patterns.html
```

Open the UTF-8 file in a browser with JavaScript enabled. All twelve
comparisons, diagrams, and tables work without a network or server.

## Follow one pair

The atlas opens with immediate arrows and the alignment `a, b, c`.
In **Fork** the letters stand for the Father, the Son, and the Spirit.
In **Chain** they mark the beginning, middle, and end of the chain.
Each position carries a name in brackets. In **Product** a pair
gets a bracketed name exactly when both positions carry that name.
For instance, `(c,c) [c]` pairs the Spirit with the
end of the chain, fork first.

Follow the arrows into `c` back to the two vertices marked in gold.
In the fork we reach the Father (`a`), and in the chain we reach the
middle position (`b`). Read the gold pair in **Product** the same way.
The arrow `(a,b) → (c,c)` records both answers to “Who points to `c`?”
Yet there are no brackets beside `(a,b)`. Only `(a,a)`, `(b,b)`, and
`(c,c)` carry names, and none of them points to `(c,c)`.

The two solid arrows show what survives in **Core** when we fold
the picture down as far as the names and arrows allow. The names
fix both ends of the arrow from `(a,a)` to `(b,b)`. They also fix
`(c,c)`, so we must keep a vertex that points to it. Only `(a,b)`
does. That is why the status line reads **Unnamed witness retained**.
Of the 9 vertices, 4 survive. The fourth gives us a way to say that
both diagrams supply a source without adding a person to the creed.

Two changes can bring the count down to 3 vertices. Watch the gold
pair `(a,b)` in **Product** and its image in **Core** to see which
change lets us dispense with the pair itself.

1. Tab to **Arrows in each input** and press Down. Reachability counts
   the chain’s two steps as a shortcut from `a` to `c` before the arrows
   are paired. Now `(a,a)` points to `(c,c)`, so `(a,b)` folds onto `(a,a)`.
   The status line reads **Folded**. The names stayed the same, but
   we allowed the start of the chain to count as a source too.
2. Press Up to restore immediate arrows, then Shift+Tab to the alignment.
   Use Up or Down to choose `b, a, c`. The entries give the chain positions
   for the fork names in order. In **Chain**, `b [a]` means position `b`
   carries the name `a`. This time `(a,b)` survives as `(a,b) [a]`.
   Look for **Fixed name a**. The two immediate sources now share a
   name even though neither diagram gained an arrow. The witness
   itself is now one of the three named vertices.

Tab to **Trace product vertex** or click a product node. The status line
shows both projections (the two input positions) and the core image.
Home and End choose the first and last options in each selector.

With the alignment `b, a, c` still in place, find the dashed arrow
from `(a,a)` to `(b,b)` in **Product**. Below the checker, **Directed
edges** lists every arrow and marks this one as folded. To see where
it went, look up both ends in **Projections and retraction**, which
lists all nine assignments. The Image column sends `(a,a)` to `(a,b)`
and `(b,b)` to `(c,c)`. The two images give the solid arrow we just
traced. This time it is the only arrow in the core.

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
