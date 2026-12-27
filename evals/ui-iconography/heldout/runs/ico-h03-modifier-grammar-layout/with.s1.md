*Assumptions: `24×24` primary display grid (`16×16` simplified compact variant for dense tables/lists), web/desktop IT operations audience, LTR-first layout (mirroring is opt-in only for directional icons, never global).*

---

## 1. Base-Object Silhouette Rules (6 Core Objects)

Every base object must pass the **solid-silhouette test at `24px`** and remain unmistakable even after the **bottom-right quadrant is knocked out** for a modifier. Keep each base to **1–3 geometric primitives** and vary outer contours across all 6 objects so neighboring controls never degrade into identical boxes.

| Object | Characteristic Viewpoint & Outer Contour | Optical Keyline (`24×24`) | Bottom-Right Survival Rule |
| :--- | :--- | :--- | :--- |
| **Device** | Wide monitor/laptop silhouette (horizontal frame + centered base) | Horizontal rect `20×16` | Keep screen bezel and centered stand/base intact; bottom-right corner can clip cleanly without losing the monitor profile. |
| **Site** | Map pin (round head tapering to a centered bottom point) | Circle/peak `20×20` | Teardrop taper naturally leaves the bottom-right quadrant open negative space. |
| **User** | Head-and-shoulders profile (circle over open shoulder arc) | Circle/arch `20×20` | Head and left/center shoulder carry recognition even when the right shoulder terminates early at the cutout. |
| **License** | Key viewed from the side, angled **bottom-left (bow) to top-right (teeth)** | Diagonal `20×20` | Orienting bow bottom-left and teeth top-right keeps the defining features away from the bottom-right slot. |
| **Ticket** | Horizontal pass/stub with concave **left/right center notches** | Horizontal rect `20×16` | Top, left, and right notches differentiate it immediately from Device even with the bottom-right corner knocked out. |
| **Report** | Vertical sheet with a **top-right dog-ear fold** and 2 minimal bar/line strokes | Vertical rect `16×20` | Placing the fold in the top-right (and chart/text lines upper-left) preserves identity when the bottom-right is clipped. |

---

## 2. Grid, Optical Keylines, and Stroke/Size Budget

Lock **one** icon family grammar across every SVG so base objects and modifiers read as one system.

### `24×24` Primary Grid Budget
- **Viewport & live area:** `viewBox="0 0 24 24"`, `2px` safe padding on all sides (`20×20` live area).
- **Optical keylines (equalize perceived mass):**
  - Square: `18×18` (`3..21`)
  - Circle: `20×20` (`2..22`, extends `1px` past squares)
  - Horizontal rectangle: `20×16`
  - Vertical rectangle: `16×20`
  - Diagonal / peaked shapes: tips touch the `20px` live-area boundary
- **Uniform stroke grammar:**
  - `stroke-width="1.5"` across both base objects and modifiers (preferred over `2px` for a 6×6 compositional system because it preserves internal counter-space inside `8×8` corner badges; avoid fractional weights like `1.75px` if 1× displays matter).
  - `stroke-linecap="round"`, `stroke-linejoin="round"`, consistent corner radius (`2px` outer, `1px` inner).
  - **Color:** `stroke="currentColor"` and `fill="none"` with zero hardcoded hex values so hover, disabled, dark mode, and semantic states inherit cleanly via CSS.
- **Accessibility hygiene:**
  - Icon beside visible text: `aria-hidden="true" focusable="false"` on `<svg>`.
  - Standalone icon button: `aria-hidden="true"` on `<svg>`, descriptive `aria-label` + fast tooltip on `<button>`.

### Small-Size Budget (`16×16` and Below)
- **Never CSS-scale `24×24` SVGs down to `16px`.** A `1.5px` stroke scales to `1px` on sub-pixels and collapses cutout gaps into grey smudges.
- **Dedicated `16×16` base set (`viewBox="0 0 16 16"`):** `1px` padding (`14×14` live area), pixel-aligned `1.5px` stroke, stripped interior details (e.g., 1–2 lines inside Report instead of 3), minimum `>=1.5px` gap between opposing strokes.
- **No baked-in composites at `<=16px`:** There is not enough pixel budget for a legible base + halo + badge. Render the simplified `16×16` base icon paired with a separate UI badge or text label.
- **Below `14px` (e.g., `12px` status chips):** Drop object silhouettes entirely; use simple geometric indicators (dot, check) or a short text pill.

---

## 3. Modifier Placement, Cutout Separation, and Mapping

### Placement & Cutout Rules
1. **Single fixed badge slot:** Place all corner modifiers in the **bottom-right quadrant** inside an **`8×8` to `9×9` sub-zone** (`x: 14..22, y: 14..22` or `13..22`). Users can then scan *object* (top-left/center) and *action/state* (bottom-right) independently.
2. **Explicit `1.5px`–`2px` cutout halo:** Never draw a modifier directly over crossing base strokes, and **never fake a cutout with a hardcoded white/background fill** (breaks in dark mode, hover fills, and selected table rows). Implement via:
   - **Trimmed base paths** (best for static exported SVGs): break the base stroke `1.5px`–`2px` before the modifier's outer bounds.
   - **SVG `<mask>`** (best for programmatic composition in React/web): wrap the base `<g>` in a `<mask>` that paints the base white and the modifier's expanded silhouette (`stroke-width` + `3px–4px`) black, letting any surface show through cleanly.
3. **Hard complexity ceiling:** **1 base object + at most 1 modifier.** Never stack two modifiers on one icon (e.g., no *Device + Locked + Error*).

### Mapping the 6 Fernbank Ops Modifiers

| Action / State | Visual Grammar | Bake into `24×24` SVG? |
| :--- | :--- | :--- |
| **Add** | Crisp `+` in bottom-right `8×8` slot with cutout | **Yes** (when used in compact toolbars/menus without redundant text) |
| **Remove** | Crisp `−` in bottom-right `8×8` slot with cutout (pairs cleanly with `+`; avoids `×` "Close" ambiguity) | **Yes** (same scope as Add) |
| **Edit** | Compact 45° pencil in bottom-right `9×9` slot with cutout | **Yes** (same scope as Add) |
| **Locked** | Compact closed padlock in bottom-right `9×9` slot with cutout | **Conditional** — bake for static access-control indicators; use a separate badge in dense tables |
| **Blocked / Error** | **Blocked (antithesis/disabled):** full-icon top-left-to-bottom-right diagonal slash (`2,2` → `22,22`) with a parallel `1.5px`–`2px` knockout gap.<br>**Error (live alert):** separate semantic UI badge/pill | **Split:** bake the diagonal slash only for *Blocked/Disabled*; use a live UI badge for *Error* |
| **Syncing** | Separate animated spinner or live status pill beside bare base icon | **No** — dual curved arrows inside `8×8` pixels smudge and cannot express live motion cleanly |

---

## 4. When to Drop Baked-In Modifiers (Button Text & UI Badges)

You likely do **not** need 36 static SVGs. In practice, **6 base icons + 4–5 reusable modifier primitives** (only composed where they earn their space) beats maintaining 36 bespoke files. Drop the baked-in modifier and switch to text or a separate UI indicator in these five cases:

1. **Inside labeled buttons or menu items:** If the button already says **"Add Device"**, **"Edit License"**, or **"Remove User"**, do not double-encode both object and action in one cramped icon. Pair the label with either the **bare action icon** (`+`, `−`, pencil) or the **bare base object icon**.
2. **Dynamic, live, or animated states (`Syncing`, `Error`):** Render the bare base icon beside a separate **UI status dot, animated spinner, or semantic pill** (e.g., `[Device] Syncing…` or `[Site] Error`). This gives you real motion, independent semantic color (without tinting the entire object red), and `role="status"` accessibility.
3. **Dense tables, tree rows, and `<=16px` surfaces:** Use the simplified `16×16` bare base icon in the object column and express *Locked*, *Syncing*, or *Blocked/Error* in a dedicated status pill or column.
4. **Multi-state combinations:** Any time an asset has two simultaneous states (e.g., *Locked + Syncing* or *Locked + Error*), drop the composite and show the bare base icon + separate status badges.
5. **Infrequent or destructive commands:** Move low-frequency actions (e.g., *Remove Site*, *Block License*) into a labeled overflow menu (`⋯`) instead of minting bare toolbar composites.

### Visible-Label Threshold & Validation
- **Default to visible text labels** for Fernbank Ops' domain-specific composites (*Remove License*, *Blocked Ticket*, *Edit Site*). Only universal utility controls (Search, Close, Settings, Menu, Back, Undo/Redo, More `⋯`) are safe bare by default.
- Before removing text labels from any custom composite in a compact toolbar, run a **5-person comprehension check** at actual `24px` size (free-naming each icon alone, then matching the toolbar strip to real task names). Keep the visible label unless recognition is near-unanimous without hints.
