*Assumption: `24×24` primary navigation icons (`2px` safe padding, `20×20` optical live area), uniform `1.5px`–`2px` stroke weight and cap/join style using `currentColor`, for a general home-cook audience.*

---

### 1. Five Distinct Metaphors & Characteristic Viewpoints

Each icon below is chosen so it reads cleanly as a **solid silhouette at `24px`** using 1–3 simple geometric primitives—eliminating the "five vertical rectangles with tiny interior lines" problem.

| Nav Item | Metaphor | Characteristic Viewpoint | Outer Silhouette & Optical Keyline | Minimal Interior Detail |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** | Slight top-front spread (two pages fanned open) | **Wide horizontal twin-wing** (`20×16` horizontal keyline) with a pronounced **center V-notch** at top and bottom | One vertical center spine line (optional single short line per page at `24px`; omit at `16px`) |
| **Meal Calendar** | **Ring-bound calendar** | Straight-on front view | **Upright square with two protruding top rings** (`18×18` square keyline + two spaced top pegs) | One horizontal header divider and a single bold date dot/block (not a tiny 12-cell grid) |
| **Grocery List** | **Shopping basket** | Side profile | **Downward-tapering trapezoid with a tall arched top handle** (`20×18` wide top, narrow base) | Two short vertical rib strokes inside the body (cleanly spaced `>=2px` apart) |
| **Pantry Inventory** | **Lidded pantry / mason jar** | Straight-on front profile | **Tall narrow-necked container with stepped shoulders** (`16×20` vertical keyline: flat cap, sloping shoulders, straight body) | One horizontal lid seam and a simple mid-jar label band or fill line |
| **Cooking Timer** | **Analog stopwatch / kitchen dial** | Straight-on front view | **Full circle with a single centered top crown** (`20×20` circle keyline + tiny top stem) | One angled dial hand (e.g., pointing to ~2 o'clock) + a center dot |

---

### 2. How Each Silhouette Separates from Its Neighbors

In fast group scanning, users distinguish neighboring tabs by **outer contour first**, interior details second. Across this set, no two icons share a bounding shape or top profile:

- **Recipes vs. Meal Calendar:** Recipes is a **wide, low-profile horizontal spread** with a concave center V-dip, whereas Meal Calendar is the **only crisp upright square** in the bar, anchored by two separated top binding rings.
- **Grocery List vs. Recipes & Calendar:** The shopping basket's **tall open handle arch** and **inward-tapering base** create an unmistakable funnel-like contour that contrasts with both the flat-bottomed calendar and the wide twin-wing book.
- **Pantry Inventory vs. Meal Calendar:** Although both sit taller than the open book, the pantry jar's **narrow centered lid and curved shoulders** (`16×20`) read immediately as a container silhouette rather than a flat-topped, square-cornered page (`18×18`).
- **Cooking Timer vs. Everything Else:** The **pure `20×20` circle** with a single centered top crown breaks cleanly from every straight-edged and angled shape in the row. Extending the circle `1px` wider on each side than the `18×18` square calendar equalizes perceived visual weight so the timer doesn't look smaller.

**Shared family rules to keep them cohesive:** Lock all five to the same `24×24` `viewBox`, stroke weight (`1.5px`–`2px`), `stroke-linecap`/`stroke-linejoin`, corner-radius scale, and `stroke="currentColor" fill="none"` so active/inactive states and dark mode inherit cleanly. If the app ever localizes to RTL, **do not mirror any of these five** (none encode reading direction, and analog timers must stay clockwise).

---

### 3. Should Text Labels Stay Alongside Them?

**Yes—keep visible text labels on all five.**

- **Why:** Bare icons only work reliably for near-universal utility conventions (Search, Close, Back, Settings, Play/Pause). Primary navigation items in a specialized domain sit too close in meaning—*Recipes*, *Meal Calendar*, *Grocery List*, and *Pantry Inventory* all belong to the same meal-planning workflow. Even with crisp silhouettes, a first-time user could reasonably guess a jar means *Ingredients* or *Saved*, or a basket means *Shop/Delivery*. Removing labels turns navigation into a memory test.
- **How to pair them cleanly:**
  - Use short, scannable 1-word labels where space is tight (`Recipes`, `Meals` or `Calendar`, `Groceries`, `Pantry`, `Timer`).
  - Mark each `<svg>` with `aria-hidden="true"` and `focusable="false"` so screen readers announce only the visible label without duplicating it.
- **Quick validation before shipping:** Run a fast **5-person comprehension check** with target home cooks who haven't seen the drafts—first ask them to name each `24px` icon alone without labels, then show all five in a nav strip and ask them to match each icon to real tasks. Watch for any hesitation or swaps between *Grocery List* and *Pantry Inventory* before finalizing the geometry.
