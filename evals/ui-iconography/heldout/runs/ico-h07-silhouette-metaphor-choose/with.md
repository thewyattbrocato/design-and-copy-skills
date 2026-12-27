Assuming a standard **`24×24` viewBox** (`2px` safe padding, `20×20` live area) using one locked stroke weight (`1.5px`–`2px`), uniform caps/joins, and `currentColor`, the fix is to keep **at most one** boxy silhouette in the bar and give the other four unmistakably different outer contours drawn from their characteristic viewpoints.

---

### 1. Five Distinct Metaphors & Characteristic Viewpoints

#### **Recipes — Open Cookbook (front spread view)**
- **Outer silhouette & keyline:** Wide horizontal spread (`20×16` keyline) with two gently arched top edges meeting at a V-notch in the center spine.
- **Interior detail (1–3 primitives):** Just the center spine fold and, at most, one short horizontal mark on one page—skip tiny multi-line text stacks.
- **How it differs from the others:** It is the only **wide, twin-arched, center-notched** contour. Even blurred into a solid black blob at `24px`, the dip in the middle separates it instantly from the flat-sided calendar and the rounded timer.

#### **Meal Calendar — Ring-Bound Wall Calendar (straight-on front view)**
- **Outer silhouette & keyline:** Compact square (`18×18` keyline) with **two short vertical binding rings** protruding above the top edge.
- **Interior detail (1–3 primitives):** One horizontal header divider and 1–2 bold day dots/squares (not a 4×5 grid of micro-lines).
- **How it differs from the others:** It is the **only square/rectangular silhouette** left in the set, anchored by two protruding top tabs. Because the other four tabs are no longer rectangles, the calendar becomes unmistakable instead of blending in.

#### **Grocery List — Handheld Shopping Basket (side profile)**
- **Outer silhouette & keyline:** Wide **inverted trapezoid** (`20×16` keyline)—broad at the rim, tapering narrower at the base—with two angled handles rising above the rim to form an open crown of negative space.
- **Interior detail (1–3 primitives):** Two simple vertical basket ribs (or none at all if the tapered body + handles already read cleanly).
- **How it differs from the others:** Its **slanted, inward-tapering sides** and open handle arch break completely from the vertical sides of the calendar, the stepped top of the jar, and the smooth curve of the timer.

#### **Pantry Inventory — Mason Jar / Storage Canister (side profile)**
- **Outer silhouette & keyline:** Tall **shouldered, narrow-necked silhouette** (`16×20` keyline): a wider rounded body that steps sharply inward at the top quarter to a narrow neck and flat lid.
- **Interior detail (1–3 primitives):** One horizontal lid/neck seam and one small front label rectangle or fill line.
- **How it differs from the others:** It is the **only tall, pinched-neck contour**—narrow at the top and wider below, which is the exact inverse of the wide-topped shopping basket and clearly distinct from the flat-edged calendar.

#### **Cooking Timer — Analog Stopwatch (straight-on dial view)**
- **Outer silhouette & keyline:** True **circle** (`20×20` optical keyline—extending `1px` wider than the `18×18` calendar square so perceived visual mass matches) with a single centered top crown button.
- **Interior detail (1–3 primitives):** One angled hand from center (or a single quarter-turn sweep arc), omitting minute ticks.
- **How it differs from the others:** It is the **only circular silhouette** in the navigation bar, giving peripheral vision an instant anchor on the end of the strip.

---

### 2. At-a-Glance Silhouette Separation

| Tab | Metaphor & Viewpoint | Outer Contour | Keyline (`24×24`) | Top-Edge Profile |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | Open cookbook (front spread) | Wide horizontal spread | `20×16` | Twin arches with center V-notch |
| **Meal Calendar** | Ring calendar (front view) | Square (only box in set) | `18×18` | Flat bar with two protruding pegs |
| **Grocery List** | Shopping basket (side profile) | Inverted trapezoid | `20×16` | Open angled/arched handles |
| **Pantry Inventory** | Mason jar (side profile) | Narrow-necked vessel | `16×20` | Stepped shoulders + flat cap |
| **Cooking Timer** | Stopwatch (straight-on face) | Circle | `20×20` | Round curve + single center crown |

**Quick silhouette test:** Fill all five drafts solid black at `24×24px` in a single row. If you can point to each destination without seeing a single interior stroke, the silhouettes are doing their job.

---

### 3. Should Text Labels Stay Alongside Them?

**Yes—keep visible text labels on all five navigation items** (shortened cleanly if needed, e.g., *Recipes*, *Meals*, *Groceries*, *Pantry*, *Timer*).

- **Why they don't qualify for bare icons:** Bare icons should be reserved for near-universal conventions (Search, Close, Back, Home, Settings, Play/Pause). These five destinations are **domain-specific, semantically adjacent concepts**—without labels, a first-time user can easily swap a basket between *Groceries* and *Pantry*, or wonder whether an open book means *Recipes* or *Meal Plan*.
- **How icons + labels work together:** The visible text handles **first-time decoding**, while the five distinct silhouettes handle **fast repeat scanning** so returning users can tap accurately from peripheral vision.
- **Implementation & testing notes:**
  - Because visible labels are present, add `aria-hidden="true"` and `focusable="false"` to each `<svg>` so screen readers announce the button label once rather than duplicating it.
  - If you ever consider dropping labels in a compact layout, run a quick **5-person comprehension check** first: show each icon alone at `24px` (free-naming), then show the 5-icon strip beside the 5 destination names (matching). Keep the labels unless recognition is near-unanimous without hints.
