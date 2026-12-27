*Assumptions: Primary navigation bar rendered at `24×24` (`2px` safe padding, `20×20` live area) for a home-cooking audience across mobile/web.*

The current set fails **fast group scanning** because all five icons share the same outer contour—a vertical rounded rectangle—forcing users to decode tiny interior lines at `24px`. Replacing those five boxes with five distinct outer silhouettes fixes peripheral recognition immediately.

---

### 1. Five Distinct Metaphors & Characteristic Viewpoints

Each icon below is limited to 1–3 simple geometric primitives and holds up as a solid filled silhouette at `24px`:

| Nav Item | Metaphor & Characteristic Viewpoint | Outer Silhouette & Optical Keyline (`24×24`) | How It Separates from the Other Four |
| :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** — front-angled spread showing two facing pages | **Wide horizontal winged shape** (`20×16` horizontal keyline) with a clear V-notch at the top and bottom center spine | The only **wide horizontal** silhouette with a split/notched center; immediately distinct from the square calendar, tall jar, and round timer. |
| **Meal Calendar** | **Ring-bound calendar** — front elevation with two protruding top binding rings, one header bar, and 2–3 bold date dots (not tiny lines) | **Compact square** (`18×18` square keyline) with **two small top tabs** breaking the upper edge | The **only straight-sided square** in the bar. Keeping straight edges exclusive to Calendar stops it from colliding with Pantry or Groceries. |
| **Grocery List** | **Handheld shopping basket** — side profile with tapered sides and a raised carry handle | **Inverted trapezoid + open top arch** (`20×18`, wide top tapering to a narrow base) | Angled diagonal sides and a large open semicircular handle arch separate it cleanly from the square calendar, wide book, and narrow jar. |
| **Pantry Inventory** | **Mason / storage jar** — front elevation showing a flat overhanging lid, pinched neck, and rounded shoulders | **Tall, narrow stepped-neck silhouette** (`14×20` vertical keyline) with a single optional fill-line or label band | The only **tall, narrow** silhouette, and its stepped lid-and-neck profile reads as a container rather than a generic vertical card. |
| **Cooking Timer** | **Analog kitchen timer / stopwatch** — front dial face with a single top plunger button and one bold time wedge or hand | **Full circle + single top crown** (`20×20` circular keyline, `1px` wider than the square so visual mass matches) | The only **purely circular** silhouette; unmistakable beside the horizontal book, angled basket, square calendar, and narrow jar. |

**Cohesion check:** Even though the outer silhouettes differ sharply, keep them feeling like one family by locking a single `24×24` grid, one stroke weight (`1.5px`–`2px` optically matched to the nav label weight), uniform `stroke-linecap` and `stroke-linejoin`, and `stroke="currentColor"` with no hardcoded hex fills. If any of these icons also appear at `16px` in compact lists or chips, draw simplified `16×16` variants rather than CSS-scaling the `24px` SVGs.

---

### 2. Should Text Labels Stay Alongside Them?

**Yes—keep visible text labels on all five.**

- **Why:** Bare icons only work for near-universal utility controls (Search, Close, Back, Settings, Play/Pause). These five destinations are **domain-specific, semantically adjacent peer tabs**. Without labels, users still face a memory test on custom kitchen metaphors (for example, whether a jar means *Pantry* or *Saved Recipes*, or whether a basket means *Grocery List* or *In-App Shop*).
- **Labeling & accessibility hygiene:**
  - Keep labels short and scannable under or beside each icon (e.g., `Recipes`, `Calendar`, `Groceries`, `Pantry`, `Timer`).
  - Mark each accompanying `<svg>` with `aria-hidden="true"` and `focusable="false"` so screen readers announce the text label once without duplicating the icon.
- **Validation before ever removing labels:** Run a quick **5-person comprehension check** with target users who haven't seen the drafts—first showing each `24px` icon alone for free-naming, then showing the 5-icon strip beside the 5 task names to catch any hesitation or neighbor swaps. Keep the visible labels unless recognition is near-unanimous without hints.
