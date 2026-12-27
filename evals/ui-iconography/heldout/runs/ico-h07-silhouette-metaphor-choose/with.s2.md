*Assuming a standard `24×24` primary navigation bar (`2px` safe padding, `20×20` live area) with a single uniform stroke family (`1.5px`–`2px`, `stroke="currentColor"`).*

All five current icons fail **fast group scanning** because they share the same closed vertical-rectangle contour and rely on tiny interior lines that collapse at `24px`. Replacing them with five concrete kitchen/planning objects drawn from their **characteristic viewpoints** gives every tab a unique outer silhouette.

---

### 1. Five Distinct Metaphors & Characteristic Viewpoints

| Destination | Metaphor | Characteristic Viewpoint | Outer Silhouette & Optical Keyline | How It Differs from the Other Four |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** | Front-angled open spread | **Wide horizontal twin-arch** (`20×16` horizontal keyline) with a crisp V-notch at the center spine and curved outer pages | The **only wide horizontal, open-spread** contour; its center dip and twin wings read immediately against closed shapes. |
| **Meal Calendar** | **Ring-bound calendar** | Straight-on front view | **Grounded square with twin top binding loops** (`18×18` square keyline + two protruding top rings, one header bar, and 2–3 bold dots—no tiny grid lines) | The **only boxy/square** silhouette in the set, anchored by two protruding top tabs that break the top edge. |
| **Grocery List** | **Shopping basket** | Straight-on front/side profile | **Inverted trapezoid with a raised arched handle** (`20×18` footprint; wider rim tapering inward to a narrower base, open negative space under the handle) | The **only tapered, angled-side** silhouette with an open top arch; completely distinct from both the square calendar and the wide cookbook. |
| **Pantry Inventory** | **Mason / pantry jar** | Straight-on side profile | **Tall stepped-neck container** (`16×20` vertical keyline; flat cap/lid, pinched neck, rounded shoulders) | The **only tall, narrow** silhouette, and its pinched neck + rounded shoulders break up the vertical edges so it never reads like a plain rectangle. |
| **Cooking Timer** | **Analog kitchen stopwatch / timer** | Straight-on dial view | **Full circle with a single top crown button** (`20×20` circle keyline—`1px` wider than the square to equalize optical mass—plus one diagonal hand/wedge) | The **only circular** contour in the bar; pops instantly in peripheral vision even at a quick glance. |

---

### 2. Why They Separate Cleanly at `24px`

- **Five non-overlapping contours:** wide twin-arch (**Recipes**), notched-top square (**Meal Calendar**), tapered trapezoid + arch (**Grocery List**), tall pinched-neck bottle (**Pantry Inventory**), and circle + crown (**Cooking Timer**). No two neighbors share the same aspect ratio, top-edge profile, or bounding geometry.
- **Solid-silhouette test:** Before finalizing strokes, fill all five drafts solid black at `24px`. Each should still identify its destination without relying on interior marks.
- **Low primitive count & family consistency:** Keep each icon to **1–3 simple geometric primitives** (drop micro-lines, dense calendar grids, and basket weaves). Lock one stroke weight (`1.5px` or `2px`), one `stroke-linecap` and `stroke-linejoin`, and `stroke="currentColor"` across all five so they feel like one cohesive family.
- **Small-size & RTL note:** If any of these icons are reused at `16px` (e.g., inline chips or compact list headers), redraw simplified `16×16` variants rather than CSS-scaling the `24px` paths. If you ever localize to RTL, leave all five unflipped (especially the analog Timer).

---

### 3. Should Text Labels Stay Alongside Them?

**Yes—keep visible text labels on all five navigation items.**

- **Domain-specific, adjacent destinations require labels:** Bare icons are only reliable for universal utility controls (Search, Close, Back, Settings, Play/Pause). Even with unmistakable silhouettes, *Recipes*, *Meal Calendar*, *Grocery List*, *Pantry Inventory*, and *Cooking Timer* are closely related domain concepts—without labels, newcomers may still hesitate over whether a jar means *Pantry* vs. *Ingredients* or whether a basket means *Grocery List* vs. *Order*.
- **Roles work together:** Visible labels guarantee **first-time decoding**, while the five distinct silhouettes enable **split-second repeat scanning** once users learn the bar.
- **Implementation details:**
  - Use short, scannable labels (e.g., **Recipes**, **Plan** or **Calendar**, **Groceries**, **Pantry**, **Timer**).
  - Mark each decorative `<svg>` with `aria-hidden="true"` and `focusable="false"` so screen readers announce the visible label once rather than duplicating it.
  - If you ever consider hiding labels in a compact layout (like a collapsed rail), run a quick **5-person comprehension check** first (show the unlabeled `24px` icons alone for free-naming, then show the full 5-icon strip alongside the destination names for matching) and keep labels unless recognition is near-unanimous without hints.
