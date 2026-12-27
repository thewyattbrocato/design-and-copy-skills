*Assuming a standard `24×24` primary navigation bar (`2px` safe padding, `20×20` live area) for mobile or desktop.*

The root problem isn't the interior detail—it's that all five icons share the same vertical-rectangle outer contour. At `24px`, users scan outer silhouettes first; if those match, tiny inner lines blur together.

### 5 Distinct Metaphors & Characteristic Viewpoints

| Destination | Metaphor & Viewpoint | Outer Silhouette & Optical Keyline | Why It Separates Cleanly |
| :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** (front-facing spread, slight perspective) | **Wide horizontal winged shape** (`20×16` horizontal keyline) with a V-notch at the top and bottom spine | Wider than it is tall with a dipped center—immediately distinct from squares, circles, and tall objects. |
| **Meal Calendar** | **Ring-bound calendar** (straight-on front elevation) | **Compact square with two protruding top tabs** (`18×18` square keyline, twin binding rings breaking the top edge, single header bar + minimal dot/cell mark) | The only straight-sided square in the set, anchored by its unmistakable twin-ring top edge. |
| **Grocery List** | **Shopping basket** (front-side elevation) | **Tapered trapezoid with an open arched handle** (wider rim narrowing to a smaller base, negative-space arch on top) | Diagonal tapered sides plus an open top arch break completely out of box/clipboard shapes—and a basket avoids the e-commerce "checkout cart" confusion. |
| **Pantry Inventory** | **Pantry / mason jar** (side profile) | **Tall stepped, shouldered silhouette** (`16×20` vertical keyline: flat screw-lid cap, pinched neck, curved shoulders, single label band) | The only tall vertical shape, and its pinched neck + stepped lid keep it from reading as a plain vertical rectangle. |
| **Cooking Timer** | **Stopwatch / kitchen timer** (straight-on front face) | **True circle with top crown button** (`20×20` circle keyline, top pusher stem, and a single angled hand or countdown wedge) | Pure circular outer contour—the only round silhouette in the bar. |

### How They Separate at a Glance
If you fill all five in solid black at `24px` (the silhouette test), no two share an aspect ratio, top-edge profile, or corner geometry:
- **Aspect ratios:** wide horizontal (Recipes) vs. square (Calendar) vs. tapered/open-top (Grocery) vs. tall necked (Pantry) vs. round (Timer).
- **Top-edge signatures:** center V-dip vs. twin vertical rings vs. open curved handle vs. flat cap/pinched neck vs. single center button.
- **Keep them cohesive as one family:** lock one `24×24` `viewBox`, one stroke weight (`1.5px` or `2px` matched to label weight), uniform `stroke-linecap`/`stroke-linejoin`, `stroke="currentColor"` / `fill="none"`, and optical keyline balancing (extending the `20px` circle `1px` past the `18px` square so perceived visual mass matches). Keep each icon to 1–3 simple geometric primitives.

### Should Text Labels Stay?
**Yes—keep visible text labels on all five items** (short, scannable labels like *Recipes*, *Calendar*, *Groceries*, *Pantry*, *Timer*).

- **Why:** Bare icons are only reliable for universal utility or media controls (Search, Close, Menu, Back, Settings, Play/Pause). Here, you have five closely related, domain-specific destinations. Distinct silhouettes fix **fast scanning and repeat recognition** (stopping mis-taps), while visible labels guarantee **first-time decoding** (preventing a new user from wondering whether a jar means *Pantry* or *Ingredients*, or whether a basket means *Grocery List* or *Shop*).
- **Accessibility:** Because the visible text label names the destination, add `aria-hidden="true"` and `focusable="false"` to each `<svg>` so screen readers don't double-announce.
- **Quick validation:** Before locking the final vectors, run a quick **5-person comprehension check** at actual `24px` size—first showing each icon alone for free naming, then showing all five in a row to match against the tab names—to confirm there are no remaining swaps between neighbors.
