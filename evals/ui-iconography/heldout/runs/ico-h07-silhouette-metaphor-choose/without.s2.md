To stop the five icons from blurring together at 24px, each tab needs to own a **different primary geometric silhouette**—not just different interior details. If you filled all five solid black and squinted at them, every icon should still be identifiable from its outer contour alone.

---

### 1. Five Distinct Metaphors & Characteristic Viewpoints

| Tab | Metaphor | Characteristic Viewpoint | Outer Silhouette | Interior Detail (24px-safe) |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | **Open Cookbook** | **Elevated front spread** (~25° downward tilt) | **Wide horizontal gull-wing** — low profile, curved upper lobes dipping into a central V-spine | A single center spine line (optional tiny ribbon notch) |
| **Meal Calendar** | **Ring-Bound Calendar** | **Dead-on front elevation** (0° flat) | **Square with horned top** — the *only* boxy silhouette in the bar, broken up by two protruding top rings | One solid top header bar + 1 bold highlighted date dot/square (no tiny grid lines) |
| **Grocery List** | **Shopping Basket** | **Dead-on front elevation** | **Inverted trapezoid + tall open arch** — inward-sloping sides topped by a semicircular handle loop | 2 short vertical vent strokes (optional, or leave clean) |
| **Pantry Inventory** | **Mason Jar** | **Dead-on front elevation** (profile) | **Pinched-neck flask** — narrow flat lid, indented neck, sloped shoulders, rounded cylindrical base | One horizontal fill or label line across the belly |
| **Cooking Timer** | **Analog Stopwatch** | **Dead-on front elevation** | **Pure circle + asymmetric crown** — round dial with a top plunger and a 45° side pusher | A single bold pie-wedge or one angled hand (no tick marks or digits) |

> **Why the viewpoints matter:** A top-down open book collapses into a plain rectangle, and a 3/4 shopping basket adds foreshortened double-rim clutter at 24px. Using dead-on front elevation for the jar, basket, calendar, and stopwatch keeps their signature contours pixel-crisp, while the slight front-elevated tilt on the cookbook is what creates its curved gull-wing top.

---

### 2. How Each Silhouette Separates from the Others

* **Recipes (Wide Gull-Wing) vs. the rest:** It is the only **horizontally wide, center-dipped** shape. Its concave top center and angled bottom spine contrast sharply with the flat-topped calendar, convex circle, and tall jar.
* **Meal Calendar (Horned Square) vs. the rest:** Users have strong muscle memory for a calendar icon, so don't abandon the metaphor—instead, make it the **only rectilinear frame** in the entire nav bar. Once the other four stop being rectangles, the calendar stands out immediately.
* **Grocery List (Trapezoid + Handle Arch) vs. Pantry Inventory (Pinched-Neck Jar):** Both relate to food items, so their silhouettes do heavy lifting. The basket tapers **inward toward the bottom** with a large open negative-space loop on top; the jar tapers **inward toward the top** with a closed cap and sloped shoulders. Semantically, the basket signals *acquiring at the store* while the jar signals *stored at home*.
* **Pantry Inventory (Shouldered Jar) vs. Recipes & Calendar:** Its stepped neck-and-shoulder profile gives it a narrower top third and rounded lower body—warm and on-brand for *Hearthstone Pantry*, with none of the sharp corners of the calendar or wide spread of the book.
* **Cooking Timer (Circle + 45° Pusher) vs. the rest:** It is the **only circular silhouette** in the bar. Adding the top plunger and angled side button distinguishes it at a glance from a generic clock ("time of day") and breaks the symmetry enough to register as an active countdown tool.

---

### 3. Should Text Labels Stay Alongside Them?

**Yes—keep persistent text labels beneath all five icons.**

* **Domain metaphors aren't universal conventions:** Unlike *Home* or *Search*, kitchen-domain icons carry real ambiguity without text. A basket alone can look like an in-app shopping cart/checkout; a jar can read as "ingredients" or "saved items"; an open book can read as "guides" or "notes."
* **5 tabs is the upper bound for primary navigation:** Labels eliminate trial-and-error tapping for new users and reduce cognitive load in a real kitchen context (glancing at a phone mid-cook with messy hands).
* **Silhouettes and labels do different jobs:** Distinct outer shapes build fast peripheral recognition and muscle memory over time, while labels guarantee first-time clarity and accessibility.
* **Keep them to one short word each** so they never truncate or wrap across 5 tabs: `Recipes`, `Meals`, `Groceries`, `Pantry`, `Timer`.

---

### Quick 24px Execution Guardrails
* **Run the solid-fill squint test:** Fill all five icons solid black at 24×24px (and 16px) and verify each tab is still distinguishable with zero interior detail.
* **Balance optical weight, not raw pixel bounds:** A 24px square (Calendar) looks heavier than a 24px circle (Timer) or wide book (Recipes). Inset the square slightly (e.g., 18×18px inside a 24px frame) and let the circle, jar, and book extend 1–2px further to the optical live area so all five feel equal in size.
