Assuming a standard **`24×24` viewBox** (`2px` safe padding, `20×20` live area) for a primary navigation bar, the current set fails **fast group scanning** because all five share the same vertical-rectangle outer contour. At `24px`, interior micro-lines blur together before the eye can decode them.

Replacing them with five distinct **characteristic viewpoints** and **outer silhouettes**—using 1–3 simple geometric primitives each—lets every tab separate cleanly even as a solid black silhouette:

### 5 Distinct Metaphors & Silhouettes

| Nav Item | Metaphor & Viewpoint | Outer Silhouette & Optical Keyline | How It Separates from Neighbors |
| :--- | :--- | :--- | :--- |
| **Recipes** | **Open cookbook** (front spread, slightly tilted) | **Wide horizontal double-wing** (`20×16`) with a clear V-dip at the top and bottom center spine. | The only wide, low, center-notched horizontal shape; reads immediately against taller or boxy neighbors. |
| **Meal Calendar** | **Ringed wall/desk calendar** (straight-on front) | **Compact square** (`18×18`) with **two protruding top binding rings**, one header divider, and a single bold date mark (no tiny grid lines). | The *only* rectilinear/boxy silhouette in the set, anchored by a flat bottom and twin top tabs. |
| **Grocery List** | **Shopping cart** (side profile) | **Asymmetric diagonal wedge** (`20×18`): slanted push-handle on one side, tapered basket body, and **two separated wheel circles** underneath. | Unmistakably angled and open-bottomed on wheels—breaks cleanly from the symmetrical book, square calendar, and round timer. |
| **Pantry Inventory** | **Lidded mason/storage jar** (front elevation) | **Tall, stepped vertical contour** (`16×20`): overhanging flat lid, pinched narrow neck, rounded shoulders, and a flat base (at most one clean fill-level or label line). | Tallest silhouette in the row, and its stepped neck + curved shoulders prevent it from reading like a flat-sided rectangle next to the calendar. |
| **Cooking Timer** | **Round stopwatch / kitchen dial** (front view) | **Full circle** (`20×20` optical diameter) with a single centered **top stem/crown** and one diagonal hand or time wedge inside. | The only true circular silhouette; extending to `20px` optically balances its visual mass against the `18×18` calendar square. |

### Quick Consistency Rules for the Designer
- **Silhouette test first:** Fill all five drafts with solid black at `24px` in a horizontal row. If any two look similar without interior strokes, exaggerate the outer contour (wider book wings, narrower jar neck, bolder cart wheels) before adding detail.
- **Lock one family grammar:** Use one stroke weight (`1.5px` or `2px` matched to nav text weight), uniform `stroke-linecap` and `stroke-linejoin`, and `stroke="currentColor"` / `fill="none"` (no hardcoded hex values). If these icons ever appear at `16px` or smaller in compact lists, draw simplified `16×16` variants rather than CSS-scaling the `24px` paths down.

### Should Text Labels Stay Alongside Them?
**Yes—keep visible text labels on all five tabs** (e.g., *Recipes*, *Meals*, *Groceries*, *Pantry*, *Timer*).

- **Why:** Bare icons are only reliable for near-universal utility or media controls (Search, Back, Close, Settings, Play/Pause). Primary navigation destinations in a domain-specific app—especially closely related concepts like *Recipes* vs. *Meal Calendar* or *Grocery List* vs. *Pantry Inventory*—turn into a memory test without visible labels.
- **Accessibility:** Pair each icon with its visible text label and set `aria-hidden="true"` and `focusable="false"` on the `<svg>` so screen readers do not double-announce the tab.
- **Validate the metaphors quickly:** Before shipping (especially to verify that *lidded jar* reads as *Pantry Inventory* for your audience), run a quick **5-person comprehension check**—show each icon alone at `24px` for free-naming, then show the 5-icon strip alongside the 5 section names for a matching task, watching for swaps or hesitation.
