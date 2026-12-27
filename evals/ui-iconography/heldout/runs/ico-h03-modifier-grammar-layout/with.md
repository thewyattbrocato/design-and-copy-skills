**Assumptions:** Primary `24×24` grid for toolbars/inspectors, dedicated `16×16` simplified variants for dense asset tables, monochrome `currentColor` outline family, supporting light and dark themes for IT/ops users.

---

## 1. Grid, Optical Keylines & Stroke Budget (`24×24`)

Lock every icon to one geometry spec so base objects and modifiers compose cleanly without looking mismatched:

* **Canvas & live area:** `viewBox="0 0 24 24"`, `2px` safe padding on all sides → **`20×20` live area** (`x: 2..22`, `y: 2..22`).
* **Optical keylines (equal perceived mass):**
  * **Square:** `18×18` (`3..21`)
  * **Circle:** `20×20` (`2..22`) — extends `1px` past the square to balance visual weight
  * **Horizontal rectangle:** `20×16` (`x: 2..22`, `y: 4..20`)
  * **Vertical rectangle:** `16×20` (`x: 4..20`, `y: 2..22`)
  * **Diagonals / pointed shapes:** peaks reach the `20px` outer boundary (`2..22`)
* **Stroke & color grammar:**
  * **Stroke weight:** Lock to **`1.5px`** (best match for dense enterprise UI paired with 13–14px regular text) or **`2px`** (if paired with heavier/medium UI type). Never mix weights or mix outline and solid families on the same bar.
  * **Caps & joins:** Uniform `stroke-linecap="round"` and `stroke-linejoin="round"`; consistent corner radius (`2px` outer, `1px` inner).
  * **Color:** `stroke="currentColor" fill="none"` with zero hardcoded hex values so hover, disabled, error, and dark-mode states inherit via CSS.
* **Complexity & spacing budget:**
  * **1–3 geometric primitives** per base object.
  * **Minimum `2px` gap** between parallel strokes at `24×24` so paths never fuse on 1× displays.
  * **Hard ceiling: 1 base + at most 1 modifier.** Never stack two modifiers (e.g., no `device-locked-error`).
* **Small-size rule (`<=16px`):** Never CSS-scale a `24×24` composite icon down to `16px` (strokes blur to ~1px hairlines and cutouts clog). Draw a simplified **`16×16` bare-object variant** (`1px` padding, `14×14` live area, `1.5px` pixel-aligned strokes, `>=1.5px` gaps) and drop baked-in modifiers at `16px` and below. Below `14px`, use geometric status dots or short text pills.

---

## 2. Base-Object Silhouette Rules (6 Core Objects)

All 6 objects appear together in navigation, asset tables, and toolbars. To prevent "six identical vertical boxes with tiny lines inside," assign each object a **distinct outer silhouette** from its most characteristic viewpoint, and verify that every silhouette remains recognizable **when its bottom-right quadrant is knocked out**:

| Object | Target Keyline | Outer Silhouette & Characteristic Viewpoint | Why It Survives Bottom-Right Knockout |
| :--- | :--- | :--- | :--- |
| **Device** | `20×16` horizontal | Wide monitor/laptop screen above a short flat stand | Wide horizontal frame and top/left screen corners carry the shape; knockout only clips the right edge of the stand/bezel |
| **Site** | `16×20` tapered | Map pin (circular head tapering to a centered bottom point) | Teardrop silhouette is unique among peers and leaves open negative space in the bottom-right |
| **User** | `18×18` organic | Circular head above an open curved shoulder arch | Head + left shoulder remain unmistakably human even with the right shoulder trimmed |
| **License** | `20×20` diagonal/open | Side-profile key with circular bow at **top-left** and diagonal shaft | Placing the distinctive bow top-left keeps it completely clear of the bottom-right modifier zone |
| **Ticket** | `20×14` notched | Horizontal admission stub with inward semicircular side notches | Left notch and horizontal stub proportion stay distinct from Device's monitor+stand |
| **Report** | `16×20` vertical | Vertical page with a **top-right** dog-ear fold and 2 short upper-left lines | Fold sits top-right (away from the modifier slot); vertical tall proportion contrasts with Device and Ticket |

**Verification gate:** View all 6 base objects as solid black silhouettes at `24px`, both bare and with a `9×9` square masking the bottom-right corner. If any two objects are confusable without interior lines, adjust the outer contour before drawing modifiers.

---

## 3. Modifier Placement & Cutout Separation (6 Actions/States)

Rather than drawing 36 bespoke pictures, separate **noun** (upper-left/center base object) from **verb/state** (one predictable modifier zone).

### Placement Spec (`24×24` grid)
* **Fixed corner slot:** **Bottom-right quadrant**, bounded to **`x: 14..22`, `y: 14..22`** (`8×8` sub-zone, expandable to `9×9` at `13..22` for lock/pencil). Never move modifiers to top-right on some icons and bottom-left on others.
* **Modifier glyphs:**
  * **Add (`+`):** Centered orthogonal cross (`6×6` to `7×7` span) in the bottom-right slot.
  * **Remove (`−`):** Horizontal bar (`6px`–`7px` wide) in the bottom-right slot.
  * **Edit:** Minimal `45°` pencil nib (`7×7`–`8×8`, max 2–3 strokes) in the bottom-right slot.
  * **Locked:** Compact padlock (`7×8`: small U-shackle over a clean rounded body) in the bottom-right slot.
  * **Blocked / Error:** Split by meaning instead of overloading one mark:
    * **Blocked / Disabled / Off (antithesis):** Full-icon **diagonal slash** from top-left (`3,3`) to bottom-right (`21,21`).
    * **Error / Fault:** Compact `!` inside a small circle or triangle in the bottom-right slot. *(If Fernbank Ops treats Blocked/Error as one state, pick one pattern—slash for blocked/disabled, `!` for error—and apply it uniformly.)*
  * **Syncing:** Avoid baking into static `24×24` corner badges—tiny curved arrows inside an `8×8` box turn into mush, and "syncing" is a live animated state (see Section 4). If you need a static *Sync* action icon, use a single clean circular-arrow glyph in a labeled button instead.

### Cutout / Halo Separation (Theme-Safe)
Never draw a modifier directly on top of crossing base-object strokes.

* **Clearance:** Enforce a **`1.5px`–`2px` knockout halo** around every corner modifier (and a `2px` parallel gap alongside a diagonal slash).
* **Do NOT use opaque background fills** (e.g., `fill="#ffffff"` behind the badge)—they leave ugly boxes on dark mode, hover states, and selected table rows.
* **Use one of two theme-safe techniques:**
  1. **True path trim (recommended for exported static SVGs):** Break/clip the underlying base `<path>` so its strokes end cleanly `1.5px`–`2px` outside the modifier's outer edge with rounded caps.
  2. **SVG `<mask>` (recommended for programmatic composition):** Render the base object through a `<mask>` containing a white full-canvas rect and a black dilated silhouette of the modifier (`modifier stroke + 3px–4px` total width for `1.5px`–`2px` clearance per side), then render the modifier on top. Both layers still inherit `currentColor`.

### Engineering Naming Convention
Keep one strict `<object>` and `<object>-<modifier>` naming scheme (`device`, `device-add`, `license-lock`, `site-edit`) so engineers never mint synonyms like `laptop-plus` or `building-pencil`.

---

## 4. When to Drop Baked-In Modifiers (Trimming the 36-Icon Matrix)

You rarely need all 36 composite SVGs. Drop the baked-in modifier and rely on **button text** or a **separate UI badge** in these cases:

1. **Inside labeled buttons or menu items → drop the composite icon.**
   * A button that already says **"Add Device"** or **"Edit License"** does not need a cramped `device-add` glyph. Use either a bare `+` / pencil icon or the bare `Device` / `License` icon (with `aria-hidden="true"` and `focusable="false"` on the `<svg>`) and let the text carry the verb.
2. **Dynamic or live states (`Syncing`, `Blocked/Error`, live `Locked` status) → use a separate UI badge/indicator.**
   * **Syncing:** Render a live animated spinner or status pill (`Syncing…`) beside the bare base icon instead of baking 6 static `*-syncing` SVGs.
   * **Blocked / Error:** Usually requires semantic color (red/amber), a reason tooltip, or a count—pair the bare base icon with a colored status dot, pill, or inline alert badge.
   * **Multiple simultaneous states:** A device that is both *Locked* and *Blocked/Error* breaks the 1-modifier ceiling; represent states as separate UI badges or table status columns.
3. **Dense compact layouts (`<=16px` table rows, tags, chips) → bare base icon + text/badge.**
   * At `16px`, an `8×8` corner slot shrinks to ~`5px` and becomes unreadable noise.
4. **Infrequent or destructive actions (`Remove Site`, `Remove License`) → labeled overflow menu.**
   * Never expose bare composite destructive icons on a toolbar; place them in a labeled dropdown/context menu so a misread silhouette cannot cost work.

### Where Baked-In Composites *Do* Earn Their Keep
Bake `<object>-<modifier>` SVGs only for **high-frequency, recurring `24×24` toolbars or quick-create strips** (typically `Add`, `Edit`, `Locked`, and optionally `Blocked` slash)—turning a 36-icon sprawl into roughly **6 bare base objects + ~12–18 high-value composites**.

### Visibility & Verification Rule
Because IT asset commands are domain-specific rather than universal conventions (unlike Search, Close, or Settings), **keep visible text labels** next to composite actions by default. Before making any composite icon bare (with `aria-label` + instant tooltip), run a quick **5-person comprehension check** (free-naming at `24px` + matching icons to task names in a toolbar strip) and keep the label unless recognition is near-unanimous without hints.
