*Assumptions: Primary display size is `24×24` (toolbars, headers, sidebars), with a compact `16×16` size for dense IT asset tables; LTR default (mirror only directional flow icons if localized to RTL—none of these 6 base objects should flip).*

---

## 1. Grid, Optical Keylines & Stroke Budget (`24×24`)

Lock every icon to one shared technical spec so all 6 base objects and every modifier feel like one family:

* **Canvas & live area:** `viewBox="0 0 24 24"` with **`2px` safe padding** on all sides (`20×20` live area, coordinates `2..22`).
* **Optical keylines** (equalizes perceived mass across shapes):
  * Square: `18×18` (`3..21`)
  * Circle: `20×20` (`2..22`, extending `1px` past the square on each side)
  * Horizontal rectangle: `20×16`
  * Vertical rectangle: `16×20`
  * Peaks / diagonals: extend tips to the `20px` outer live-area edge (`2` / `22`)
* **Stroke & color lock:**
  * **Stroke width:** `1.75px` or `2px` (pick **one**—`2px` is crispest on 1x displays and matches standard 14–16px UI body weight; `1.5px` if your UI typography is light/thin).
  * **Caps & joins:** `stroke-linecap="round"` and `stroke-linejoin="round"` everywhere; one corner-radius scale (`2px` outer, `1px` inner).
  * **Color:** `stroke="currentColor" fill="none"` with zero hardcoded hex values so hover, disabled, error, and dark-mode themes inherit via CSS.
* **Detail budget:** 1–3 geometric primitives per base object. No micro-text, stacked nested boxes, or hairlines.
* **Small sizes (`<=16px`):** Never CSS-scale a `24×24` composite down to `16px`.
  * For `16×16` table cells, draw a **dedicated simplified `16×16` base variant** (`1px` padding, `14×14` live area, pixel-aligned `1.5px` stroke, interior lines reduced, minimum `1.5px` gaps) and **omit baked-in corner modifiers**.
  * Below `14px` (e.g., `12px` status chips), replace object illustrations with simple geometric dots or short text pills.

---

## 2. Base-Object Silhouette Rules (6 Core Objects)

Draw each object from its **characteristic viewpoint** so it reads instantly as a solid silhouette at `24px`, gives all 6 peers **distinct outer contours** (avoiding the "six vertical rectangles with tiny interior marks" trap), and keeps its identifying feature **out of the bottom-right corner** so a modifier cutout never destroys recognition:

| Object | Characteristic Viewpoint & Outer Silhouette | Keyline | Bottom-Right Cutout Safety |
| :--- | :--- | :--- | :--- |
| **Device** | **Wide horizontal display + short centered stand** (T-shaped bottom) | Horizontal (`20×16`) | Screen and centered stand remain unmistakable even when the lower-right screen corner is knocked out. |
| **Site** | **Map pin / location marker** (circular top tapering to a bottom center point, single inner dot) | Vertical / Circle (`18×20`) | Natural bottom-right negative space; minimal base clipping needed. |
| **User** | **Head-and-shoulders profile** (circle head + open curved shoulder arc) | Circle / Organic (`18×20`) | Head and left/top shoulder arc carry the silhouette; right shoulder trims cleanly. |
| **License** | **Side-profile key** (round bow on left, shaft extending right with teeth pointing **up**, or angled bottom-left → top-right) | Open asymmetric (`20×16`) | Bow on left and upward teeth stay completely clear of the bottom-right slot. |
| **Ticket** | **Notched horizontal stub** (semicircular cutouts on left/right edges + 1 vertical perforation dash) | Horizontal notched (`20×14`) | Left notch and top-right notch preserve the stub silhouette if the lower-right corner is trimmed. |
| **Report** | **Vertical document with top-right dog-ear fold** + 2 short interior lines | Vertical (`16×20`) | The **only** vertical rectangle in the set; top-right fold stays untouched. |

---

## 3. Modifier Grammar, Placement & Cutout Separation

Instead of drawing 36 bespoke illustrations, build composites from **one base object + one modifier** using fixed geometry:

### Fixed Corner Slot
* **Location:** Bottom-right quadrant on `24×24`, inside an **`8×8` to `9×9` sub-zone** (coordinates `x: 13..22`, `y: 13..22`), staying within the `2px` safe padding.
* **Why fixed:** Users scan *what* (base silhouette, top-left/center) and *action/state* (modifier, bottom-right) independently.

### Cutout / Halo Separation
* **Never draw a modifier directly over crossing base strokes.**
* Leave a **`1.5px`–`2px` clear knockout gap** around the modifier silhouette.
* **Implementation rule:** Cut the gap by **trimming/breaking the underlying base `<path>`** or applying an **SVG `<mask>`**. Never fake a halo with a hardcoded white/background-colored stroke or fill—it breaks on dark mode, hover states, and selected table rows.

### The 6 Modifiers Mapped to the Grammar
| Action / State | Visual Grammar | Notes |
| :--- | :--- | :--- |
| **Add** | `+` in bottom-right slot | Crisp horizontal + vertical strokes, `6–7px` span. |
| **Remove** | `−` in bottom-right slot | Single horizontal bar (`6–7px`) for "remove/unlink"; reserve `×` for "close/dismiss". |
| **Edit** | Mini angled pencil in bottom-right slot | Simplified 2-primitive outline; keep tip pointing down-left. |
| **Locked** | Compact padlock in bottom-right slot | Small shackle + tight stroked/solid body (`7×8px`). |
| **Syncing** | Dual curved arrows in bottom-right slot | *Prefer a separate animated UI indicator (see §4);* if baked static, simplify to two clean opposing arcs. |
| **Blocked / Error** | **Split by meaning:**<br>• **Blocked / Disabled:** full `24×24` top-left → bottom-right **diagonal slash** with a parallel `1.5px`–`2px` knockout gap across the base.<br>• **Error / Alert:** `!` badge in bottom-right slot. | A diagonal slash reads consistently as "blocked / off / unavailable" across all 6 objects without colliding with the corner slot. |

### Hard Complexity Ceiling
* **Maximum 1 base + 1 modifier.** Never stack states (e.g., no "Locked + Syncing + Error Device" SVG). If an asset has multiple simultaneous states, display them as separate UI badges/pills.

---

## 4. When to Drop Baked-In Modifiers (Text Labels & UI Badges Instead)

You almost certainly **should not ship all 36 composite SVGs**. Use this decision rule to keep the set lean and legible:

1. **Inside labeled buttons or menu items → drop the modifier.**
   * If a button already says **"Add Device"** or **"Edit License"**, render either the bare base icon (`Device`) or a plain standalone action icon (`+`, `Edit`). Baking both into a tiny composite double-encodes the label and adds visual noise.
   * Put `aria-hidden="true" focusable="false"` on the `<svg>` so screen readers don't double-announce.
2. **For live, changing operational states (`Syncing`, `Blocked/Error`, often `Locked`) → use a separate UI indicator.**
   * Operational states change dynamically, require semantic color (blue/amber/red), animation (a CSS spinner for `Syncing`), or tooltips explaining *why* an asset is blocked.
   * Render the **bare base object icon** alongside a live status dot, spinner, or text pill (`Syncing`, `Blocked`, `Locked`) instead of maintaining static composite SVGs.
3. **For infrequent or destructive actions → move to a labeled overflow menu.**
   * Actions like *Remove License* or *Block Site* carry high error cost. Keep them in a labeled dropdown/menu rather than squeezing bare composite icons into a toolbar.
4. **Where baked-in composites earn their keep:**
   * Recurring, high-frequency compact toolbars or split-pane headers (e.g., quick-create `Add Ticket`, `Add Device`, `Add User` in an ops workspace) where space is tight and the `Object + Action` pairing repeats across views.
   * Even then, **never ship bare unlabeled domain-specific composites** without visible text unless they pass a quick **5-person comprehension check** (free-naming each icon alone at `24px`, then matching the toolbar strip to real task names—keep visible labels unless recognition is near-unanimous). Every standalone icon button must still carry an `aria-label`, fast tooltip, and comfortable hit target.

### Practical Shipping Scope for Fernbank Ops
Instead of 36 custom drawings, start with:
* **6 base object icons** (`24×24` + simplified `16×16`)
* **6 standalone action/state icons** (`+`, `−`, pencil, lock, sync spinner, alert/slash)
* **A small, audited composite set** (typically only `Add` / `Remove` / `Edit` for objects that actually appear in compact icon-only toolbars), generated from the shared bottom-right slot + `<mask>` template.
