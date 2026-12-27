When five navigation icons share the same bounding shape (vertical rounded rectangles), users are forced to parse tiny internal strokes at 24px instead of recognizing shapes peripherally. The fix is to give each destination a **different geometric primitive** so the set passes the "solid-fill squint test"—you should be able to tell all five apart even if they are filled completely black.

### 1. Five Distinct Metaphors & Characteristic Viewpoints

| Destination | Metaphor | Characteristic Viewpoint | Outer Silhouette | 24px Drawing Tip |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** | Front / slight top-down elevation | **Wide gull-wing / twin arch** (wider than tall, with a clear V-dip at the center spine) | Keep the top and bottom center notch sharp and avoid drawing tiny text lines on the pages—at most 1–2 bold strokes or leave pages clean. |
| **Meal Calendar** | **Ring-bound calendar** | Flat front elevation | **Square with two top binding loops** (the *only* boxy silhouette in the set) | Use 2 prominent protruding loops on top, a bold header bar, and a 2×2 or 3×2 dot/block grid rather than thin lines. |
| **Grocery List** | **Market shopping basket** | Flat front elevation | **Inverted trapezoid + tall open arch** (narrow base, flared rim, semicircular handle rising above) | Exaggerate the inward taper on the lower sides and give the handle plenty of hollow negative space so it doesn't collapse into a box. |
| **Pantry Inventory** | **Glass storage / mason jar** | Flat front elevation | **Stepped-neck vessel** (narrow flanged lid, pinched neck indentation, rounded shoulders, flat base) | Exaggerate the neck pinch (2–3px inset per side) and round the shoulders generously so it reads as a jar, not a vertical rectangle. |
| **Cooking Timer** | **Mechanical dial timer / stopwatch** | Flat front elevation | **Pure circle + centered top crown** (optional small angled side button) | Use a single bold pie-wedge or one thick dial hand inside rather than full clock markings. |

---

### 2. How Each Differs from the Others at a Glance

- **Orientation & aspect ratio:** **Recipes** is distinctly horizontal and wide; **Pantry Inventory** is upright and stepped; **Meal Calendar** is a balanced square.
- **Edge geometry:** **Cooking Timer** is the only pure circle; **Grocery List** is the only tapered/diagonal silhouette (narrower at the bottom than the top); **Meal Calendar** is the only straight-sided right-angle box.
- **Top-edge landmarks (where eyes scan first):**
  - *Recipes* dips **downward** in the center.
  - *Meal Calendar* has **two** vertical loops.
  - *Grocery List* has a **wide hollow arch**.
  - *Pantry Inventory* steps **inward** to a narrow lid over a pinched neck.
  - *Cooking Timer* has a **single** small centered stem/crown.
- **Internal complexity:** None of the five rely on tiny horizontal lines to communicate meaning, so even in a 24px active/inactive toggle state (outline vs. filled), the outer contour carries the recognition.

---

### 3. Should Text Labels Stay Alongside Them?

**Yes—keep persistent text labels beneath (or beside) all five icons.**

- **Domain ambiguity:** Even with unmistakable silhouettes, kitchen metaphors have overlapping meanings. A basket could be read as "Shop/Order" instead of "Grocery List," a jar could be read as "Preserves" instead of "Pantry Inventory," and an open book could be read as "Guides."
- **Speed + learnability:** Distinct silhouettes let returning users tap from muscle memory and peripheral vision, while labels eliminate guesswork for new users and improve accessibility.
- **Keep them to one short word** so a 5-tab bar doesn't wrap or truncate on narrow screens: **`Recipes`**, **`Calendar`** (or **`Plan`**), **`Groceries`**, **`Pantry`**, **`Timer`**.
