To stop the five tabs from blurring together at 24px, each icon needs to belong to a **different geometric family**—varying outer contour, aspect ratio, symmetry, and negative space—rather than relying on tiny interior details inside the same rounded-rectangle container.

### 5 Distinct Metaphors & Viewpoints

| Tab | Metaphor | Characteristic Viewpoint | Outer Silhouette | How It Separates from the Others |
| :--- | :--- | :--- | :--- | :--- |
| **Recipes** | **Chef’s hat (toque)** | Front elevation | **Top-heavy, tri-lobed organic contour** tapering down to a narrow horizontal band | The only icon with a billowing, scalloped upper edge and a narrower base than top. Zero sharp corners or boxiness. *(If you strongly prefer an open cookbook, exaggerate the curved page arcs and deep center V-notch so it reads as a wide butterfly/wing rather than a rectangle.)* |
| **Meal Calendar** | **Ring-bound calendar** | Front elevation | **Wide landscape rectangle** with two bold, protruding top binding rings | Because the other four icons abandon rectangles entirely, the calendar can stay recognizable as the **sole rectilinear shape**—made clearly wider than tall, with rings that break well above the top edge. |
| **Grocery List** | **Shopping cart** | Side profile | **Asymmetric, open silhouette**: diagonal left handle, tilted basket, and two circular wheels below | Shifts from a paper/clipboard metaphor to the shopping action itself. It is the only **asymmetric** icon and the only one with diagonal lines and open negative space along the bottom edge. |
| **Pantry Inventory** | **Glass storage / mason jar** | Front elevation | **Stepped, shouldered vessel**: overhanging flat lid, pinched neck, sloped shoulders, rounded base | Replaces the boxy shelf with a quintessential pantry object. Exaggerating the lid overhang and neck indent creates a clear stepped contour that is narrower at the top and unmistakably container-shaped. |
| **Cooking Timer** | **Analog stopwatch** | Front elevation | **Pure circle** with a central top crown/plunger and a small angled side pusher (~2 o’clock) | Replaces the rectangular digital screen with the **only circular silhouette** in the bar. Adding a single bold wedge or hand inside distinguishes it from a generic clock without cluttering 24px. |

### Why They Separate at 24px
If you blur all five icons or view them as solid black silhouettes, no two share the same bounding shape:
- **Recipes:** Scalloped cloud over a narrow stem (organic, top-heavy)
- **Meal Calendar:** Landscape frame with two top loops (horizontal, rectilinear)
- **Grocery List:** Tilted open frame on two wheels (asymmetric, diagonal)
- **Pantry Inventory:** Lid, pinched neck, sloped shoulders (vertical, stepped)
- **Cooking Timer:** Circle with top stem (round, centered)

To keep them legible at 24px, use a consistent stroke weight (e.g., 1.5–2px), keep at least 2px of optical padding around the canvas, and limit each icon to 1–2 simple interior cues at most.

---

### Should Text Labels Stay Alongside Them?

**Yes—keep persistent text labels beneath all five icons.**

1. **Domain-specific metaphors aren't universal:** Unlike universal OS icons (Home, Search, Back), concepts like *Pantry Inventory*, *Grocery List*, and *Meal Calendar* have overlapping mental models. Even with distinct silhouettes, users need labels on first use to learn what a jar vs. a cart represents.
2. **Faster scanning in a kitchen context:** Users checking Hearthstone Pantry while cooking are often distracted or glancing quickly from a distance. Icon + label pairs consistently outperform icon-only navigation in both speed and tap accuracy.
3. **Accessibility:** Persistent labels improve clarity for users with low vision, cognitive differences, or voice-control navigation.

**Labeling tip:** Shorten the five tab labels to crisp, single-word nouns so they sit cleanly under 24px icons without wrapping or truncating—for example: **Recipes**, **Meals** (or **Plan**), **Grocery**, **Pantry**, and **Timer**.
